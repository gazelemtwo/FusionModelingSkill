# Manufacturing decomposition

For each proposed part record process, material, finish, quantity assumption and an economical tool approach. Preserve the functional and appearance surfaces. Compare tooling actions against extra assembly and seam cost.

## Molding

- Choose core, cavity, pull axis and parting line. Trace withdrawal from both sides through sections. Look for blocked paths behind lips, vents, hooks, internal shelves and transverse holes. Consider moving the split, opening a notch to the seam, a separate insert, drilling or a slide. Verify the changed part still retains its mates.
- Check local draft and texture against tool depth and resin guidance. Sample nominal walls and transitions, including rib and boss roots. Look for sink, isolated thick masses, knife edges, deep cores, weak shutoffs and abrupt section changes. Record inaccessible geometry. Flag gating, weld lines, shrink, cooling, ejection and cosmetic surfaces for toolmaker review.
- The scan uses component-local coordinates in mm. Detail requires --part, matched against occurrence paths. Compare matches with returned rows. Hidden occurrences can appear. zeroDraftPlanes counts planar faces parallel to the chosen pull axis, including openings and splits. offAxisConcave counts inward cylindrical faces whose axes deviate from pull, including fillets and partial cylinders. Samples are temporary face ID, diameter and a point on the surface. IDs expire on edits. Review in section before classifying an issue. These are candidates only. No visibility, thickness map, obstruction proof, mesh analysis or tooling approval is implied.

## Other processes

For CNC check holding, setups, cutter radius, reach, relief and inspection. For turning check tool runout, work support and interrupted cuts. For printing check orientation, anisotropy, supports, warp, fit coupons and assembly. Avoid assuming print success transfers to a mold.

## Assembly and use

Trace insertion, driver and hand clearance, tolerance extremes, cable routing and reverse removal. Exercise moving interfaces over travel. Identify user mistakes, pinch points, cleaning, grip and access. For critical gaps use worst-case occupied versus available dimensions with datum offsets. Keep safety and strength questions open for qualified evaluation.
