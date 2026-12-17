---
name: eac-architecture-interiors
description: Create, recreate, refine and verify BIM, floor plans, room layout, architectural concept, IFC through code and native authoring tools. Use when the requested artifact involves architecture and interiors or needs dimensioned plans, IFC/DXF/model source, rendered proof. Skip tasks whose primary deliverable is unrelated; coordinate with relevant specialists for multi-domain work.
metadata:
  version: 3.0.0
  suite: everything-as-code
---

# EAC Architecture and Interiors

Produce actual dimensioned plans, IFC/DXF/model source, rendered proof. Use independently or alongside `eac-core`; no custom runtime is required.

## Contract and mode
Identify the native deliverable, source/reference, target platform, dimensions/units, fidelity criteria, constraints and permitted tools. Use Creation for original work, Recreation for matching a reference, Refinement for repairing existing work, and Generative for meaningful variation. Combine modes when useful. Never invent missing measurements or treat aesthetic scores as accuracy. Use code-first, code-only when requested; do not replace the requested artifact with an image or send assets externally without permission. Preserve exact supplied assets, licenses and project constraints. Do not install tools or publish/deploy without authorization.

## Production
Establish survey/reference dimensions, story heights, wall thicknesses, openings, circulation and furniture clearances; model consistent coordinate system and levels; separate existing conditions, proposed changes and unknowns; preserve IFC entities when requested.

IfcOpenShell for IFC/BIM; FreeCAD or CAD for measured geometry; Blender for conceptual render; specialist software for code/structural checks where authorized.

Read [tools and methods](references/tools-and-methods.md) for the domain route and proof plan. Select the highest-fidelity feasible route, check current docs and version where relevant, run a minimal export/reopen if support is uncertain.

## Precision and craft
Measure plans and sections against authoritative dimensions, check opening alignment and room area, inspect spatial clashes and clearances; distinguish concept from construction documents and jurisdiction-specific code compliance.

Read [craft and fidelity](references/craft-and-fidelity.md) for mode-specific checks and comparison limits.

## Verification and delivery
Reopen IFC/DXF and inspect entities, units, geometry, dimensions and room connectivity; verify plan and model consistency; flag structural/fire/accessibility review as required, no construction certification.

Read [quality and export](references/quality-and-export.md). Render or run actual output; inspect, measure, fix and regenerate until mandatory checks pass or a documented blocker prevents progress. Reopen the final export; regression-test changes. Report requirement, target, observed value, method/version, status (PASS / FAIL / NOT TESTED / NOT APPLICABLE), and evidence path. Deliver source, native files and relevant proof; disclose assumptions and blockers. Never call an output verified if a mandatory gate failed or was not tested. Do not promise universal fidelity, legal clearance, safety or physical performance.

## Optional collaboration
Relevant skills: `eac-cad-manufacturing`, `eac-3d-modeling`, `eac-cgi-rendering`, `eac-maps-gis`. Invoke only installed skills needed for the job. Share the artifact contract, source, units, and acceptance checks; don't independently regenerate authoritative assets.
