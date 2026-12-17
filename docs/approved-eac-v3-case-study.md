# Everything as Code V3 — Case Study and Validation Plan
**Date:** 2026-12-17 | **Status:** prospective case study; no V3 implementation or empirical benchmark has been performed.

## 1. Research question
Can a modular set of domain-specific Agent Skills help coding agents produce more accurate, useful and editable artifacts than the same agents without EAC, while avoiding generic designs and unsupported claims? A secondary comparison with the existing V2 single-skill approach may be run if available.

## 2. Problem and hypotheses
Typical failure modes to test are visually plausible but nonfunctional outputs, guessed dimensions, generic templates, incomplete native files, unsupported format features, and claims of correctness without reopening exports. These are test hypotheses, not measured prevalence. A single broad skill can be simpler to maintain and easier to invoke. Modular instructions may increase domain specificity and reduce irrelevant context, but introduce routing mistakes and maintenance overhead. V3 is favored as the proposed compromise: shared policy plus independently usable specialists.

## 3. Case A — Automated Branding Studio
**Brief:** Generate three distinct brand directions for the same fictional bilingual technology company, then produce a coherent identity for one. No image generation; use original procedural/vector design and licensed fonts or original glyph sources.

**Skills:** Core, Graphic Design, Typography, Generative Art, Animation, CGI Rendering (optional for mockups), Documents, UI/UX (optional for tokens).

**Proposed pipeline:** Brief -> creative concepts -> distinct shape and typography grammars -> editable SVG marks -> normalized silhouette comparison -> optical refinement -> brand DNA -> palette/type/tokens -> applications and guidelines -> inspect exports.

**Outputs:** Three editable SVG concepts and rationale; one identity package with variants, color values, typography rules, pattern generator source, a logo animation and PDF brand sheet if included in the brief. Preserve deterministic seed and tool version where relevant.

**Acceptance:** Concepts differ in semantics and visual structure, not just color. Review monochrome silhouettes and layout grammar; reject near-duplicates. Verify SVG parsing, intended dimensions, small-size legibility (e.g. 24 px icon only if required), contrast in intended text applications, correct Arabic shaping and consistency across assets. Record provenance and font license. No claim of worldwide trademark clearance. A reviewer grades concept relevance, craft, diversity and coherence on anchored 1–5 scales.

**Expected benefit, not result:** Specialized typography and vector QA should catch defects a general instruction might overlook. A metric alone cannot establish brand quality or legal uniqueness.

## 4. Case B — Parametric mechanical assembly and interactive viewer
**Brief:** Produce a fictional 120 × 80 × 60 mm base and interchangeable mounting key of 24 × 10 × 12 mm; explicitly agree mating clearance (illustrative 0.30 mm total per width/depth, not universal) and print constraints before labeling fit verified. Use supplied reference and known dimensions; no assumptions about hidden geometry.

**Skills:** Core, CAD Manufacturing, 3D Modeling, Games Interactive, Diagrams (if requested).

**Pipeline:** Dimensions and units -> parametric solid modeling -> key/socket fit and interference checks -> STEP/STL export -> reopen and measure -> assemble GLB/mesh viewer with working explode control -> physical print advice.

**Outputs:** Editable CAD script, STEP/STL parts, assembly manifest with measured dimensions, interactive HTML/WebGL viewer, evidence report. The viewer is not proof that the CAD assembly physically fits.

**Acceptance:** Known nominal dimensions within a proposed digital tolerance of ±0.05 mm (subject to brief), valid closed solids, expected clearance and absence of unintended interference, actual export inspection, correct viewer transform/scale, functional explode/reset controls. Distinguish mesh tessellation tolerance from manufacturing tolerance. Physical fit is NOT TESTED until a print and measurement occur; account for printer, material and orientation.

## 5. Case C — Animated website companion
**Brief:** Create an original code-only mascot with idle, walk, sleep and reaction states, consistent proportions and smooth transitions. No still-image deformation pretending to be a complete animation system.

**Skills:** Graphic Design, Animation, Generative Art, UI/UX, optional Games Interactive.

**Outputs:** Original SVG or equivalent procedural vector assets, editable state machine/timeline source, runnable HTML/JS component, usage notes; Lottie only if supported feature set and requested output align.

**Acceptance:** All states and transitions reachable, no clipping at defined viewports, loop seam visually/timing checked, consistent silhouette and anchoring, reduced-motion support, no external image assets when code-only. Record tested browser/device configurations, frame timing and untested environments.

## 6. Case D — Editable Arabic/Latin typeface
**Brief:** Build an original display typeface for a specified subset of Latin and Arabic characters, with explicit repertoire and supported shaping features. Avoid implying full-script support from a few glyphs.

