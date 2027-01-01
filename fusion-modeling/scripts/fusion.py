"""Local Fusion desktop MCP client. No third-party dependencies."""
import argparse, json, sys, urllib.request
from pathlib import Path

class LocalOnly(urllib.request.HTTPRedirectHandler):
    def redirect_request(self,*args): raise ValueError('Unexpected redirect')

def main():
    p=argparse.ArgumentParser()
    p.add_argument('action',choices=['tools','document','call','scan','audit','capabilities'])
    p.add_argument('--part',default='')
    p.add_argument('--pull',choices=list('XYZ'),default='Z')
    p.add_argument('--limit',type=int,default=12,choices=range(1,101),metavar='1..100')
    p.add_argument('tool',nargs='?')
    p.add_argument('file',type=Path,nargs='?')
    p.add_argument('--allow-edit',action='store_true')
    a=p.parse_args()
    op=urllib.request.build_opener(urllib.request.ProxyHandler({}),LocalOnly())
    headers={'Content-Type':'application/json','Accept':'application/json, text/event-stream'}
    def rpc(method,params,i=None):
        msg=dict(jsonrpc='2.0',method=method,params=params)
        if i is not None: msg['id']=i
        req=urllib.request.Request('http://127.0.0.1:27182/mcp',json.dumps(msg).encode(),headers)
        with op.open(req,timeout=150) as res:
            sid=res.headers.get('Mcp-Session-Id')
            if sid: headers['Mcp-Session-Id']=sid
            if i is None:return
            if 'text/event-stream' in res.headers.get('Content-Type',''):
                for line in res:
                    if line.startswith(b'data:'):
                        data=json.loads(line[5:])
                        if data.get('id')==i: break
                else: raise ValueError('No matching reply')
            else:data=json.load(res)
            if 'error' in data: raise ValueError(data['error'])
            return data['result']
    rpc('initialize',dict(protocolVersion='2025-03-26',capabilities={},clientInfo=dict(name='CodexFusion',version='1')),1)
    rpc('notifications/initialized',{})
    tools={t['name']:t for t in rpc('tools/list',{},2)['tools']}
    if a.action=='tools':
        print(json.dumps(tools[a.tool] if a.tool else list(tools),indent=2))
        return
    if a.action=='scan' and 'typescript' not in json.dumps(tools['fusion_mcp_execute']).lower():
        script = f"FILTER={a.part!r}\nPULL={a.pull!r}\nLIMIT={a.limit}\n"
        script += Path(__file__).with_name('scan.py').read_text(encoding='utf8')
        name,args='fusion_mcp_execute',dict(featureType='script',object=dict(script=script,readOnly=True))
    elif a.action in ('audit','document','capabilities','scan'):
        script="""import { adsk } from '@adsk/fusion';
const app=adsk.core.Application.get();
const d=app.activeProduct as adsk.fusion.Design;
const info:any={build:app.version,document:app.activeDocument.name};
if(d){info.topLevel=d.rootComponent.occurrences.count;info.parameters=d.userParameters.count;}
"""
        if a.action=='capabilities':
            script+="""const api:any=adsk;
for(const k of ['AnimationManager','Storyboard','RevoluteJointMotion','SliderJointMotion','MotionStudy'])
  info[k]=typeof api.fusion[k] !== 'undefined';
info.study=!!api.sim?.Study;
"""
        script+='adsk.result=JSON.stringify(info);'
        if a.action in ('audit','scan'):
            script=Path(__file__).with_name(a.action+'.ts').read_text(encoding='utf8')
            script=script.replace('PULL_VALUE',json.dumps(a.pull))
            script=script.replace('LIMIT_VALUE',str(a.limit)).replace('FILTER_VALUE',json.dumps(a.part))
        name,args='fusion_mcp_execute',dict(featureType='script',object=dict(language='typescript',script=script,readOnly=True))
    else:
        if not a.file or not a.tool:p.error('call requires tool and JSON arguments file')
        name,args=a.tool,json.loads(a.file.read_text(encoding='utf-8-sig'))
    if name not in tools:p.error('Tool unavailable')
    if a.action=='call' and not a.allow_edit and (name!='fusion_mcp_read' or args.get('queryType')=='document'):
        p.error('Execution or update requires --allow-edit')
    result=rpc('tools/call',dict(name=name,arguments=args),3)
    if a.action in ('audit','scan','document','capabilities') and not result.get('isError'):
        payload=json.loads(result['content'][0]['text'])
        if not payload.get('success'):sys.exit(str(payload))
        if not payload.get('result') and not payload.get('message'):
            sys.exit('Empty Fusion response. Check the active design and try the TypeScript audit.')
        report=payload.get('result') or json.loads(payload['message'])
        print(json.dumps(report,separators=(',',':')))
        if report.get('matches')==0:sys.exit(2)
        return
    print(json.dumps(result,indent=2))
    if result.get('isError'):sys.exit(1)
    for item in result.get('content',[]):
        try:payload=json.loads(item.get('text',''))
        except ValueError:continue
        if isinstance(payload,dict) and payload.get('success') is False:sys.exit(1)

if __name__=='__main__':
    try:main()
    except (OSError,ValueError,KeyError) as e:sys.exit(str(e))
