# FusionModelingSkill

A lightweight Codex skill for Autodesk Fusion. Start with real interfaces, design the overall form, decide how to divide it for manufacturing, then detail and verify each part. v0.1 uses Python 3.10+ standard library only.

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

The [geometry screen](fusion-modeling/references/dfm.md) finds planar draft candidates and angled concave cylinders. It cannot prove mold release, detect every undercut or inspect meshes. Review results against the actual tooling plan. Keep project records outside this checkout. Online searches are optional and send search terms to the selected service.

MIT. Adapted from [mattward5500/fusion-modeling-agent](https://github.com/mattward5500/fusion-modeling-agent). See [upstream notice](fusion-modeling/LICENSE).
