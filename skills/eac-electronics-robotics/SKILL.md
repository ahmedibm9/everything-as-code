---
name: eac-electronics-robotics
description: Create, recreate, refine and verify schematics, PCB, netlists, BOM, URDF and robot models through code and native authoring tools. Use when the requested artifact involves electronics and robotics or needs KiCad project/netlist/BOM, URDF, simulation source. Skip tasks whose primary deliverable is unrelated; coordinate with relevant specialists for multi-domain work.
metadata:
  version: 3.0.0
  suite: everything-as-code
---

# EAC Electronics and Robotics

Produce actual KiCad project/netlist/BOM, URDF, simulation source. Use independently or alongside `eac-core`; no custom runtime is required.

## Contract and mode
Identify the native deliverable, source/reference, target platform, dimensions/units, fidelity criteria, constraints and permitted tools. Use Creation for original work, Recreation for matching a reference, Refinement for repairing existing work, and Generative for meaningful variation. Combine modes when useful. Never invent missing measurements or treat aesthetic scores as accuracy. Use code-first, code-only when requested; do not replace the requested artifact with an image or send assets externally without permission. Preserve exact supplied assets, licenses and project constraints. Do not install tools or publish/deploy without authorization.

## Production
Define power domains, signal levels, pinout, current and thermal limits, constraints and component availability; separate schematic/netlist from layout; select footprints by actual package; for robotics define link frames, joints, inertias and limits; simulate before hardware claims.

KiCad CLI/native project for ERC/DRC; SKiDL for programmatic netlists; URDF/ROS or MuJoCo for robot models; verify exact datasheets and footprints.

Read [tools and methods](references/tools-and-methods.md) for the domain route and proof plan. Select the highest-fidelity feasible route, check current docs and version where relevant, run a minimal export/reopen if support is uncertain.

## Precision and craft
Check pin mapping against datasheets, power and ground return, clearance constraints and connector orientation; measure robot geometry and units, joint axes and motion limits; never guess electrical ratings or certify safety from a schematic.

Read [craft and fidelity](references/craft-and-fidelity.md) for mode-specific checks and comparison limits.

## Verification and delivery
Run ERC/DRC on actual design if tools exist, reconcile BOM and netlist, inspect footprint orientation and layout; parse URDF, validate positive inertias and limits, simulate motion; hardware tests and specialist review required for physical safety.

Read [quality and export](references/quality-and-export.md). Render or run actual output; inspect, measure, fix and regenerate until mandatory checks pass or a documented blocker prevents progress. Reopen the final export; regression-test changes. Report requirement, target, observed value, method/version, status (PASS / FAIL / NOT TESTED / NOT APPLICABLE), and evidence path. Deliver source, native files and relevant proof; disclose assumptions and blockers. Never call an output verified if a mandatory gate failed or was not tested. Do not promise universal fidelity, legal clearance, safety or physical performance.

## Optional collaboration
Relevant skills: `eac-cad-manufacturing`, `eac-science-simulation`, `eac-diagrams-architecture`. Invoke only installed skills needed for the job. Share the artifact contract, source, units, and acceptance checks; don't independently regenerate authoritative assets.
