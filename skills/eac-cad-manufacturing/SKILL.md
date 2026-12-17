---
name: eac-cad-manufacturing
description: Create, recreate, refine and verify parametric CAD, parts, STEP, STL, assemblies, 3D printing through code and native authoring tools. Use when the requested artifact involves cad and manufacturing or needs parametric source, STEP, STL, technical drawing, fit report. Skip tasks whose primary deliverable is unrelated; coordinate with relevant specialists for multi-domain work.
metadata:
  version: 3.0.0
  suite: everything-as-code
---

# EAC CAD and Manufacturing

Produce actual parametric source, STEP, STL, technical drawing, fit report. Use independently or alongside `eac-core`; no custom runtime is required.

## Contract and mode
Identify the native deliverable, source/reference, target platform, dimensions/units, fidelity criteria, constraints and permitted tools. Use Creation for original work, Recreation for matching a reference, Refinement for repairing existing work, and Generative for meaningful variation. Combine modes when useful. Never invent missing measurements or treat aesthetic scores as accuracy. Use code-first, code-only when requested; do not replace the requested artifact with an image or send assets externally without permission. Preserve exact supplied assets, licenses and project constraints. Do not install tools or publish/deploy without authorization.

## Production
Establish datum, units, dimensioned sketches, constraints and tolerance stack; model positive/negative features parametrically; define assembly mates and explicit clearance convention (total vs per-side); model chamfers/fillets and manufacturing limits; export solid and tessellate with recorded deflection.

CadQuery/OCP or FreeCAD for B-rep solids and STEP; OpenSCAD for CSG and meshes; slicer for machine constraints; trimesh for mesh verification, not substitute for solid kernel.

Read [tools and methods](references/tools-and-methods.md) for the domain route and proof plan. Select the highest-fidelity feasible route, check current docs and version where relevant, run a minimal export/reopen if support is uncertain.

## Precision and craft
Measure dimensions on exported solid against nominal values, preserve feature intent, compare calibrated orthographic views; check wall thickness, tool access, print orientation and bounding box including supports/brim as relevant; do not confuse mesh error with manufacturing accuracy.

Read [craft and fidelity](references/craft-and-fidelity.md) for mode-specific checks and comparison limits.

## Verification and delivery
Reopen STEP with kernel; validate B-rep, number of solids, volume, dimensions and interference/clearance; check STL closed mesh, units via convention, slicer bed limits and support assumptions; physical fit requires measured test print, no certification from CAD alone.

Read [quality and export](references/quality-and-export.md). Render or run actual output; inspect, measure, fix and regenerate until mandatory checks pass or a documented blocker prevents progress. Reopen the final export; regression-test changes. Report requirement, target, observed value, method/version, status (PASS / FAIL / NOT TESTED / NOT APPLICABLE), and evidence path. Deliver source, native files and relevant proof; disclose assumptions and blockers. Never call an output verified if a mandatory gate failed or was not tested. Do not promise universal fidelity, legal clearance, safety or physical performance.

## Optional collaboration
Relevant skills: `eac-3d-modeling`, `eac-packaging-physical`, `eac-games-interactive`, `eac-diagrams-architecture`. Invoke only installed skills needed for the job. Share the artifact contract, source, units, and acceptance checks; don't independently regenerate authoritative assets.
