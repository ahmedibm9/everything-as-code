# Everything as Code V3 — Modular Precision Edition
## Final engineering and creative proposal
**Date:** 2026-12-17 | **Status:** Proposed; awaiting approval | **Scope:** Agent Skills only

## 1. Product intent
Everything as Code (EAC) is a portable library of reusable Agent Skills that teaches coding agents to create actual artifacts through code with the highest achievable, demonstrable precision. It must prefer a suitable native authoring pipeline over a superficial visual approximation. It must not promise universal feasibility or perfect fidelity. No application, custom runtime, CLI system, MCP server, hosted service, automatic package installer, or autonomous capability engine is in scope. Existing tools and CLIs may be used for individual tasks with applicable permission.

## 2. Approval register
| ID | Proposed commitment |
|---|---|
| P01 | Preserve the skills-only architecture: one core and 21 domain skills, independently installable. |
| P02 | Adopt portable Agent Skills metadata, descriptive triggers and concise on-demand references. |
| P03 | Implement four modes: Creation, Recreation, Refinement, Generative; permit combinations. |
| P04 | Specify precision contracts, measurable acceptance criteria, units, tolerances, reference provenance and limitations. |
| P05 | Provide domain-specific production methods, tool selection, professional craft standards and native export rules. |
| P06 | Require render/inspect/measure/refine/reopen cycles with evidence and honest verification statuses. |
| P07 | Require meaningful creative diversity when requested; preserve identity coherence within a concept. |
| P08 | Support cross-domain workflows via a static routing matrix and explicit skill invocation fallback, not a runtime. |
| P09 | Maintain code-first by default, strict code-only on request; ask before materially changing requested output or introducing external generation. |
| P10 | Include 90 written evaluation scenarios and a controlled benchmark protocol; report executed and unexecuted tests separately. |
| P11 | Package portable English technical instructions with an Arabic/English usage guide, migration notes and versioned ZIP. |
| P12 | Keep V2 unchanged, no GitHub publication, external deployment or installation without separate authorization; use original content and document tool/license constraints. |

## 3. Architecture and scope
Each entry is an independent skill directory, not a sub-skill inside the Core directory. All use standard `SKILL.md` metadata. The Core routes tasks using instructions, not code; each domain includes a small self-contained baseline quality policy so it can be invoked directly without Core. Domain skills refer to optional adjacent resources only when available. User instructions and project constraints take precedence; conflicts are surfaced, not silently resolved.

| ID / Skill folder | Scope / illustrative tools | Native deliverables | Domain verification examples |
|---|---|---|---|
| 00 eac-core | Task classification, precision, cross-domain routing | Production plan, evidence manifest | Requirements traceability, honest status |
| 01 eac-graphic-design | SVG, Paper.js, Inkscape; logos, branding, posters, icon systems | SVG, source, PNG/PDF proofs | Paths, optical alignment, small-size legibility, palette fidelity |
| 02 eac-typography | FontTools, FontForge, HarfBuzz; Latin and Arabic shaping | UFO/FontForge source, TTF/OTF/WOFF2 as needed | cmap, metrics, kerning, GSUB/GPOS, shaping and install/load tests |
| 03 eac-animation | SVG/CSS, GSAP, Lottie; rigging, motion and mascots | Editable timelines, SVG/JSON/source | States, timing, loop seam, reduced motion |
| 04 eac-video-production | Remotion, FFmpeg; editing, motion video, captions | Source timeline, MP4/WebM | ffprobe metadata, frames, audio sync, clipping |
| 05 eac-3d-modeling | Blender Python, geometry libraries; meshes, sculpting | BLEND, GLB, OBJ, source | Topology, normals, scale, UV, multi-view geometry |
| 06 eac-cgi-rendering | Blender, Cycles, Eevee; lighting, materials and scenes | Editable scene, renders, passes | Camera, material/light intent, artifacts, render inspection |
| 07 eac-cad-manufacturing | CadQuery, OpenSCAD, FreeCAD; parametric parts, assemblies | STEP/STL, drawings, parametric source | Units, dimensions, tolerance stack, solids, clearances, printability |
| 08 eac-ui-ux | HTML/CSS/JS, design tokens, Playwright; interfaces and design systems | Working frontend, token source | Responsive layouts, interaction, keyboard, accessibility, reference screenshots |
| 09 eac-presentations | PptxGenJS, Slidev, Marp | PPTX or editable deck source, previews | Overflow, slide dimensions, readable hierarchy, reopen/export |
| 10 eac-documents-publishing | Typst, LaTeX, Pandoc, DOCX libraries | PDF/DOCX and authoring source | Pagination, text extraction, fonts, content, print proof |
| 11 eac-diagrams-architecture | Mermaid, D2, Graphviz, PlantUML | Diagram source, SVG/PDF | Graph semantics, labels, edges, legibility |
| 12 eac-audio-music | MIDI, DSP, Sonic Pi, SuperCollider; original audio | WAV/MIDI, score or synthesis source | Sample rate, duration, clipping, timing, listening review |
| 13 eac-electronics-robotics | KiCad, SKiDL, URDF, ROS; schematics, boards, robot models | Native schematic/PCB, netlist, BOM, URDF | ERC/DRC, pin mapping, component specs, physical limits |
| 14 eac-science-simulation | NumPy, SciPy, SymPy, domain solvers | Models, scripts/notebooks, numerical results | Units, convergence, analytical baselines, uncertainty |
| 15 eac-data-visualization | D3, Vega-Lite, Plotly; charts, infographics | SVG/HTML, data and chart spec | Data integrity, axes, scales, readability, accessibility |
| 16 eac-maps-gis | GeoPandas, QGIS, OSMnx, MapLibre | GeoJSON/GeoPackage, map source | CRS, coordinates, geometry, data attribution |
| 17 eac-games-interactive | Godot, Phaser, Three.js; games and interactive scenes | Runnable project and assets | Input, state transitions, collisions, performance |
| 18 eac-generative-art | p5.js, SVG, shaders, procedural algorithms | Generator source, seeds, vector/raster outputs | Distinctness, composition, reproducibility, seed tests |
| 19 eac-packaging-physical | SVG/DXF/CAD; dielines, packaging, product concepts | Dieline, print proof, model/source | Scale, fold/cut lines, bleed, dimensions, vendor specs |
| 20 eac-architecture-interiors | IFC/BIM tools, Blender, CAD; layouts and architectural concepts | IFC/DXF/model, floor plans | Scale, dimensions, spatial consistency; professional review for construction |
| 21 eac-textile-fabrication | PyEmbroidery, SVG/DXF, CAD/CAM; embroidery, laser/CNC | DST/PES, DXF, fabrication source | Stitch/path order, limits, scale, machine-specific verification |

