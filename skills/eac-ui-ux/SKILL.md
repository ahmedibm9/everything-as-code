---
name: eac-ui-ux
description: Create, recreate, refine and verify responsive websites, design systems, components, interactive interfaces through code and native authoring tools. Use when the requested artifact involves ui and ux or needs working HTML/CSS/JS or app source, tokens, screenshots. Skip tasks whose primary deliverable is unrelated; coordinate with relevant specialists for multi-domain work.
metadata:
  version: 3.0.0
  suite: everything-as-code
---

# EAC UI and UX

Produce actual working HTML/CSS/JS or app source, tokens, screenshots. Use independently or alongside `eac-core`; no custom runtime is required.

## Contract and mode
Identify the native deliverable, source/reference, target platform, dimensions/units, fidelity criteria, constraints and permitted tools. Use Creation for original work, Recreation for matching a reference, Refinement for repairing existing work, and Generative for meaningful variation. Combine modes when useful. Never invent missing measurements or treat aesthetic scores as accuracy. Use code-first, code-only when requested; do not replace the requested artifact with an image or send assets externally without permission. Preserve exact supplied assets, licenses and project constraints. Do not install tools or publish/deploy without authorization.

## Production
Inventory user tasks, screens, states and breakpoints; implement semantic structure and reusable components; preserve existing tokens; build real interactions including errors/loading/empty states; adapt layout to actual content and keyboard navigation.

React or vanilla HTML/CSS/JS according to project; Playwright for real browser tests; CSS custom properties/design tokens; native design editor only if explicitly requested.

Read [tools and methods](references/tools-and-methods.md) for the domain route and proof plan. Select the highest-fidelity feasible route, check current docs and version where relevant, run a minimal export/reopen if support is uncertain.

## Precision and craft
For screenshot recreation align viewport, device scale, fonts, assets and browser; compare layout bounds, spacing, typography and colors, not just global SSIM; assess hierarchy, responsive behavior and accessibility; keep functional semantics over pixel tricks.

Read [craft and fidelity](references/craft-and-fidelity.md) for mode-specific checks and comparison limits.

## Verification and delivery
Run build and browser smoke tests; test required flows, keyboard/focus, reduced motion, responsive overflow and contrast; inspect actual screenshots at defined viewport sizes; verify no console errors or fake buttons; note untested browsers.

Read [quality and export](references/quality-and-export.md). Render or run actual output; inspect, measure, fix and regenerate until mandatory checks pass or a documented blocker prevents progress. Reopen the final export; regression-test changes. Report requirement, target, observed value, method/version, status (PASS / FAIL / NOT TESTED / NOT APPLICABLE), and evidence path. Deliver source, native files and relevant proof; disclose assumptions and blockers. Never call an output verified if a mandatory gate failed or was not tested. Do not promise universal fidelity, legal clearance, safety or physical performance.

## Optional collaboration
Relevant skills: `eac-graphic-design`, `eac-typography`, `eac-animation`, `eac-data-visualization`. Invoke only installed skills needed for the job. Share the artifact contract, source, units, and acceptance checks; don't independently regenerate authoritative assets.
