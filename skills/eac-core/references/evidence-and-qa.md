# Verification playbook

Use relevant checks only. Actual evidence matters; do not report a check as passed if it was not run. A file's existence is necessary, not sufficient.

## Universal

- Check expected files, nonzero sizes, parseability and target format. Reopen with an independent parser/target viewer when feasible. Match requested content, dimensions, units, naming and scope. Run the actual generator/build and relevant tests. Inspect rendered output rather than inferring quality from code.
- For reusable tools, verify a clean regeneration with documented command and inputs; test a changed parameter, a repeated seed if used, and a boundary or invalid input. Pin dependencies where practical. Do not leak secrets or personal data into exports, logs or metadata.
- Record pass/fail/not run and a reason for each material check. If a preview is unavailable, say visual review was not performed.

## Domain gates

| Artifact | Checks |
|---|---|
| SVG/design | XML parsing, intended viewBox, bounds, stroke behavior, tiny-size legibility, background variants, alignment, visual review, no unwanted external refs/scripts |
| Font | parse with font tools, expected cmap, metrics, glyph contours, specimen, kerning/shaping where relevant, RTL joining and diacritics if requested; verify license |
| Animation/video | actual render, duration/frame rate/frame count, key frames, loop seam where applicable, alpha/codec if requested, audio sync, runtime behavior |
| CAD/mesh | real solids or mesh validity, bounding box in explicit units, dimensions/tolerances, interferences, mating interfaces, orientation, bed dimensions and slicer checks if available; test print required for physical fit claims |
| Electronics | netlist connectivity, ERC/DRC, footprints and pinouts from official datasheets, supply limits, human review before fabrication/power |
| Diagrams | parse/render, graph matches facts, labels fit, direction correct, no unintended overlap |
| Documents/slides | render pages/slides and inspect, content completeness, text overflow, correct order, fonts, RTL, links and requested editability |
| Web app/3D viewer | build and serve, inspect browser console, test requested interactions, multiple viewport sizes, loading, basic accessibility; no fake functionality |
| Data/maps | source and units, totals, missing values, chart scales, projection/attribution, reproducibility |
| Audio | decode, sample rate, duration, channel count, peaks, clipping, timing and rights |
| Automation/infrastructure | dry run, schema validation, tests, scoped credentials, failure handling, idempotency, review before real writes/deploys |

## Evidence levels

- **Verified**: actual requested artifact produced, relevant checks run and passed; specify what was tested.
- **Partially verified**: artifact produced, but specific checks were unavailable or failed; state precisely.
- **Source only / blocked**: generator or design exists, but final target export was not produced. Provide requirements and reproduction steps without misrepresenting completion.

Physical safety, electrical safety, trademark rights, manufacturing and compliance require specialist review as appropriate. Never equate automated checks with certification.

## Precision-specific checks

For exact references, include actual measured or visually reviewed differences and comparison conditions. For native exports, reopen or round-trip the output and verify critical properties rather than testing only the generator's intermediate representation. For precision CAD distinguish design tolerance, tessellation tolerance and fabrication tolerance. For visual designs inspect reference-aligned renders, typography and optical balance. Treat a failed critical check as blocking regardless of aggregate quality. Record actual tool/command or inspection method, observed result and pass/fail/not run. Do not claim a percentage without defining the metric and comparison conditions.

## Shared evidence record

Use `requirement | target | observed | method/tool/version | status | evidence path/notes`. Status is PASS, FAIL, NOT TESTED, or NOT APPLICABLE (with reason). Record actual denominators and mandatory failures separately. A verified delivery has no failed or untested mandatory gate. When tools are missing, deliver only what is actually available and state the blocked export/check.