Tool names are candidates, not required dependencies or claims of availability. For domains not listed (e.g., spreadsheets or infrastructure), Core identifies the appropriate format, verified toolchain and task-specific checks without claiming a dedicated skill. New domains may be approved later.

## 4. Repository structure (proposed only)
```text
everything-as-code/
  README.md
  README.ar.md
  CHANGELOG.md
  skills/
    eac-core/
      SKILL.md
      references/
        routing.md
        precision-contract.md
        evidence-and-qa.md
        creative-diversity.md
    eac-graphic-design/
      SKILL.md
      references/
        tools-and-methods.md
        craft-and-fidelity.md
        quality-and-export.md
    eac-typography/
      SKILL.md
      references/...
    ... (remaining 19 domain directories)
  docs/
    installation.md
    migration-v2.md
    compatibility.md
    scope-and-limitations.md
  evals/
    cases.md
    rubric.md
    benchmark-protocol.md
    results-template.md
```
Domain references split further only when they add useful specialized content. No scripts shipped as runtime dependencies. Target main SKILL.md under 500 lines, preferably substantially shorter; load reference files only for relevant workflows. Frontmatter name must match directory; use lowercase hyphenated names and description with positive and negative triggers. Keep resource links relative and shallow. Optional vendor-specific metadata is not required for the portable package.

## 5. Execution protocol
1. Identify deliverable, purpose, constraints, references and mode; preserve user assets. Determine source-of-truth (dimensions vs perspective image, text vs mockup, etc.).
2. Define precision contract: units, dimensions, test environment, tolerances, quality gates, allowed assumptions and required native format. Distinguish hard requirements from preferences. Never invent missing measurements.
3. Select relevant domain skills and suitable tools based on artifact fidelity, features, environment, licenses and cost. Verify versions/dependencies when material. Prefer local/available tooling; do not install packages or send assets externally without applicable authorization.
4. Build the actual deliverable using code. Preserve editable source, dependency/seed/version metadata, and provenance where useful. Avoid placeholders and hardcoded fake outputs.
5. Render or open using an appropriate viewer/parser/runtime; inspect actual output. Measure matched references in controlled conditions. Use domain-specific metrics only where meaningful.
6. Identify defects, fix by impact, retest. Repeat within task budget; stop when gates pass, further improvement cannot be demonstrated, or constraints prevent progress. No infinite loops.
7. Reopen final exported files; distinguish source checks from artifact checks. Deliver source and native outputs plus concise evidence, assumptions and remaining blockers.

