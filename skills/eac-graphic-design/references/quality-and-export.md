# Graphic Design: quality gates

## Required checks (where applicable)
Parse SVG; reject external dependencies for self-contained output; inspect 24 px mark if requested, large proof, monochrome and light/dark backgrounds; compare glyphs and contrast for text, verify SVG/PDF render parity and asset license. Export outlined type as separate variant only.

## Failure challenge
Reject SVG whose clipping path hides part of requested mark; regenerate and render. Treat a detected defect as a failed gate until fixed and retested; if blocked, deliver a partial result only.

## Evidence and handoff
Record `requirement | target | observed | method/version | PASS/FAIL/NOT TESTED/NOT APPLICABLE | evidence path`. Preserve actual output checked, editable source, settings and relevant previews. Reopen exported file independently when feasible; source validation alone cannot prove export validity. For dynamic work exercise required states; for physical work differentiate digital validation from physical tests.

Review every mandatory criterion before delivery. Provide only supported claims; document renderer/platform limitations and remaining risks.

## Concrete inspection procedure
For SVG use a stable viewBox, explicit fill-rule for counters and path transforms; keep live text plus optional outlined export. Compare binary masks after registration using intersection-over-union and contour distance, not only colored-pixel similarity. Inspect icon at 16/24/48 px when these are actual targets; a good large proof may hide a lost counter at small size.

## Official technical references (verify current version when using)
- SVG W3C: https://www.w3.org/TR/SVG2/
- Inkscape: https://inkscape.org/doc/inkscape-man.html
