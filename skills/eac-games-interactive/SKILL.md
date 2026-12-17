---
name: eac-games-interactive
description: Create, recreate, refine and verify games, WebGL, Three.js, interactive 3D, simulations with controls through code and native authoring tools. Use when the requested artifact involves games and interactive experiences or needs runnable source project, assets, playable build. Skip tasks whose primary deliverable is unrelated; coordinate with relevant specialists for multi-domain work.
metadata:
  version: 3.0.0
  suite: everything-as-code
---

# EAC Games and Interactive Experiences

Produce actual runnable source project, assets, playable build. Use independently or alongside `eac-core`; no custom runtime is required.

## Contract and mode
Identify the native deliverable, source/reference, target platform, dimensions/units, fidelity criteria, constraints and permitted tools. Use Creation for original work, Recreation for matching a reference, Refinement for repairing existing work, and Generative for meaningful variation. Combine modes when useful. Never invent missing measurements or treat aesthetic scores as accuracy. Use code-first, code-only when requested; do not replace the requested artifact with an image or send assets externally without permission. Preserve exact supplied assets, licenses and project constraints. Do not install tools or publish/deploy without authorization.

## Production
Define core loop, input map, states, physics/time step, camera, assets and target device; separate simulation from rendering; implement actual controls and feedback; manage asset loading and cleanup; support keyboard/touch where requested.

Three.js for web 3D; Phaser for 2D; Godot for full games; choose native engine based on target and performance; use browser automation or engine test tools.

Read [tools and methods](references/tools-and-methods.md) for the domain route and proof plan. Select the highest-fidelity feasible route, check current docs and version where relevant, run a minimal export/reopen if support is uncertain.

## Precision and craft
Measure state and motion against expected behavior, verify coordinate transforms and collision bounds; compare frame/camera and animation reference only under matched settings; optimize after profiling, not guessed FPS.

Read [craft and fidelity](references/craft-and-fidelity.md) for mode-specific checks and comparison limits.

## Verification and delivery
Run playable build, test input/state transitions, reset, boundaries and collisions; inspect actual frames, measure performance on stated environment, test resize and asset loading; no unsupported device compatibility claims.

Read [quality and export](references/quality-and-export.md). Render or run actual output; inspect, measure, fix and regenerate until mandatory checks pass or a documented blocker prevents progress. Reopen the final export; regression-test changes. Report requirement, target, observed value, method/version, status (PASS / FAIL / NOT TESTED / NOT APPLICABLE), and evidence path. Deliver source, native files and relevant proof; disclose assumptions and blockers. Never call an output verified if a mandatory gate failed or was not tested. Do not promise universal fidelity, legal clearance, safety or physical performance.

## Optional collaboration
Relevant skills: `eac-3d-modeling`, `eac-animation`, `eac-ui-ux`, `eac-cad-manufacturing`. Invoke only installed skills needed for the job. Share the artifact contract, source, units, and acceptance checks; don't independently regenerate authoritative assets.
