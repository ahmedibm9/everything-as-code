---
name: eac-packaging-physical
description: Create, recreate, refine and verify packaging, dielines, labels, product mockups, folding cartons through code and native authoring tools. Use when the requested artifact involves packaging and physical design or needs dimensioned dieline SVG/PDF/DXF, editable source, mockup. Skip tasks whose primary deliverable is unrelated; coordinate with relevant specialists for multi-domain work.
metadata:
  version: 3.0.0
  suite: everything-as-code
---

# EAC Packaging and Physical Design

Produce actual dimensioned dieline SVG/PDF/DXF, editable source, mockup. Use independently or alongside `eac-core`; no custom runtime is required.

## Contract and mode
Identify the native deliverable, source/reference, target platform, dimensions/units, fidelity criteria, constraints and permitted tools. Use Creation for original work, Recreation for matching a reference, Refinement for repairing existing work, and Generative for meaningful variation. Combine modes when useful. Never invent missing measurements or treat aesthetic scores as accuracy. Use code-first, code-only when requested; do not replace the requested artifact with an image or send assets externally without permission. Preserve exact supplied assets, licenses and project constraints. Do not install tools or publish/deploy without authorization.

## Production
Define product dimensions, material thickness, panel sequence, grain direction if known, closure and tolerances; model fold/cut/perf layers separately; reserve bleed/safe areas per vendor; place copy and barcode without distorting.

SVG/DXF for precise dielines; CAD for dimensional fit; Blender for mockups; use printer/vendor templates as authority.

Read [tools and methods](references/tools-and-methods.md) for the domain route and proof plan. Select the highest-fidelity feasible route, check current docs and version where relevant, run a minimal export/reopen if support is uncertain.

## Precision and craft
Measure flat and folded dimensions, flap overlap, seam orientation and artwork alignment; test fold logic and fit with physical prototype if required; verify color/spot layers with vendor rather than assume universal settings.

Read [craft and fidelity](references/craft-and-fidelity.md) for mode-specific checks and comparison limits.

## Verification and delivery
Reopen dieline and measure scale; check closed cut contours, distinct line types and no artwork on forbidden areas; inspect print proof, verify barcode only if supported by actual scanner/validator; mark physical fit untested.

Read [quality and export](references/quality-and-export.md). Render or run actual output; inspect, measure, fix and regenerate until mandatory checks pass or a documented blocker prevents progress. Reopen the final export; regression-test changes. Report requirement, target, observed value, method/version, status (PASS / FAIL / NOT TESTED / NOT APPLICABLE), and evidence path. Deliver source, native files and relevant proof; disclose assumptions and blockers. Never call an output verified if a mandatory gate failed or was not tested. Do not promise universal fidelity, legal clearance, safety or physical performance.

## Optional collaboration
Relevant skills: `eac-graphic-design`, `eac-cad-manufacturing`, `eac-cgi-rendering`. Invoke only installed skills needed for the job. Share the artifact contract, source, units, and acceptance checks; don't independently regenerate authoritative assets.
