"""Read-only probe executed in Fusion. Values supplied as literals by fusion.py."""
import adsk.core, adsk.fusion, json

def run(context):
    app = adsk.core.Application.get()
    design = adsk.fusion.Design.cast(app.activeProduct)
    if not design:
        raise ValueError("Open a Fusion design first")
    root = design.rootComponent
    rows = []
    axis = "XYZ".index(PULL)
    def inspect_part(label, component):
        if FILTER.lower() not in label.lower():
            return
        bodies = component.bRepBodies
        if not bodies.count and not component.meshBodies.count:
            return
        info = dict(part=label, meshes=component.meshBodies.count, solids=0, sheets=0)
        details = []
        for b in bodies:
            info['solids' if b.isSolid else 'sheets'] += 1
            if not FILTER:
                continue
            box = b.boundingBox
            sizes = [round(10*v, 3) for v in box.minPoint.vectorTo(box.maxPoint).asArray()]
            flags = []
            skipped = 0
            parallel = 0
            for f in b.faces:
                cyl = adsk.core.Cylinder.cast(f.geometry)
                if cyl and abs(cyl.axis.asArray()[axis]) < 0.99999:
                    point = f.pointOnFace
                    ok, normal = f.evaluator.getNormalAtPoint(point)
                    if not ok:
                        skipped += 1
                    elif normal.dotProduct(cyl.origin.vectorTo(point)) < 0:
                        flags.append([f.tempId, round(20*cyl.radius, 3),
                                      [round(10*v, 2) for v in point.asArray()]])
                plane = adsk.core.Plane.cast(f.geometry)
                if plane and abs(plane.normal.asArray()[axis]) < 1e-6:
                    parallel += 1
            details.append(dict(body=b.name, box_mm=sizes, zeroDraftPlanes=parallel,
                                offAxisConcave=len(flags), samples=flags[:6], skipped=skipped))
        if details:
            info['detail'] = details
        rows.append(info)
    inspect_part(root.name, root)
    for occ in root.allOccurrences:
        inspect_part(occ.fullPathName, occ.component)
    print(json.dumps(dict(document=app.activeDocument.name, localPullAxis=PULL,
                          matches=len(rows), parts=rows[:LIMIT])))
