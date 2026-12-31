---
name: fusion-modeling
description: Plan, review or revise Autodesk Fusion 360 products with Codex. Use for offline CAD planning, industrial design, ergonomics, DFM, mold pull analysis, unit cost, shipping and native parametric modeling.
---

# Fusion modeling 2.0

Start offline. For small tasks keep the plan proportional. Review and planning requests leave CAD untouched.

1. Read only the brief, relevant DESIGN.md decisions, open REVIEW.json issues and matching exports. Identify revision, objectives, protected interfaces, unknowns and user tasks. Label measured, specified and estimated inputs. Never treat an older export as live evidence.
2. Plan from function to form. Place hardware, motion, assembly paths and hand access in a master layout. Compare viable shapes and manufacturing splits before detailing. Use [product decisions](references/product.md) for ergonomics, industrial design, cost or shipping. Use [process review](references/dfm.md) for DFM and [offline tools](references/offline.md) for local geometry and option comparisons.
3. For an existing design isolate causes first. Record a compact change plan with the chosen architecture, rejected tradeoff, ordered feature edits, dependencies, protected dimensions and measurable acceptance tests. Leave unknowns open. Ask only for decisions that change the next step.
4. Stop here for plan-only requests. Otherwise use Fusion only when a specific missing observation or authorized CAD edit requires it. Prefer one filtered query to full inventories. Verify active identity and revision. Preserve a baseline. Implement a coherent group of edits using named drivers, stable datums, constrained sketches and native features.
5. Follow [review loop](references/review.md) for changed parts and mates. Reuse local reports when file hash and settings match. Return exceptions, comparisons and next decision. Keep meshes, logs and screenshots outside context unless needed. Use [sources](references/sources.md) selectively.

## Live tools

Prefer connected Fusion tools. Local fallback uses Python 3.10+ and the absolute path to scripts/fusion.py with desktop MCP at 127.0.0.1 port 27182.

    python scripts/fusion.py document
    python scripts/fusion.py scan --part "base" --pull Z
    python scripts/fusion.py tools fusion_mcp_execute

Review arguments against the live schema for call TOOL ARGUMENTS.json. Use --allow-edit only for authorized custom execution and object.readOnly for inspection. Guard edits against changed documents. Inspect state after errors before retrying. Keep project data local unless sharing is requested.
