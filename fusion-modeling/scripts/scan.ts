// Alternative for servers returning empty Python stdout.
import { adsk } from '@adsk/fusion';
const app=adsk.core.Application.get();
const design=app.activeProduct as adsk.fusion.Design;
const root=design.rootComponent;
const axis='XYZ'.indexOf(PULL_VALUE);
const parts:any[]=[];
let matches=0;
function inspect(label:string,c:any){
  if(!label.toLowerCase().includes(FILTER_VALUE.toLowerCase())) return;
  if(!c.bRepBodies.count && !c.meshBodies.count) return;
  if(++matches>LIMIT_VALUE) return;
  const row:any={part:label,meshes:c.meshBodies.count,solids:0,sheets:0};
  for(let i=0;i<c.bRepBodies.count;i++){
    const b=c.bRepBodies.item(i);
    if(b.isSolid) row.solids++; else row.sheets++;
    if(!FILTER_VALUE.length) continue;
    const box=b.boundingBox;
    const mm=(p:any)=>[p.x,p.y,p.z].map(x=>Math.round(x*1000)/100);
    const detail:any={body:b.name,box_mm:mm(box.minPoint.vectorTo(box.maxPoint)),
      zeroDraftPlanes:0,offAxisConcave:0,skipped:0,samples:[]};
    for(let j=0;j<b.faces.count;j++){
      const f=b.faces.item(j), g=f.geometry;
      const projection=(v:any)=>Math.abs([v.x,v.y,v.z][axis]);
      if(g.surfaceType===adsk.core.SurfaceTypes.PlaneSurfaceType && projection(g.normal)<1e-6)
        detail.zeroDraftPlanes++;
      if(g.surfaceType!==adsk.core.SurfaceTypes.CylinderSurfaceType || projection(g.axis)>=0.99999) continue;
      const p=f.pointOnFace;
      const [ok,n]=f.evaluator.getNormalAtPoint(p);
      if(!ok) detail.skipped++;
      else if(n.dotProduct(g.origin.vectorTo(p))<0){
        detail.offAxisConcave++;
        if(detail.samples.length<6) detail.samples.push([f.tempId,Math.round(20000*g.radius)/1000,mm(p)]);
      }
    }
    if(!row.detail) row.detail=[];
    row.detail.push(detail);
  }
  parts.push(row);
}
inspect(root.name,root);
const occ=root.allOccurrences;
for(let i=0;i<occ.count;i++){
  const o=occ.item(i);
  inspect(o.fullPathName,o.component);
}
adsk.result=JSON.stringify({document:app.activeDocument.name,localPullAxis:PULL_VALUE,matches,parts});
