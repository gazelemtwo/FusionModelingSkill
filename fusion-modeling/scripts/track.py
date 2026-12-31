"""Append comparable offline measurements to a project issue without auto-closing."""
import argparse, json, os, tempfile
from pathlib import Path

def update(register,report,key,axis):
    raw=register.read_bytes()
    data=json.loads(raw.decode('utf-8-sig'))
    matches=[i for i in data['issues'] if i['id']==key]
    if len(matches)!=1: raise ValueError('Select one existing issue')
    issue=matches[0]
    h=issue.setdefault('screens',[])
    r=json.loads(report.read_text(encoding='utf-8-sig'))
    now={k:r[k] for k in ('source','sha256','grid','draft_deg','chord_mm')}
    now['axis']=axis
    now.update({k:r['axes'][axis][k] for k in ('blocked_pct','shallow_area_pct','uncertain')})
    now['normal_median_mm']=r['normal_samples']['median_mm']
    if h and h[-1]==now: return 'unchanged'
    status='baseline'
    if h:
        prev=h[-1]
        if all(prev[k]==now[k] for k in ('axis','grid','draft_deg','chord_mm')) and not (prev['uncertain'] or now['uncertain']):
            status={k:round(now[k]-prev[k],4) for k in ('blocked_pct','shallow_area_pct')}
        else: status='incomparable'
    h.append(now)
    if issue['status'].lower() in ('closed','resolved'):issue['status']='recheck'
    with tempfile.NamedTemporaryFile('w',dir=register.parent,encoding='utf8',delete=False) as out:
        json.dump(data,out,indent=2)
    try:
        if register.read_bytes()!=raw: raise ValueError('Register changed. Retry after review.')
        os.replace(out.name,register)
    finally:
        Path(out.name).unlink(missing_ok=True)
    return status

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('register',type=Path)
    p.add_argument('report',type=Path)
    p.add_argument('issue')
    p.add_argument('axis',choices=list('XYZ'))
    a=p.parse_args()
    print(update(a.register,a.report,a.issue,a.axis))
