---
name: fusion-modeling
description: Inspect, plan or revise Autodesk Fusion 360 products with Codex. Use for live design review, pre-modeling checks, industrial design, ergonomics, DFM, mold pull analysis, unit cost, shipping and native parametric modeling.
---

# Fusion modeling 2.1

Inspect early and plan before creating or changing geometry. Review and planning requests allow read-only Fusion inspection unless the user requests offline work. Keep effort proportional to the change.

1. **Understand the baseline.** Read the brief and relevant DESIGN.md decisions and REVIEW.json issues. For an existing design, inspect the live model when available. Confirm document and revision, look at the assembly in context, then focus on affected parts, mates, parameters and feature dependencies. Use targeted views, sections and measurements as useful. Batch related reads and retain concise findings. If offline, identify the export revision and flag uncertain differences. For new products start with requirements, stock hardware and envelopes.
2. **Check feasibility before modeling.** Identify the root cause. Compare alternatives using sketches on paper, layout dimensions or calculations. Run all applicable checks possible on existing evidence, including pull direction, draft, wall sections, tooling access, tolerance stacks, motion, assembly, servicing and user tasks. Consider cost and packaging when affected. Use [process review](references/dfm.md), [product decisions](references/product.md) and [offline tools](references/offline.md) selectively. Separate baseline measurements from predicted results.
3. **Plan the change.** Resolve conflicts before committing to a shape or part split. State the selected approach, key tradeoff, protected interfaces, ordered edits and acceptance criteria. Identify which checks require new geometry or physical tests. Ask only about unresolved decisions that materially affect the work. For review or planning alone, deliver findings and stop.
4. **Build for hand editing.** Before modeling or cleanup use [editable modeling and cleanup](references/craft.md). Reconfirm target and baseline. Prefer constrained sketches, native solid features and stable component datums. Edit existing drivers first. Remove confirmed superseded work and unused construction after reconnecting dependents. Hiding an obsolete part is insufficient.
5. Follow [review loop](references/review.md) for changed parts and mates. Reuse local reports when file hash and settings match. Return exceptions, comparisons and next decision. Keep meshes, logs and screenshots outside context unless needed. Use [sources](references/sources.md) selectively.

6. Audit editability and cleanup, then save the validated revision in the same document using Fusion version history. Avoid duplicate files and unsolicited exports. Report what was removed, any uncertain dependencies and where to edit key dimensions. Read-only reviews never modify or save designs.

For joint checks, storyboards, motion studies or simulation use [motion and analysis](references/motion.md).

## Live tools

Prefer connected Fusion tools. Local fallback uses Python 3.10+ and the absolute path to scripts/fusion.py with desktop MCP at 127.0.0.1 port 27182.

    python scripts/fusion.py document
    python scripts/fusion.py audit --part "base" --limit 4
    python scripts/fusion.py capabilities
    python scripts/fusion.py scan --part "base" --pull Z
    python scripts/fusion.py tools fusion_mcp_execute

Review arguments against the live schema for call TOOL ARGUMENTS.json. Use --allow-edit only for authorized custom execution and object.readOnly for inspection. Guard edits against changed documents. Inspect state after errors before retrying. Keep project data local unless sharing is requested.
