# FusionModelingSkill

Version 2.0.1 uses read-only Fusion inspection early in planning. Check the current design, compare fixes and define acceptance tests before creating or changing geometry. After authorized edits, verify the actual result and its interfaces. Python 3.10+ standard library only.

## Review the current design

> Use $fusion-modeling to inspect my active assembly. Look at the housing and its mating parts, check manufacturing and service access, and propose an ordered fix with measurable tests. Leave the CAD unchanged.

For an implementation request the same checks precede modeling. The skill can proceed with authorized work once the design questions are resolved.

## Optional offline review

> Use $fusion-modeling to review an existing design from my local exports. Compare two manufacturing splits, user tasks, assembly cost and shipping. Prepare an edit plan and acceptance checks. Leave Fusion closed.

From the checkout, try a single closed binary STL in millimetres.

    python fusion-modeling/scripts/mold.py part.stl --out review/first
    python -m unittest discover -s tests

The [offline guide](fusion-modeling/references/offline.md) explains projected SVG maps, X/Y/Z obstruction screening, draft magnitude, sampled wall spans, issue history and the carton and cost calculator. See [product planning](fusion-modeling/references/product.md) for design tradeoffs. Reports are evidence for review, not tooling approval.

## Install or update

Clone this repo and review its contents. From the checkout run `python sync.py`. It copies fusion-modeling to CODEX_HOME/skills (default ~/.codex/skills) and moves an existing copy to skill-backups under that home. Edit in the checkout. After reviewing updates run the same command again. Sync is one-way and manual. Start a new Codex thread to pick up changes.

For live inspection enable Fusion's desktop MCP server on localhost port 27182 and open a design. Test from the checkout with

    python fusion-modeling/scripts/fusion.py document
    python fusion-modeling/scripts/fusion.py scan --limit 5
    python fusion-modeling/scripts/fusion.py scan --part "base" --pull Z

The fixed probes use the local script tool in read-only mode. Only run reviewed custom arguments with --allow-edit. A missing part returns exit code 2. No API keys, model packs or Palmetto required.

## Try in a project folder

> Use $fusion-modeling to review the active housing for a two-piece injection mold. Compare pull directions, identify likely obstructions and service access issues, and save DESIGN.md and REVIEW.json here. Leave Fusion unchanged.

> Use $fusion-modeling to resolve the first open issue on a copy and retest its mates. Show the evidence before closing the issue.

The live [BRep screen](fusion-modeling/references/dfm.md) finds planar draft candidates and angled concave cylinders. It cannot prove mold release, detect every undercut or inspect meshes. Review results against the actual tooling plan. Keep project records outside this checkout. Online searches are optional and send search terms to the selected service.

MIT. Adapted from [mattward5500/fusion-modeling-agent](https://github.com/mattward5500/fusion-modeling-agent). See [upstream notice](fusion-modeling/LICENSE).
