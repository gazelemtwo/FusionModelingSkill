"""Offline directional screen. Binary STL, one closed part, millimetres."""
import argparse, hashlib, json, math, struct
from collections import Counter, defaultdict
from pathlib import Path

def sub(a,b):
    return tuple(x-y for x,y in zip(a,b))

def dot(a,b):
    return sum(x*y for x,y in zip(a,b))

def cross(a,b):
    return tuple(a[i-2]*b[i-1]-a[i-1]*b[i-2] for i in range(3))

def load(data):
    if len(data)<84 or len(data)!=84+50*struct.unpack_from('<I',data,80)[0]:
        raise ValueError('Expected binary STL')
    faces=[]
    edges=Counter()
    for row in struct.iter_unpack('<12fH',data[84:]):
        a,b,c=row[3:6],row[6:9],row[9:12]
        n=cross(sub(b,a),sub(c,a))
        size=math.hypot(*n)
        if not math.isfinite(size) or size==0:
            raise ValueError('Invalid facet')
        edges.update([(a,b),(b,c),(c,a)])
        faces.append((a,b,c,tuple(x/size for x in n),size/2))
    if not faces or any(count!=1 or edges[b,a]!=1 for (a,b),count in edges.items()):
        raise ValueError('Need closed, consistently wound manifold edges')
    return faces

