---
name: eac-science-simulation
description: Create, recreate, refine and verify mathematical models, numerical solvers, physics, educational simulations through code and native authoring tools. Use when the requested artifact involves science and simulation or needs scripts/notebooks, data, equations and reproducible plots. Skip tasks whose primary deliverable is unrelated; coordinate with relevant specialists for multi-domain work.
metadata:
  version: 3.0.0
  suite: everything-as-code
---

# EAC Science and Simulation

Produce actual scripts/notebooks, data, equations and reproducible plots. Use independently or alongside `eac-core`; no custom runtime is required.

## Contract and mode
Identify the native deliverable, source/reference, target platform, dimensions/units, fidelity criteria, constraints and permitted tools. Use Creation for original work, Recreation for matching a reference, Refinement for repairing existing work, and Generative for meaningful variation. Combine modes when useful. Never invent missing measurements or treat aesthetic scores as accuracy. Use code-first, code-only when requested; do not replace the requested artifact with an image or send assets externally without permission. Preserve exact supplied assets, licenses and project constraints. Do not install tools or publish/deploy without authorization.

## Production
Specify model equations, assumptions, initial/boundary conditions, units, parameters and solver tolerances; derive analytical baseline when possible; select algorithm for stiffness/stability; separate model from visualization; store seeds and environment.

SymPy for symbolic reference; NumPy/SciPy for numerical methods; domain solvers for validated physics; use appropriate units library and numerical error analysis.

Read [tools and methods](references/tools-and-methods.md) for the domain route and proof plan. Select the highest-fidelity feasible route, check current docs and version where relevant, run a minimal export/reopen if support is uncertain.

## Precision and craft
Compare known cases, dimensional consistency, conservation or invariants; perform timestep/mesh convergence and sensitivity checks; report uncertainty and significant figures; avoid extrapolation beyond model validity.

Read [craft and fidelity](references/craft-and-fidelity.md) for mode-specific checks and comparison limits.

## Verification and delivery
Re-run from source, compare residuals and numerical error against tolerance, test edge conditions and convergence, verify plots reflect raw results; distinguish simulated results from experiment; no medical/engineering certification.

Read [quality and export](references/quality-and-export.md). Render or run actual output; inspect, measure, fix and regenerate until mandatory checks pass or a documented blocker prevents progress. Reopen the final export; regression-test changes. Report requirement, target, observed value, method/version, status (PASS / FAIL / NOT TESTED / NOT APPLICABLE), and evidence path. Deliver source, native files and relevant proof; disclose assumptions and blockers. Never call an output verified if a mandatory gate failed or was not tested. Do not promise universal fidelity, legal clearance, safety or physical performance.

## Optional collaboration
Relevant skills: `eac-data-visualization`, `eac-electronics-robotics`, `eac-animation`. Invoke only installed skills needed for the job. Share the artifact contract, source, units, and acceptance checks; don't independently regenerate authoritative assets.
