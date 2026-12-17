---
name: eac-animation
description: Create, recreate, refine and verify motion graphics, mascots, rigs, SVG animation, Lottie, timeline through code and native authoring tools. Use when the requested artifact involves animation or needs editable rig/timeline, runnable animation, Lottie JSON when supported. Skip tasks whose primary deliverable is unrelated; coordinate with relevant specialists for multi-domain work.
metadata:
  version: 3.0.0
  suite: everything-as-code
---

# EAC Animation

Produce actual editable rig/timeline, runnable animation, Lottie JSON when supported. Use independently or alongside `eac-core`; no custom runtime is required.

## Contract and mode
Identify the native deliverable, source/reference, target platform, dimensions/units, fidelity criteria, constraints and permitted tools. Use Creation for original work, Recreation for matching a reference, Refinement for repairing existing work, and Generative for meaningful variation. Combine modes when useful. Never invent missing measurements or treat aesthetic scores as accuracy. Use code-first, code-only when requested; do not replace the requested artifact with an image or send assets externally without permission. Preserve exact supplied assets, licenses and project constraints. Do not install tools or publish/deploy without authorization.

## Production
Define states, durations, transition graph, pivot points, constraints and motion curves; separate character anatomy from state logic; implement meaningful poses, anticipation, follow-through and stable anchoring; use deterministic timeline and frame sampling; honor reduced motion.

SVG/CSS/WAAPI for simple web motion; GSAP for timelines; Blender rig for 3D; Lottie only if target player supports used features; Manim for mathematical motion.

Read [tools and methods](references/tools-and-methods.md) for the domain route and proof plan. Select the highest-fidelity feasible route, check current docs and version where relevant, run a minimal export/reopen if support is uncertain.

## Precision and craft
Measure time in frames or seconds at explicit fps; compare key poses and silhouettes to reference, align start/end transforms and velocity for loop seams; ensure easing and rhythm are intentional; do not substitute a warped still for a requested rig.

Read [craft and fidelity](references/craft-and-fidelity.md) for mode-specific checks and comparison limits.

## Verification and delivery
Exercise every state and transition including interrupt/reset; sample frames at boundaries; inspect clipping, pivots, jitter and seam; test actual target player and reduced-motion behavior; export native timeline and playable proof.

Read [quality and export](references/quality-and-export.md). Render or run actual output; inspect, measure, fix and regenerate until mandatory checks pass or a documented blocker prevents progress. Reopen the final export; regression-test changes. Report requirement, target, observed value, method/version, status (PASS / FAIL / NOT TESTED / NOT APPLICABLE), and evidence path. Deliver source, native files and relevant proof; disclose assumptions and blockers. Never call an output verified if a mandatory gate failed or was not tested. Do not promise universal fidelity, legal clearance, safety or physical performance.

## Optional collaboration
Relevant skills: `eac-graphic-design`, `eac-video-production`, `eac-3d-modeling`, `eac-games-interactive`, `eac-ui-ux`. Invoke only installed skills needed for the job. Share the artifact contract, source, units, and acceptance checks; don't independently regenerate authoritative assets.