def screen(faces,k,grid,draft,limits):
    i,j=(k+1)%3,(k+2)%3
    low=[min(f[0][u] for f in faces) for u in (i,j)]
    step=[(max(f[0][u] for f in faces)-lo)/grid for u,lo in zip((i,j),low)]
    if min(step)<=0: raise ValueError('Flat geometry')
    rays=defaultdict(list)
    area=shallow=0
    for a,b,c,n,w in faces:
        area+=w
        if math.degrees(math.asin(min(1,abs(n[k]))))<draft: shallow+=w
        if abs(n[k])<1e-9: continue
        u,v=sub(b,a),sub(c,a)
        det=u[i]*v[j]-u[j]*v[i]
        def span(axis,index):
            l,h=min(a[axis],b[axis],c[axis]),max(a[axis],b[axis],c[axis])
            return range(max(0,int((l-low[index])/step[index])),min(grid,1+int((h-low[index])/step[index])))
        for x in span(i,0):
            dx=low[0]+(x+.5031)*step[0]-a[i]
            for y in span(j,1):
                dy=low[1]+(y+.4973)*step[1]-a[j]
                s=(dx*v[j]-dy*v[i])/det
                t=(u[i]*dy-u[j]*dx)/det
                if s>=0 and t>=0 and s+t<=1:
                    rays[x,y].append((a[k]+s*u[k]+t*v[k],n))
    cells={}
    walls=[]
    examples=[]
    for key,hits in rays.items():
        hits.sort()
        if len(hits)%2 or any((m[1][k]*n[1][k]>=0 or n[0]-m[0]<1e-6) for m,n in zip(hits,hits[1:])):
            cells[key]='uncertain'
            continue
        blocked=len(hits)>2
        cells[key]='blocked' if blocked else 'clear'
        if blocked and len(examples)<3:
            examples.append([round(l+(p+offset)*s,3) for l,p,offset,s in zip(low,key,(.5031,.4973),step)]+[round(hits[1][0],3),round(hits[2][0],3)])
        for (z,n),(end,m) in zip(hits[::2],hits[1::2]):
            if abs(n[k])>.98 and abs(m[k])>.98 and dot(n,m)<-.995:
                walls.append((end-z)*abs(n[k]))
    counts=Counter(cells.values())
    valid=len(cells)-counts['uncertain']
    if not valid: raise ValueError('No resolved rays. Increase grid.')
    walls.sort()
    report=dict(plane='XYZ'[i]+'XYZ'[j],step_mm=[round(s,3) for s in step],
        resolved=valid,uncertain=counts['uncertain'],blocked=counts['blocked'],
        blocked_pct=round(100*counts['blocked']/valid,3),
        shallow_area_pct=round(100*shallow/area,3),gap_examples=examples,
        chords=len(walls),chord_min_med_max_mm=[round(walls[p],3) for p in (0,len(walls)//2,-1)] if walls else None)
    if limits and walls:
        report['outside_chord_band']=sum(not limits[0]<=v<=limits[1] for v in walls)
    return report,cells

def svg(results,grid):
    out=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 415"><rect width="960" height="415" fill="#f5f7fa"/>',
         '<g font-family="sans-serif" fill="#173147"><text x="18" y="27">Pull screen in mm | Red: multiple material intervals   Grey: single interval   Amber: uncertain</text>']
    for t,(axis,(r,cells)) in enumerate(results.items()):
        x0=320*t+16
        w,h=r['step_mm']
        factor=280/max(w,h)
        out.append(f'<text x="{x0}" y="60">{axis} pull / {r["plane"]} projection</text>')
        out.append(f'<g transform="translate({x0},350) scale({factor*w/grid},{-factor*h/grid})">')
        for state,color in [('clear','#aec5ce'),('blocked','#c43630'),('uncertain','#efa721')]:
            path=''.join(f'M{x} {y}h1v1h-1z' for (x,y),v in cells.items() if v==state)
            if path: out.append(f'<path fill="{color}" d="{path}"/>')
        out.append(f'</g><text x="{x0}" y="380">{r["blocked_pct"]}% blocked / {r["resolved"]} resolved</text>')
    return ''.join(out+['</g></svg>'])

def wall_samples(faces, band, count=96):
    import random
    rng=random.Random(27)
    spans=[]
    volume=sum(dot(a,cross(b,c)) for a,b,c,_,_ in faces)/6
    if volume<=0: raise ValueError('Expected outward winding and positive volume')
    planes=[(a,sub(b,a),sub(c,a),n) for a,b,c,n,w in faces]
    for a,b,c,n,w in rng.choices(faces,weights=[f[4] for f in faces],k=count):
        u,v=rng.random(),rng.random()
        if u+v>1: u,v=1-u,1-v
        p=tuple((1-u-v)*x+u*y+v*z for x,y,z in zip(a,b,c))
        direction=tuple(-x for x in n)
        nearest=float('inf')
        aligned=False
        for anchor,e,f,m in planes:
            cos=dot(m,direction)
            if cos<1e-8: continue
            delta=sub(p,anchor)
            t=-dot(m,delta)/cos
            if not 1e-6<t<nearest: continue
            q=tuple(x+t*y for x,y in zip(delta,direction))
            if dot(cross(e,q),m)<0 or dot(cross(q,f),m)<0: continue
            if dot(cross(sub(f,e),sub(q,e)),m)<0: continue
            nearest,aligned=t,cos>.98
        if aligned: spans.append((round(nearest,3),[round(x,2) for x in p]))
    spans.sort()
    return dict(volume_cm3=round(volume/1000,3),attempted=count,opposed=len(spans),
                median_mm=spans[len(spans)//2][0] if spans else None,
                extremes=spans[:2]+spans[-2:],
                outside_band=sum(not band[0]<=t<=band[1] for t,_ in spans) if band and spans else None)

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('part',type=Path)
    p.add_argument('--grid',type=int,default=80)
    p.add_argument('--profile',type=Path)
    p.add_argument('--out',type=Path,required=True,help='New project report prefix')
    a=p.parse_args()
    profile=json.loads(a.profile.read_text(encoding='utf-8-sig')) if a.profile else {}
    draft=profile.get('draft_deg',1)
    band=profile.get('chord_mm')
    if not 16<=a.grid<=320 or not 0<draft<90 or (band is not None and not (len(band)==2 and 0<band[0]<band[1])):
        p.error('grid 16..320, draft 0..90 exclusive, increasing positive chord range')
    data=a.part.read_bytes()
    faces=load(data)
    results={axis:screen(faces,k,a.grid,draft,band) for k,axis in enumerate('XYZ')}
    report=dict(source=a.part.name,sha256=hashlib.sha256(data).hexdigest(),grid=a.grid,draft_deg=draft,chord_mm=band,
                axes={k:v[0] for k,v in results.items()})
    report['normal_samples']=wall_samples(faces,band)
    a.out.parent.mkdir(parents=True,exist_ok=True)
    paths=[Path(str(a.out)+ext) for ext in ['.json','.svg']]
    if any(path.exists() for path in paths): p.error('Use a new output prefix')
    paths[0].write_text(json.dumps(report,indent=2),encoding='utf8')
    paths[1].write_text(svg(results,a.grid),encoding='utf8')
    print('Normal span median mm',report['normal_samples']['median_mm'])
    for axis,r in report['axes'].items():
        print(axis,'blocked%',r['blocked_pct'],'shallow area%',r['shallow_area_pct'],'uncertain',r['uncertain'])
if __name__=='__main__':
    main()
