---
name: eac-3d-modeling
description: Create, recreate, refine and verify mesh modeling, sculpting, GLB, OBJ, topology, UVs through code and native authoring tools. Use when the requested artifact involves 3d modeling or needs editable BLEND/source, GLB/OBJ, mesh previews. Skip tasks whose primary deliverable is unrelated; coordinate with relevant specialists for multi-domain work.
metadata:
  version: 3.0.0
  suite: everything-as-code
---

# EAC 3D Modeling

Produce actual editable BLEND/source, GLB/OBJ, mesh previews. Use independently or alongside `eac-core`; no custom runtime is required.

## Contract and mode
Identify the native deliverable, source/reference, target platform, dimensions/units, fidelity criteria, constraints and permitted tools. Use Creation for original work, Recreation for matching a reference, Refinement for repairing existing work, and Generative for meaningful variation. Combine modes when useful. Never invent missing measurements or treat aesthetic scores as accuracy. Use code-first, code-only when requested; do not replace the requested artifact with an image or send assets externally without permission. Preserve exact supplied assets, licenses and project constraints. Do not install tools or publish/deploy without authorization.

## Production
Set units, axes, origin and reference camera; block silhouette then refine topology and features; use meaningful mesh edge flow, normals, UVs and modifiers; preserve editable objects, material slots and transforms; use real mesh geometry where required.

Blender Python for mesh and modifier workflows; trimesh for inspection; Three.js for web preview; CAD kernel for dimension-critical solid parts instead of mesh-only approximation.

Read [tools and methods](references/tools-and-methods.md) for the domain route and proof plan. Select the highest-fidelity feasible route, check current docs and version where relevant, run a minimal export/reopen if support is uncertain.

## Precision and craft
Compare orthographic front/side/top and perspective only under matched camera; quantify bounds and landmark distances from calibrated data; do not infer unseen back geometry or scale from single photo; distinguish sculpt detail from manufacturing features.

Read [craft and fidelity](references/craft-and-fidelity.md) for mode-specific checks and comparison limits.

## Verification and delivery
Check actual exported mesh bounds, faces, normals, degenerate triangles, manifoldness when required, UV/material bindings and scene transforms; reopen GLB or OBJ and inspect multi-view; check mesh density vs use case.

Read [quality and export](references/quality-and-export.md). Render or run actual output; inspect, measure, fix and regenerate until mandatory checks pass or a documented blocker prevents progress. Reopen the final export; regression-test changes. Report requirement, target, observed value, method/version, status (PASS / FAIL / NOT TESTED / NOT APPLICABLE), and evidence path. Deliver source, native files and relevant proof; disclose assumptions and blockers. Never call an output verified if a mandatory gate failed or was not tested. Do not promise universal fidelity, legal clearance, safety or physical performance.

## Optional collaboration
Relevant skills: `eac-cgi-rendering`, `eac-cad-manufacturing`, `eac-games-interactive`. Invoke only installed skills needed for the job. Share the artifact contract, source, units, and acceptance checks; don't independently regenerate authoritative assets.
