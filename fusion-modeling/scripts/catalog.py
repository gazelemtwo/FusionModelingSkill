"""Search small remote metadata in memory. No geometry downloads."""
import argparse, json, re, sys, urllib.request, urllib.parse

def metadata(url):
    req=urllib.request.Request(url,headers={'User-Agent':'FusionReferenceLookup/1'})
    with urllib.request.urlopen(req,timeout=20) as r:
        data=r.read(4_000_001)
    if len(data)>4_000_000:
        raise ValueError('Metadata exceeds 4 MB. Narrow the search via GitHub.')
    return json.loads(data)

def lookup(a):
    if a.repo:
        if not re.fullmatch(r'[\w.-]+/[\w.-]+',a.repo) or '..' in a.repo:
            raise ValueError('Use owner/repo')
        rev=urllib.parse.quote(a.ref,safe='')
        tree=metadata(f'https://api.github.com/repos/{a.repo}/git/trees/{rev}?recursive=1')
        if tree.get('truncated'):
            print('Partial index',file=sys.stderr)
        for f in tree['tree']:
            path=f['path']
            if f['type']=='blob' and path.lower().endswith(('.step','.stp','.f3d','.f3z','.iges','.x_t','.stl','.3mf','.fcstd','.sldprt')):
                yield path, '', f"https://github.com/{a.repo}/blob/{tree['sha']}/{urllib.parse.quote(path)}"
    else:
        idx=metadata('https://raw.githubusercontent.com/mattward5500/aid-cad-reference-library/v0.1.2/index.json')
        for e in idx['entries']:
            yield e['id']+' '+e['name'],e.get('summary','')+' '+e.get('teaches',''), 'AiD v0.1.2 (check terms)'

def main():
    p=argparse.ArgumentParser()
    g=p.add_mutually_exclusive_group(required=True)
    g.add_argument('--repo',help='Public GitHub owner/repo')
    g.add_argument('--aid-noncommercial',action='store_true')
    p.add_argument('--ref',default='HEAD')
    p.add_argument('terms',nargs='+')
    a=p.parse_args()
    hits=[]
    for title,desc,source in lookup(a):
        score=sum(3*(w.lower() in title.lower())+(w.lower() in desc.lower()) for w in a.terms)
        if score:
            hits.append((score,title,desc[:240],source))
    print(json.dumps(sorted(hits,reverse=True)[:3],indent=2))
if __name__=='__main__':
    try: main()
    except (OSError,ValueError,KeyError) as e: sys.exit(str(e))