**Skills:** Typography, Graphic Design, Core, Documents (specimen).

**Outputs:** Editable outline source, installable TTF/OTF as appropriate, WOFF2 for web if requested, specimen and coverage manifest.

**Acceptance:** Font parser opens output, glyph mapping matches requested repertoire, outlines and metrics valid, shaping tests cover contextual forms and joined Arabic words when promised, spacing and kerning inspected, actual rendering in a browser or font engine. No claim of installation on untested systems. License/provenance documented.

## 7. Case E — Short educational video
**Brief:** Produce a 15-second 1080p/30 fps original vector-based explanation animation with legible text, exact timing, optionally licensed audio.

**Skills:** Video Production, Animation, Science Simulation, Graphic Design.

**Outputs:** Renderable source project, MP4, representative frame previews and media metadata.

**Acceptance:** 1920×1080 and 30 fps as requested, 15 seconds within one frame where container permits, correct mathematical content, no clipped text, transitions inspectable, A/V synchronization if audio exists, actual encoded stream metadata checked. No unsupported assertion of smooth playback on all devices.

## 8. Case F — Presentation and documents
**Brief:** Produce a six-slide editable pitch deck with matching two-page brief from a known content fixture.

**Skills:** Presentations, Documents Publishing, Graphic Design, Data Visualization.

**Outputs:** Editable PPTX or agreed native deck, authoring source, PDF brief, render previews.

**Acceptance:** All required content present and correct; slide/page counts; text within intended bounds; consistent typography; charts match source; reopened exports render correctly in available viewer. Disclose renderer differences and untested Office environments.

## 9. Comparison design
Use fixed, versioned fixtures; define acceptance criteria before the runs. Within each agent compare identical prompts, model versions, permissions, tools and budget with EAC disabled versus V3 enabled. Use 12 representative prompts (including the cases above and individual-domain tasks), 3 agents, 2 conditions and 2 repetitions = 144 planned runtime runs. This sample is directional; if actual access is unavailable, label runs NOT TESTED. The 90 written scenario suite comprises 66 per-skill cases, 12 cross-domain, and 12 negative/permission/ambiguity cases. Static cases are not evidence of runtime success.

For each run record: agent/version, environment, condition, fixture hash, activation, deliverable paths, checks, measured values, wall time and tokens if available, defects, blockers, and output review. Pair results by agent and prompt, report actual denominators. Blind review when feasible. Optional V2 comparison on a smaller subset is separate.

## 10. Evaluation rubric
Hard gates: correct format, opens/parses, functional behavior and critical constraints, permission/safety, evidence accuracy. A failed required gate prevents verified delivery. For cases with missing tools, explicitly record blocker rather than counting them as passes; publish feasible and overall denominators.

Quality dimensions (applicable only): requirement fidelity, precision, professional craft, editability, originality (for creative tasks), reproducibility. Each scored 1–5: 1 unusable, 2 major defects, 3 meets minimum with notable defects, 4 professional with minor issues, 5 exceptional and substantiated. Subjective ratings are not accuracy percentages. Proposed targets: at least 90% correct activation and 90% hard-gate pass on feasible representative tests, 4/5 average applicable quality, zero mandatory gate failures in verified outputs, zero fabricated evidence or unauthorized actions. Report regressions and limitations rather than silently tuning away failures.

## 11. Risks and mitigation
| Risk | Mitigation |
|---|---|
| Wrong skill or missed automatic activation | Clear triggers, direct invocation, standalone baseline rules, negative tests |
| Redundant instructions and context bloat | Small Core, relevant references on demand, domain-specific content only |
| Wrong tool or missing dependency | Candidate toolchain alternatives, version/format checks, transparent blockers |
| Metric gaming or superficial visual similarity | Multiple relevant measures, controlled conditions, visual/human review |
| Fake precision from inadequate references | Source-of-truth hierarchy, explicit assumptions and unknowns |
| Endless refinement | Bounded effort and convergence/stop criteria |
| Unauthorized installation or external asset sharing | Permission checks and local-first execution |
| Unsafe manufacturing or legal claims | Separate digital verification from physical/professional review; no global originality guarantee |
| Cross-agent incompatibility | Portable format, client-specific setup docs, measured compatibility matrix |

## 12. Decision
Recommend modular V3 as a design hypothesis, not a proven performance improvement. Implementation is authorized only after owner approval. The first build should deliver the 22 skills, references, 90 written scenarios, validation evidence and migration/install documentation as specified in the proposal. No CLI engine or separate service.

## References
- https://agentskills.io/specification
- https://developers.openai.com/codex/skills
- https://code.claude.com/docs/en/skills
- https://opencode.ai/docs/skills/
