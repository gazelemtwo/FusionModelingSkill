---
name: fusion-modeling
description: Design, edit or review Autodesk Fusion 360 mechanical parts and assemblies in Codex. Use for native parametric CAD, product layout, manufacturing splits, DFM, assembly and usability reviews, and iterative geometry verification.
---

# Fusion modeling

Keep the brief and evidence in the user's project. Load only the affected part, its interfaces and open issues. Review requests are read-only in Fusion. For revisions preserve a recoverable baseline and work on a new version.

## Design sequence

1. Establish function, stock hardware, loads, datums, movement, user tasks and protected dimensions from available evidence. Distinguish measured, specified and assumed values. Ask for consequential missing decisions only.
2. Lay out envelopes and master sections. Explore overall shape around these constraints. Check reach, access, grip and service paths before details.
3. Split the form by manufacturing process, pull or tool direction, assembly sequence and replacement needs. Compare alternatives when tooling cost or performance depends on the split. Read [DFM](references/dfm.md) for manufacturing decisions.
4. Detail one component at a time using named drivers with units, stable datums, constrained sketches and native features. Reuse approved interfaces. Identify fixed geometry and placeholders. Add attachment, draft and finishing features in a rebuildable order.
5. Run [the review loop](references/review.md) on changed parts and their mates. Distinguish actual tests from proposed improvements. Report unresolved risks and the next discriminating test.

## Fusion access

Prefer connected Fusion tools. Otherwise run Python 3.10+ with the absolute path to scripts/fusion.py in this skill. The local desktop MCP endpoint is 127.0.0.1 port 27182.

    python scripts/fusion.py document
    python scripts/fusion.py scan --limit 10
    python scripts/fusion.py scan --part "base" --pull Z
    python scripts/fusion.py tools fusion_mcp_execute

Use the live schema for custom operations via "call TOOL ARGUMENTS.json". Review project-local arguments before passing --allow-edit for custom execution. Use object.readOnly for inspection. Guard mutations against a changed document. Inspect state after errors before retrying. Without Fusion, identify live checks as pending.

Use [selective sources](references/sources.md) only when outside evidence is needed. Keep CAD and reports local unless the user requests sharing.
