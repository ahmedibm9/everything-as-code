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
