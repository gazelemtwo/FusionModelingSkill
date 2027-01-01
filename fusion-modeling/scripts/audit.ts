// Fixed read-only probe. The client inserts literal filter and limit values.
import { adsk } from '@adsk/fusion';
const app = adsk.core.Application.get();
const d = app.activeProduct as adsk.fusion.Design;
if (!d) throw new Error('Open a Fusion design');
const report:any = {document:app.activeDocument.name, build:app.version,
  parametric:d.designType === adsk.fusion.DesignTypes.ParametricDesignType,
  parameters:d.userParameters.count, matches:0, parts:[]};
const filter = FILTER_VALUE.toLowerCase();
for(let i=0;i<d.allComponents.count;i++){
  const c=d.allComponents.item(i);
  if(!c.name.toLowerCase().includes(filter)) continue;
  report.matches++;
  if(report.parts.length>=LIMIT_VALUE) continue;
  const sample=(list:any, test:any)=>{
    const names:string[]=[];
    let count=0;
    for(let j=0;j<list.count;j++){
      const obj=list.item(j);
      if(test(obj)){count++; if(names.length<4) names.push(obj.name);}
    }
    return {count,names};
  };
  report.parts.push({
    part:c.name, bodies:c.bRepBodies.count, children:c.occurrences.count,
    meshes:c.meshBodies.count, baseFeatures:c.features.baseFeatures.count,
    sketches:c.sketches.count, planes:c.constructionPlanes.count,
    unconstrained:sample(c.sketches,(s:any)=>s.isFullyConstrained===false),
    emptySketches:sample(c.sketches,(s:any)=>s.sketchCurves.count===0 && s.sketchPoints.count<=1 && s.sketchTexts.count===0),
    noSketchByPlaneName:sample(c.constructionPlanes,(p:any)=>{
      for(let k=0;k<c.sketches.count;k++){
        const ref:any=c.sketches.item(k).referencePlane;
        if(ref && ref.name===p.name) return false;
      }
      return true;
    }),
    unhealthy:sample(c.features,(f:any)=>f.healthState===adsk.fusion.FeatureHealthStates.WarningFeatureHealthState ||
      f.healthState===adsk.fusion.FeatureHealthStates.ErrorFeatureHealthState)
  });
}
adsk.result=JSON.stringify(report);
