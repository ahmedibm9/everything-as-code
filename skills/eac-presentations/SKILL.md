---
name: eac-presentations
description: Create, recreate, refine and verify slide decks, editable PPTX, Slidev, keynote-style layouts through code and native authoring tools. Use when the requested artifact involves presentations or needs PPTX or agreed editable deck source, PDF/PNG previews. Skip tasks whose primary deliverable is unrelated; coordinate with relevant specialists for multi-domain work.
metadata:
  version: 3.0.0
  suite: everything-as-code
---

# EAC Presentations

Produce actual PPTX or agreed editable deck source, PDF/PNG previews. Use independently or alongside `eac-core`; no custom runtime is required.

## Contract and mode
Identify the native deliverable, source/reference, target platform, dimensions/units, fidelity criteria, constraints and permitted tools. Use Creation for original work, Recreation for matching a reference, Refinement for repairing existing work, and Generative for meaningful variation. Combine modes when useful. Never invent missing measurements or treat aesthetic scores as accuracy. Use code-first, code-only when requested; do not replace the requested artifact with an image or send assets externally without permission. Preserve exact supplied assets, licenses and project constraints. Do not install tools or publish/deploy without authorization.

## Production
Define audience, narrative, slide size and content hierarchy; use intentional grids, editable text/shapes/charts, speaker notes as requested; compute text bounds with actual fonts; preserve charts/data and assets; avoid rasterizing whole slide unless explicitly requested.

PptxGenJS for native editable PPTX; Slidev/Marp for code-authored web decks; LibreOffice or available native viewer for proof; verify unsupported features before export.

Read [tools and methods](references/tools-and-methods.md) for the domain route and proof plan. Select the highest-fidelity feasible route, check current docs and version where relevant, run a minimal export/reopen if support is uncertain.

## Precision and craft
Match template masters, fonts, alignment, spacing and aspect ratio; render every slide, assess hierarchy and reading order; inspect Arabic shaping and line wrap in target renderer; preserve editability where promised.

Read [craft and fidelity](references/craft-and-fidelity.md) for mode-specific checks and comparison limits.

## Verification and delivery
Reopen PPTX and inspect slide count, dimensions, text, notes and editable objects; render all slides and check overflow/cropping/contrast; compare chart values with fixture; disclose renderer differences and unsupported transitions.

Read [quality and export](references/quality-and-export.md). Render or run actual output; inspect, measure, fix and regenerate until mandatory checks pass or a documented blocker prevents progress. Reopen the final export; regression-test changes. Report requirement, target, observed value, method/version, status (PASS / FAIL / NOT TESTED / NOT APPLICABLE), and evidence path. Deliver source, native files and relevant proof; disclose assumptions and blockers. Never call an output verified if a mandatory gate failed or was not tested. Do not promise universal fidelity, legal clearance, safety or physical performance.

## Optional collaboration
Relevant skills: `eac-graphic-design`, `eac-documents-publishing`, `eac-data-visualization`, `eac-typography`. Invoke only installed skills needed for the job. Share the artifact contract, source, units, and acceptance checks; don't independently regenerate authoritative assets.
