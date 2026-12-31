"""Compare one unit per carton using explicit landed-cost assumptions."""
import argparse, json, math
from pathlib import Path

def number(x, positive=False):
    if type(x) not in (int,float) or not math.isfinite(x) or x<0 or (positive and x==0):
        raise ValueError(f'Invalid assumption {x!r}')
    return x

def compare(profile):
    qty=number(profile['units'],True)
    if int(qty)!=qty: raise ValueError('Whole units required')
    results=[]
    for a in profile['options']:
        dims=[number(x,True) for x in a['carton_mm']]
        if len(dims)!=3: raise ValueError('Three outer carton dimensions required')
        cube=math.prod(dims)
        labor=number(a['assembly_min'])*number(profile['labor_hour'])/60
        variable=sum(number(a[k]) for k in ['parts','packaging','freight_quote'])+labor
        cost=variable+number(a['tooling'])/qty
        row=dict(option=a['name'],carton_l=round(cube/1e6,3),unit_cost=round(cost,3),
                 total=round(cost*qty,2),gross_kg=number(a['gross_kg'],True))
        if 'divisor_cm3_kg' in profile:
            row['dim_kg_unrounded']=cube/1000/number(profile['divisor_cm3_kg'],True)
        if 'pallet_mm' in profile:
            x,y,h=[number(t,True) for t in profile['pallet_mm']]
            l,w,z=dims
            row['upright_uniform_stack']=max((x//l)*(y//w),(x//w)*(y//l))*(h//z)
        results.append(row)
    return results

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('profile',type=Path)
    print(json.dumps(compare(json.loads(p.parse_args().profile.read_text(encoding='utf-8-sig'))),indent=2))
