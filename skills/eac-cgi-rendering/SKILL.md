---
name: eac-cgi-rendering
description: Create, recreate, refine and verify lighting, cameras, photorealistic render, product mockups, cinematic scenes through code and native authoring tools. Use when the requested artifact involves cgi and rendering or needs editable scene, render image sequence, optional passes. Skip tasks whose primary deliverable is unrelated; coordinate with relevant specialists for multi-domain work.
metadata:
  version: 3.0.0
  suite: everything-as-code
---

# EAC CGI and Rendering

Produce actual editable scene, render image sequence, optional passes. Use independently or alongside `eac-core`; no custom runtime is required.

## Contract and mode
Identify the native deliverable, source/reference, target platform, dimensions/units, fidelity criteria, constraints and permitted tools. Use Creation for original work, Recreation for matching a reference, Refinement for repairing existing work, and Generative for meaningful variation. Combine modes when useful. Never invent missing measurements or treat aesthetic scores as accuracy. Use code-first, code-only when requested; do not replace the requested artifact with an image or send assets externally without permission. Preserve exact supplied assets, licenses and project constraints. Do not install tools or publish/deploy without authorization.

## Production
Define shot intent, camera focal length/sensor, framing, lighting ratios, material roughness/metalness and scene scale; construct real scene and test lighting with previews; tune contact shadows, reflections, texture scale and depth of field; preserve scene and asset provenance.

Blender Cycles for physical light transport; Eevee for realtime preview; procedural materials and geometry nodes; use color-managed output pipeline and render passes where justified.

Read [tools and methods](references/tools-and-methods.md) for the domain route and proof plan. Select the highest-fidelity feasible route, check current docs and version where relevant, run a minimal export/reopen if support is uncertain.

## Precision and craft
Match reference with camera calibration and lighting cues before changing geometry; compare exposure and color with consistent transform; inspect surface plausibility, composition and shadow grounding; do not label image-generated mockup as 3D scene.

Read [craft and fidelity](references/craft-and-fidelity.md) for mode-specific checks and comparison limits.

## Verification and delivery
Reopen scene, check asset paths and camera; inspect actual rendered frame(s) for noise, clipping, fireflies, intersections, broken textures; verify resolution, alpha/color and expected passes; render reproducibility settings.

Read [quality and export](references/quality-and-export.md). Render or run actual output; inspect, measure, fix and regenerate until mandatory checks pass or a documented blocker prevents progress. Reopen the final export; regression-test changes. Report requirement, target, observed value, method/version, status (PASS / FAIL / NOT TESTED / NOT APPLICABLE), and evidence path. Deliver source, native files and relevant proof; disclose assumptions and blockers. Never call an output verified if a mandatory gate failed or was not tested. Do not promise universal fidelity, legal clearance, safety or physical performance.

## Optional collaboration
Relevant skills: `eac-3d-modeling`, `eac-graphic-design`, `eac-animation`, `eac-video-production`. Invoke only installed skills needed for the job. Share the artifact contract, source, units, and acceptance checks; don't independently regenerate authoritative assets.
