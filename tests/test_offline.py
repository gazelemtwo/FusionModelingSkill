import json, struct, sys, tempfile, unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'fusion-modeling'/'scripts'))
import mold, options, track

def cube(z):
    pts=[(x,y,z+h) for h in (0,2) for y in (0,2) for x in (0,2)]
    out=[]
    for a,b,c,d in [(0,2,3,1),(4,5,7,6),(0,1,5,4),(2,6,7,3),(0,4,6,2),(1,3,7,5)]:
        for f in [(a,b,c),(a,c,d)]:
            out.append(struct.pack('<12fH',0,0,0,*sum((pts[j] for j in f),()),0))
    return out

def mesh(rows):
    return mold.load(bytes(80)+struct.pack('<I',len(rows))+b''.join(rows))

class Checks(unittest.TestCase):
    def test_solid(self):
        f=mesh(cube(0))
        r=mold.screen(f,2,24,1,None)[0]
        self.assertEqual((r['blocked'],r['shallow_area_pct']),(0,66.667))
        self.assertEqual(mold.wall_samples(f,None)['median_mm'],2)
    def test_gap(self):
        f=mesh(cube(0)+cube(4))
        self.assertEqual(mold.screen(f,2,24,1,None)[0]['blocked_pct'],100)
        self.assertEqual(mold.screen(f,0,24,1,None)[0]['blocked_pct'],0)
    def test_open(self):
        with self.assertRaises(ValueError):mesh(cube(0)[:-1])
    def test_quote(self):
        a=dict(name='A',carton_mm=[200,100,100],gross_kg=1,assembly_min=3,
               parts=4,packaging=1,freight_quote=2,tooling=100)
        r=options.compare(dict(units=100,labor_hour=20,pallet_mm=[400,200,200],
                               divisor_cm3_kg=5000,options=[a]))[0]
        self.assertEqual((r['unit_cost'],r['upright_uniform_stack'],r['dim_kg_unrounded']),(9,8,.4))
    def test_issue(self):
        with tempfile.TemporaryDirectory() as t:
            p,q=Path(t)/'issues.json',Path(t)/'report.json'
            p.write_text(json.dumps(dict(issues=[dict(id='A',status='closed')])))
            r=dict(source='part',sha256='a',grid=24,draft_deg=1,chord_mm=None,
                   axes={'Z':dict(blocked_pct=5,shallow_area_pct=0,uncertain=0)},
                   normal_samples=dict(median_mm=2))
            q.write_text(json.dumps(r))
            self.assertEqual(track.update(p,q,'A','Z'),'baseline')
            self.assertEqual(track.update(p,q,'A','Z'),'unchanged')
            r['axes']['Z']['blocked_pct']=3
            r['sha256']='b'
            q.write_text(json.dumps(r))
            self.assertEqual(track.update(p,q,'A','Z')['blocked_pct'],-2)
            self.assertEqual(json.loads(p.read_text())['issues'][0]['status'],'recheck')
if __name__=='__main__': unittest.main()
