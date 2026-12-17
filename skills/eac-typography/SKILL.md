---
name: eac-typography
description: Create, recreate, refine and verify typefaces, glyphs, wordmarks, TTF, OTF, WOFF2, Arabic shaping through code and native authoring tools. Use when the requested artifact involves typography or needs UFO or editable glyph source, TTF/OTF, WOFF2, specimen. Skip tasks whose primary deliverable is unrelated; coordinate with relevant specialists for multi-domain work.
metadata:
  version: 3.0.0
  suite: everything-as-code
---

# EAC Typography

Produce actual UFO or editable glyph source, TTF/OTF, WOFF2, specimen. Use independently or alongside `eac-core`; no custom runtime is required.

## Contract and mode
Identify the native deliverable, source/reference, target platform, dimensions/units, fidelity criteria, constraints and permitted tools. Use Creation for original work, Recreation for matching a reference, Refinement for repairing existing work, and Generative for meaningful variation. Combine modes when useful. Never invent missing measurements or treat aesthetic scores as accuracy. Use code-first, code-only when requested; do not replace the requested artifact with an image or send assets externally without permission. Preserve exact supplied assets, licenses and project constraints. Do not install tools or publish/deploy without authorization.

## Production
Define Unicode repertoire, design axes, units-per-em, baseline, x-height/cap height, ascenders/descenders and overshoots; design related glyph families, sidebearings and kerning; build cmap and appropriate GSUB/GPOS/GDEF, names and licensing; use real contextual Arabic forms and bidi handling where promised.

FontTools/fontmake for compiling and inspecting fonts; FontForge scripting for outline construction; HarfBuzz or hb-shape for complex text; use shaping-capable renderer for proof.

Read [tools and methods](references/tools-and-methods.md) for the domain route and proof plan. Select the highest-fidelity feasible route, check current docs and version where relevant, run a minimal export/reopen if support is uncertain.

## Precision and craft
Inspect curves and counters at text/display sizes, proof rhythm and spacing with words rather than isolated glyphs; measure metrics in font units, test mark attachment, Arabic joining, ligatures and mixed direction; preserve font source/version and explicitly list unsupported characters.

Read [craft and fidelity](references/craft-and-fidelity.md) for mode-specific checks and comparison limits.

## Verification and delivery
Reopen compiled font with FontTools; check cmap, glyph count, composite references, metrics and outlines; shape representative strings with HarfBuzz and render in intended engine; compare WOFF2 round-trip tables as applicable; do not claim OS installation unless tested.

Read [quality and export](references/quality-and-export.md). Render or run actual output; inspect, measure, fix and regenerate until mandatory checks pass or a documented blocker prevents progress. Reopen the final export; regression-test changes. Report requirement, target, observed value, method/version, status (PASS / FAIL / NOT TESTED / NOT APPLICABLE), and evidence path. Deliver source, native files and relevant proof; disclose assumptions and blockers. Never call an output verified if a mandatory gate failed or was not tested. Do not promise universal fidelity, legal clearance, safety or physical performance.

## Optional collaboration
Relevant skills: `eac-graphic-design`, `eac-documents-publishing`, `eac-ui-ux`. Invoke only installed skills needed for the job. Share the artifact contract, source, units, and acceptance checks; don't independently regenerate authoritative assets.
