---
name: eac-documents-publishing
description: Create, recreate, refine and verify PDF, DOCX, books, exams, reports, typesetting through code and native authoring tools. Use when the requested artifact involves documents and publishing or needs editable source/DOCX, PDF, page proofs. Skip tasks whose primary deliverable is unrelated; coordinate with relevant specialists for multi-domain work.
metadata:
  version: 3.0.0
  suite: everything-as-code
---

# EAC Documents and Publishing

Produce actual editable source/DOCX, PDF, page proofs. Use independently or alongside `eac-core`; no custom runtime is required.

## Contract and mode
Identify the native deliverable, source/reference, target platform, dimensions/units, fidelity criteria, constraints and permitted tools. Use Creation for original work, Recreation for matching a reference, Refinement for repairing existing work, and Generative for meaningful variation. Combine modes when useful. Never invent missing measurements or treat aesthetic scores as accuracy. Use code-first, code-only when requested; do not replace the requested artifact with an image or send assets externally without permission. Preserve exact supplied assets, licenses and project constraints. Do not install tools or publish/deploy without authorization.

## Production
Define page size, margins, grid, paragraph styles, headings, tables, pagination and required content; handle complex scripts with shaping-aware engine; use real text and accessible structure when possible; separate source content and layout; avoid brittle manual page positions.

Typst or LaTeX for controlled typesetting; python-docx for editable Word; Pandoc for conversions where fidelity permits; use PDF parser and actual renderer.

Read [tools and methods](references/tools-and-methods.md) for the domain route and proof plan. Select the highest-fidelity feasible route, check current docs and version where relevant, run a minimal export/reopen if support is uncertain.

## Precision and craft
Proof at intended page size; match reference page bounds, typography, leading, breaks and headers; verify actual text content and answer keys against source; prevent widows/orphans and split rows where inappropriate.

Read [craft and fidelity](references/craft-and-fidelity.md) for mode-specific checks and comparison limits.

## Verification and delivery
Reopen PDF/DOCX; check pages, text extraction, required headings/content, font embedding as appropriate; render every page and inspect clipping, missing glyphs and alignment; distinguish editable DOCX from fixed PDF.

Read [quality and export](references/quality-and-export.md). Render or run actual output; inspect, measure, fix and regenerate until mandatory checks pass or a documented blocker prevents progress. Reopen the final export; regression-test changes. Report requirement, target, observed value, method/version, status (PASS / FAIL / NOT TESTED / NOT APPLICABLE), and evidence path. Deliver source, native files and relevant proof; disclose assumptions and blockers. Never call an output verified if a mandatory gate failed or was not tested. Do not promise universal fidelity, legal clearance, safety or physical performance.

## Optional collaboration
Relevant skills: `eac-typography`, `eac-graphic-design`, `eac-presentations`, `eac-data-visualization`. Invoke only installed skills needed for the job. Share the artifact contract, source, units, and acceptance checks; don't independently regenerate authoritative assets.
