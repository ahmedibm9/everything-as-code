---
name: eac-generative-art
description: Create, recreate, refine and verify procedural visuals, algorithmic art, patterns, generative design through code and native authoring tools. Use when the requested artifact involves generative art or needs generator source, seed manifest, SVG/PNG or shader outputs. Skip tasks whose primary deliverable is unrelated; coordinate with relevant specialists for multi-domain work.
metadata:
  version: 3.0.0
  suite: everything-as-code
---

# EAC Generative Art

Produce actual generator source, seed manifest, SVG/PNG or shader outputs. Use independently or alongside `eac-core`; no custom runtime is required.

## Contract and mode
Identify the native deliverable, source/reference, target platform, dimensions/units, fidelity criteria, constraints and permitted tools. Use Creation for original work, Recreation for matching a reference, Refinement for repairing existing work, and Generative for meaningful variation. Combine modes when useful. Never invent missing measurements or treat aesthetic scores as accuracy. Use code-first, code-only when requested; do not replace the requested artifact with an image or send assets externally without permission. Preserve exact supplied assets, licenses and project constraints. Do not install tools or publish/deploy without authorization.

## Production
Define visual grammar, semantic concept, parameter bounds and seeded randomness; separate structural variables from color; create candidate batches across distinct families; curate by composition and brief; preserve selected seed, code version and parameters.

p5.js or Canvas for procedural drawing; SVG/Paper.js for vectors; GLSL for shaders; Python geometry for mathematical patterns.

Read [tools and methods](references/tools-and-methods.md) for the domain route and proof plan. Select the highest-fidelity feasible route, check current docs and version where relevant, run a minimal export/reopen if support is uncertain.

## Precision and craft
Compare normalized monochrome silhouettes, structural descriptors and layout; reject superficial duplicates; check distribution, intentional variation and visual balance; same seed/environment should reproduce output within documented tolerance.

Read [craft and fidelity](references/craft-and-fidelity.md) for mode-specific checks and comparison limits.

## Verification and delivery
Render representative seeds and edge parameters; inspect actual outputs for overlap/clipping/degeneracy; verify reproducibility and diversity using suitable metrics plus visual review; no worldwide uniqueness claims.

Read [quality and export](references/quality-and-export.md). Render or run actual output; inspect, measure, fix and regenerate until mandatory checks pass or a documented blocker prevents progress. Reopen the final export; regression-test changes. Report requirement, target, observed value, method/version, status (PASS / FAIL / NOT TESTED / NOT APPLICABLE), and evidence path. Deliver source, native files and relevant proof; disclose assumptions and blockers. Never call an output verified if a mandatory gate failed or was not tested. Do not promise universal fidelity, legal clearance, safety or physical performance.

## Optional collaboration
Relevant skills: `eac-graphic-design`, `eac-animation`, `eac-typography`, `eac-packaging-physical`. Invoke only installed skills needed for the job. Share the artifact contract, source, units, and acceptance checks; don't independently regenerate authoritative assets.
