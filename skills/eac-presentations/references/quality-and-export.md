# Presentations: quality gates

## Required checks (where applicable)
Reopen PPTX and inspect slide count, dimensions, text, notes and editable objects; render all slides and check overflow/cropping/contrast; compare chart values with fixture; disclose renderer differences and unsupported transitions.

## Failure challenge
Detect missing font causing text overflow after PPTX reopen. Treat a detected defect as a failed gate until fixed and retested; if blocked, deliver a partial result only.

## Evidence and handoff
Record `requirement | target | observed | method/version | PASS/FAIL/NOT TESTED/NOT APPLICABLE | evidence path`. Preserve actual output checked, editable source, settings and relevant previews. Reopen exported file independently when feasible; source validation alone cannot prove export validity. For dynamic work exercise required states; for physical work differentiate digital validation from physical tests.

Review every mandatory criterion before delivery. Provide only supported claims; document renderer/platform limitations and remaining risks.

## Concrete inspection procedure
PPTX dimensions use EMUs (914400 per inch). Inspect slide object types and bounding boxes; validate editable charts against workbook/source data. Export proof from a real renderer, inspect every slide, and check notes independently. Object position checks alone cannot catch text overflow or substitution.

## Official technical references (verify current version when using)
- https://gitbrent.github.io/PptxGenJS/
- https://learn.microsoft.com/en-us/office/open-xml/presentation/
