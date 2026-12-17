---
name: eac-textile-fabrication
description: Create, recreate, refine and verify embroidery, laser cutting, CNC, stitch/path generation through code and native authoring tools. Use when the requested artifact involves textile and fabrication or needs DST/PES or machine-approved DXF/SVG, editable source, simulation proof. Skip tasks whose primary deliverable is unrelated; coordinate with relevant specialists for multi-domain work.
metadata:
  version: 3.0.0
  suite: everything-as-code
---

# EAC Textile and Fabrication

Produce actual DST/PES or machine-approved DXF/SVG, editable source, simulation proof. Use independently or alongside `eac-core`; no custom runtime is required.

## Contract and mode
Identify the native deliverable, source/reference, target platform, dimensions/units, fidelity criteria, constraints and permitted tools. Use Creation for original work, Recreation for matching a reference, Refinement for repairing existing work, and Generative for meaningful variation. Combine modes when useful. Never invent missing measurements or treat aesthetic scores as accuracy. Use code-first, code-only when requested; do not replace the requested artifact with an image or send assets externally without permission. Preserve exact supplied assets, licenses and project constraints. Do not install tools or publish/deploy without authorization.

## Production
Define material, machine model, working area, units, tool/needle size and vendor constraints; generate ordered stitch/cut paths, account for density, underlay, trims or kerf as applicable; separate design geometry from machine instructions.

PyEmbroidery for supported stitch formats; SVG/DXF for laser paths; machine-specific CAM/postprocessor for CNC; never assume generic G-code safe.

Read [tools and methods](references/tools-and-methods.md) for the domain route and proof plan. Select the highest-fidelity feasible route, check current docs and version where relevant, run a minimal export/reopen if support is uncertain.

## Precision and craft
Measure actual path extents, stitch lengths/density or kerf compensation, check direction and ordering; inspect simulation and material-specific limits; avoid invented feed/speed or power values; require operator review before machine execution.

Read [craft and fidelity](references/craft-and-fidelity.md) for mode-specific checks and comparison limits.

## Verification and delivery
Reopen exported format, check path/stitch counts, extents, travel and jumps, closed contours and duplicate cuts; verify machine-specific format and simulation, mark physical result untested; no automatic machine operation.

Read [quality and export](references/quality-and-export.md). Render or run actual output; inspect, measure, fix and regenerate until mandatory checks pass or a documented blocker prevents progress. Reopen the final export; regression-test changes. Report requirement, target, observed value, method/version, status (PASS / FAIL / NOT TESTED / NOT APPLICABLE), and evidence path. Deliver source, native files and relevant proof; disclose assumptions and blockers. Never call an output verified if a mandatory gate failed or was not tested. Do not promise universal fidelity, legal clearance, safety or physical performance.

## Optional collaboration
Relevant skills: `eac-graphic-design`, `eac-cad-manufacturing`, `eac-packaging-physical`. Invoke only installed skills needed for the job. Share the artifact contract, source, units, and acceptance checks; don't independently regenerate authoritative assets.