Modes: Creation = new artifact from requirements; Recreation = match a reference without inventing unseen detail; Refinement = preserve intended behavior while improving defects; Generative = vary semantic concept/structure rather than superficial parameters. Combine as needed. Code-only forbids generated imagery where requested, but code-based rendering remains valid. For code-first tasks, a hybrid method may be proposed when it materially improves quality; do not substitute for requested native output.

## 6. Precision and professional craft
Hard gates (as applicable): file parses/opens, expected functionality, required content, units and tolerances, safety, asset licensing and requested file type. Never average away a failed gate. For references, normalize resolution, camera, scale, color management, and renderer before comparison. Use vector contours, geometric distances, Delta E, SSIM or screenshot diffs only when appropriate; no universal similarity percentage or subjective score presented as objective accuracy. For fonts, test representative scripts; for animation, test timing and states; for CAD, measure exported solids, not just nominal source values. Physical, medical, structural and electrical safety may require professional validation beyond software checks.

Creative quality gates: visual hierarchy, composition, typography, optical adjustments, coherence, accessibility where relevant. Generative tasks require meaningful changes to concept, silhouette, geometry, layout or motion grammar; compare normalized silhouettes and visual descriptors if available, use human review for subjective quality, preserve a consistent brand DNA within a selected concept. No guarantee of global trademark uniqueness.

Evidence format: requirement | target | observed | method/tool | status | evidence path/notes. Statuses: PASS, FAIL, NOT TESTED, NOT APPLICABLE. Report partial results as such. No invented benchmark results, fabricated screenshots or quality percentages.

## 7. Evaluations and proposed acceptance targets
90 written cases: 66 (3 for each of 22 skills: ordinary activation/production, precision/edge, and validation/failure), 12 cross-domain tasks, 12 negative/permission/ambiguity cases. They are scenarios, not 90 executed tests. Include fixture specifications, acceptance criteria and failure expectations.

Controlled runtime benchmark: 12 representative prompts x 3 target agents x 2 conditions (without EAC, with EAC V3) x 2 repeated runs = 144 planned runs, subject to available agent access and budget. Optional V2 comparison on selected prompts is separate and not assumed. Use identical model versions, tool access, fixtures, time/token budgets and task constraints within each pair; randomize order and evaluate artifacts blind when feasible. Record activation, completion, hard-gate pass, quality rubric, time/tokens, tool failure, and limitations. Small sample is directional, not proof of universal superiority.

Proposed release targets (not measured): 100% valid skill directories and local references; 90 written cases; at least 90% correct activation on tested labeled cases (report denominator); at least 90% artifact hard-gate pass rate on feasible representative runs and zero failed mandatory gates among artifacts labeled verified; no fabricated validation or unauthorized actions. Creative quality: target 4/5 average on relevant blinded rubric, with no verified result below a mandatory craft threshold defined per case. Compare V3 against baseline; report regressions and fix priority failures. If runtime access is unavailable, release as statically validated preview, not cross-agent certified. Targets are provisional and may be recalibrated after evidence and owner approval.

## 8. Work packages and release gates
| Phase | Work | Exit evidence |
|---|---|---|
| A | Core, metadata, routing and precision contract | Valid structure and clear trigger boundaries |
| B | Author all 21 domain skills in batches | Distinct expert methods and QA criteria per domain |
| C | Cross-domain recipes and originality policy | Documented handoffs, standalone fallback |
| D | Write 90 evals, perform static checks and available artifact tests | Case inventory, validation logs, defect list |
| E | Run available agent benchmarks; refine | Measured results, limitations, no false claims |
| F | Package V3 ZIP, README, migration and version notes | Verified archive and complete deliverables |

No calendar estimates or external execution costs are committed in this proposal. Tool/runtime availability may limit benchmark coverage. No public release, GitHub edits, account actions or installations are authorized by approval of this writing alone unless separately requested.

## 9. Installation targets
Copy individual skill folders (each containing SKILL.md), not a parent folder containing a Core SKILL.md and hidden nested skills. Project paths: Codex `.agents/skills/`; Claude Code `.claude/skills/`; OpenCode `.opencode/skills/` (also supports compatible locations). Exact activation depends on client and version. Document explicit invocation fallback if automatic selection fails.

## 10. Approval
Suggested response: “I approve EAC V3 proposal P01–P12 and the case study acceptance criteria. Implement the skills-only Modular Precision Edition. Do not publish or deploy externally.” Approval is for the build phase, not a claim that it is already complete.

## Primary references (reviewed 2026-12-17)
- Agent Skills specification: https://agentskills.io/specification
- Codex skill documentation: https://developers.openai.com/codex/skills
- Claude Code skills: https://code.claude.com/docs/en/skills
- OpenCode skills: https://opencode.ai/docs/skills/
