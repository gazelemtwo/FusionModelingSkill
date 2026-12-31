# Review loop

Keep DESIGN.md and REVIEW.json outside the skill in the project. Start from the brief and current revision. DESIGN.md records protected dimensions, assumptions, architecture, process and decisions with sources. REVIEW.json is an object with revision and issues. Each issue gets a stable id, part, severity, status, evidence, action and retest criterion. Keep history of fixes and test results. Reuse existing IDs. Filter by part locally for large files.

1. Capture baseline measurements. State scenario, method, units, criterion and source. Inventory solids, surfaces, meshes and proxies. Check feature health separately. Treat missing evidence as NOT_RUN.
2. Review manufacturability and user tasks. Record specific findings, separating measured failures from uncertain risks. Prioritize blocked manufacture, assembly or function over cosmetics.
3. If authorized to edit, correct the cause in a new revision. Retest the original criterion and affected neighbors. Flex representative parameters on a copy, restore nominal and confirm rebuild. Check positive clearance and tolerance as well as interference. Verify export and reopen when delivering native files.
4. Close only on evidence. Reopen regressions. Stop at resolved scope, an external decision, missing evidence or two attempts without measurable progress. Never silently waive an issue. Summarize changes, PASS, FAIL, NOT_RUN and justified N/A for the requested scope. Keep supplier or physical checks distinct from CAD results.
