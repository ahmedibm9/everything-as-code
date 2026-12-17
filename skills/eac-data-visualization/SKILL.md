---
name: eac-data-visualization
description: Create, recreate, refine and verify charts, dashboards, infographics, data graphics through code and native authoring tools. Use when the requested artifact involves data visualization or needs data, chart spec, SVG/HTML or accessible report. Skip tasks whose primary deliverable is unrelated; coordinate with relevant specialists for multi-domain work.
metadata:
  version: 3.0.0
  suite: everything-as-code
---

# EAC Data Visualization

Produce actual data, chart spec, SVG/HTML or accessible report. Use independently or alongside `eac-core`; no custom runtime is required.

## Contract and mode
Identify the native deliverable, source/reference, target platform, dimensions/units, fidelity criteria, constraints and permitted tools. Use Creation for original work, Recreation for matching a reference, Refinement for repairing existing work, and Generative for meaningful variation. Combine modes when useful. Never invent missing measurements or treat aesthetic scores as accuracy. Use code-first, code-only when requested; do not replace the requested artifact with an image or send assets externally without permission. Preserve exact supplied assets, licenses and project constraints. Do not install tools or publish/deploy without authorization.

## Production
Validate schema, units, missing values and aggregation; choose encoding appropriate to question; make scale and transformations explicit; preserve raw values and source; use accessible contrast, direct labels and uncertainty where justified.

Vega-Lite for declarative charts; D3 for bespoke graphics; Plotly for interactive exploration; matplotlib for static scientific plots.

Read [tools and methods](references/tools-and-methods.md) for the domain route and proof plan. Select the highest-fidelity feasible route, check current docs and version where relevant, run a minimal export/reopen if support is uncertain.

## Precision and craft
Compare plotted marks and labels to source, check axes baselines/log scales, date/timezone and rounding; avoid deceptive area, dual axes or truncation; match reference style without inheriting misleading encoding.

Read [craft and fidelity](references/craft-and-fidelity.md) for mode-specific checks and comparison limits.

## Verification and delivery
Recompute aggregates independently; inspect exported graphic and interactive tooltips/filter state; check axis labels, units, legends, overflow and keyboard alternatives where applicable; verify accessibility of non-color distinctions.

Read [quality and export](references/quality-and-export.md). Render or run actual output; inspect, measure, fix and regenerate until mandatory checks pass or a documented blocker prevents progress. Reopen the final export; regression-test changes. Report requirement, target, observed value, method/version, status (PASS / FAIL / NOT TESTED / NOT APPLICABLE), and evidence path. Deliver source, native files and relevant proof; disclose assumptions and blockers. Never call an output verified if a mandatory gate failed or was not tested. Do not promise universal fidelity, legal clearance, safety or physical performance.

## Optional collaboration
Relevant skills: `eac-science-simulation`, `eac-ui-ux`, `eac-presentations`, `eac-documents-publishing`. Invoke only installed skills needed for the job. Share the artifact contract, source, units, and acceptance checks; don't independently regenerate authoritative assets.
