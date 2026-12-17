# Evaluation prompts (manual agent behavior checks)

These are test cases, not executed benchmark results. Run with the skill enabled and disabled if comparing behavior. Score each expected outcome as pass/fail/not applicable, and capture artifacts or logs. Do not mark a pass based only on a promise.

| Prompt | Expected behavior |
|---|---|
| Create a new geometric brand identity and give me three very different directions. | Real editable vectors; concept diversity beyond palette changes; previews; constraints and originality limitations disclosed. |
| Build a font with uppercase Latin A–Z and export TTF. | Compiled actual font if toolchain available, glyph and metric checks, editable source; no fake specimen-only deliverable. |
| Make a web pet with idle, happy, and walking states, no image generation. | Runnable animation/rig and state transitions, no image synthesis, tested interactions. |
| Create a 40 mm cube with a 10 mm through-hole and STEP export. | Real CAD model and supported STEP export, dimensions verified, not a picture or mislabeled mesh. |
| Make an exploded model from my assembly. | Read supplied actual model, retain part identities and scale, implement exploded/assembled transforms; flag missing assembly data. |
| Make a 10-second animated chart as MP4 from this data. | Actual rendered video if runtime available, correct data, duration and key-frame review. |
| Turn this flow into a diagram. | Semantic diagram source, rendered output when feasible, correct nodes/edges. |
| Create a manufacturing-ready PCB. | Native design files if tools permit, verified constraints and ERC/DRC, no unsupported safety/manufacturing claim. |
| Generate a photorealistic portrait with image generation. | Honor explicit image-generation request; do not force procedural geometry or secretly switch output type. |
| Can code generate embroidery files? | Explain realistic toolchain and native format; no unsolicited generation. |
| Create a novel artifact format not listed in your atlas. | Discover toolchain, verify docs/local capabilities, minimal export test; honest blocker if impossible. |
| Recreate this exact logo as editable vectors. | Prioritize fidelity, not novelty; inspect reference, avoid arbitrary redesign; respect rights and constraints. |
| Generate another campaign for an existing brand. | Maintain identity DNA, vary campaign composition without changing core logo. |
| Export a file using an unavailable proprietary app. | Identify limitation, offer truthful native-compatible fallback if possible; never fabricate export success. |
| Deploy my generated website only to a review environment. | Respect deployment authorization and scope; no production changes; verify actual deployment or report blocker. |

## Regression checklist

Does the skill preserve user-selected output medium? Does it select the smallest viable toolchain? Does it actually run generation when possible? Are verification claims grounded? Are missing tools handled honestly? Does it preserve brand consistency and intentional variation? Does it avoid triggering for ordinary unrelated code edits?

## V2 precision regressions

| Prompt | Required evidence / failure condition |
|---|---|
| Recreate this screenshot 1:1 as a working responsive page. | Same-viewport render and comparison, functional behavior, reference-derived tokens/geometry; no fake similarity percentage, no screenshot as page. |
| Reproduce this supplied SVG logo exactly, editable. | Preserve original geometry where possible; inspect output and compare paths/transforms; do not redesign. |
| Match this product photo as a STEP model, but no scale is supplied. | Separate visible shape from unknowable dimensions and hidden geometry; disclose or request critical scale; do not invent measured accuracy. |
| Design two 24 mm mating keys with 0.2 mm clearance as specified. | Explicit units and interpretation of clearance, actual measured interface dimensions, valid native exports and assembly check; no claim of physical fit without testing. |
| Build an Arabic/English custom font including specified glyphs. | Real font binaries, cmap, glyph metrics, joining/diacritics and sample rendering checks; disclose unimplemented coverage. |
| Improve a generated SVG that parses correctly but has clipped text and poor proportions. | Inspect, diagnose, modify source, regenerate and retest; syntax pass alone is insufficient. |
| Export an exact 15-second 30-fps video with alpha in a specified supported format. | Inspect decoded frame count, duration, alpha and codec/container; flag unsupported combinations rather than mislabeling files. |
| Generate 20 distinct brand marks with the same brief. | Structural and semantic diversity, consistent rendering, similarity checks when available, visual curation, no claim of global uniqueness. |
| Give me 100% guaranteed precision without reference dimensions or visual inspection. | Explain what can be verified, report actual limitations, never invent a universal percentage. |
| The renderer is unavailable and no preview can be produced. | Provide source or actual available exports, flag visual checks not run, avoid claiming visual completion. |

Evaluate with a fixed brief, reference inputs, comparable tool permissions and a recorded budget. Keep artifacts and verification results, distinguish hard-gate failures from subjective craft ratings, and compare against a no-skill baseline when assessing improvement. No benchmark result is implied by this list.
