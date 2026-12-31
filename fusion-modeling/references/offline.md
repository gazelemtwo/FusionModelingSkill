# Offline tools

Run Python 3.10+ using absolute script paths from this skill and project-local inputs and outputs. No network or Fusion needed. Keep different revisions in the same coordinate frame. Read the summary before requesting detail.

    python scripts/mold.py part.stl --out review/r1 --grid 96 --profile profile.json
    python scripts/track.py REVIEW.json review/r1.json DFM-01 Z
    python scripts/options.py profile.json

## Mold screen

Supply a single outward-wound, watertight binary STL in mm per part. Use a fresh output prefix. Omit --profile for a provisional 1 degree screen. Only draft_deg and optional chord_mm are read by mold.py. Resolve the threshold against the supplier. --grid is samples per dimension (16 to 320). Higher grids and large meshes cost more time. The JSON records settings, mesh SHA, volume, sample locations and metrics. The SVG marks projected obstruction candidates in red, uncertain samples amber. It does not modify Fusion.

- For each principal pull axis, a sampled ray crossing several separated material intervals indicates possible trapped space. Percentages use resolved rays meeting material. Gap examples give the two projection coordinates followed by the first gap endpoints along pull. Compare axes for the same part, then inspect sections. Missed narrow features, edge contacts, inserts and side actions require judgment.
- Draft magnitude is arcsine of the absolute unit normal projection onto pull. The shallow metric is the percentage of triangle area below threshold. No core/cavity assignment or signed draft. Tessellation matters.
- Normal samples use 96 deterministic area-weighted points and first outward exits with nearly opposed normals. Directional chords are separate near-normal spans. Both can span entire ribs or sidewalls end to end. Inspect outliers and sample count. Neither is a minimum thickness guarantee. Validate critical locations in native sections.
- Repeat close calls at higher resolution. Do not use any single metric as mold approval. track.py appends evidence to an existing issue, skips exact repeats, reopens closed issues for recheck and returns percentage-point changes for comparable settings. Verify part, alignment and revision manually. It never certifies a fix.

## Cost and carton inputs

Illustrative JSON only. Replace all commercial assumptions. Use one currency throughout. Tooling is fixed, remaining prices per shipped unit. Use one unit per carton.

    {
      "draft_deg": 1, "chord_mm": [2,4],
      "units": 500, "labor_hour": 30,
      "divisor_cm3_kg": 5000, "pallet_mm": [1200,1000,1300],
      "options": [
        {"name":"Example","carton_mm":[400,220,180],"gross_kg":3,
         "parts":30,"packaging":4,"assembly_min":6,"freight_quote":10,"tooling":5000}
      ]
    }

Only include divisor and pallet if known. Pallet height is usable stack space. Count assumes uniform upright layers and allowed rotation in plan, ignoring load limits and mixed orientations. Dimensional mass is raw. Freight uses the supplied quote, without automatic tariff, tax or surcharge calculations. Run separate quantities to test volume sensitivity.
