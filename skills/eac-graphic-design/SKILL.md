---
name: eac-graphic-design
description: Create, recreate, refine and verify logos, visual identities, icons, posters, vector artwork through code and native authoring tools. Use when the requested artifact involves graphic design or needs SVG, editable design source, PNG/PDF proofs. Skip tasks whose primary deliverable is unrelated; coordinate with relevant specialists for multi-domain work.
metadata:
  version: 3.0.0
  suite: everything-as-code
---

# EAC Graphic Design

Produce actual SVG, editable design source, PNG/PDF proofs. Use independently or alongside `eac-core`; no custom runtime is required.

## Contract and mode
Identify the native deliverable, source/reference, target platform, dimensions/units, fidelity criteria, constraints and permitted tools. Use Creation for original work, Recreation for matching a reference, Refinement for repairing existing work, and Generative for meaningful variation. Combine modes when useful. Never invent missing measurements or treat aesthetic scores as accuracy. Use code-first, code-only when requested; do not replace the requested artifact with an image or send assets externally without permission. Preserve exact supplied assets, licenses and project constraints. Do not install tools or publish/deploy without authorization.

## Production
Extract brief into concept, composition grid, palette, typography and optical balance; construct paths with explicit viewBox, winding and transforms; produce mark variants and clear-space rules; test monochrome before color; use actual supplied logos rather than tracing unnecessarily.

Paper.js or SVG paths for controlled geometry; Inkscape CLI for vector conversion; CairoSVG for basic SVG proof; use native editor automation for editable layers when required.

Read [tools and methods](references/tools-and-methods.md) for the domain route and proof plan. Select the highest-fidelity feasible route, check current docs and version where relevant, run a minimal export/reopen if support is uncertain.

## Precision and craft
For replicas register reference at original size, inspect contour and anchor points, compare fill colors in common color space and align text baselines; for originals vary concept and silhouette, not just palette. Check optical centering and negative space by eye.

Read [craft and fidelity](references/craft-and-fidelity.md) for mode-specific checks and comparison limits.

## Verification and delivery
Parse SVG; reject external dependencies for self-contained output; inspect 24 px mark if requested, large proof, monochrome and light/dark backgrounds; compare glyphs and contrast for text, verify SVG/PDF render parity and asset license. Export outlined type as separate variant only.

Read [quality and export](references/quality-and-export.md). Render or run actual output; inspect, measure, fix and regenerate until mandatory checks pass or a documented blocker prevents progress. Reopen the final export; regression-test changes. Report requirement, target, observed value, method/version, status (PASS / FAIL / NOT TESTED / NOT APPLICABLE), and evidence path. Deliver source, native files and relevant proof; disclose assumptions and blockers. Never call an output verified if a mandatory gate failed or was not tested. Do not promise universal fidelity, legal clearance, safety or physical performance.

## Optional collaboration
Relevant skills: `eac-typography`, `eac-generative-art`, `eac-packaging-physical`, `eac-ui-ux`. Invoke only installed skills needed for the job. Share the artifact contract, source, units, and acceptance checks; don't independently regenerate authoritative assets.
