# Packaging and Physical Design: quality gates

## Required checks (where applicable)
Reopen dieline and measure scale; check closed cut contours, distinct line types and no artwork on forbidden areas; inspect print proof, verify barcode only if supported by actual scanner/validator; mark physical fit untested.

## Failure challenge
Reject cut lines mixed with artwork or unsupported vendor bleed claim. Treat a detected defect as a failed gate until fixed and retested; if blocked, deliver a partial result only.

## Evidence and handoff
Record `requirement | target | observed | method/version | PASS/FAIL/NOT TESTED/NOT APPLICABLE | evidence path`. Preserve actual output checked, editable source, settings and relevant previews. Reopen exported file independently when feasible; source validation alone cannot prove export validity. For dynamic work exercise required states; for physical work differentiate digital validation from physical tests.

Review every mandatory criterion before delivery. Provide only supported claims; document renderer/platform limitations and remaining risks.

## Concrete inspection procedure
Use a canonical panel map with cut/fold/perf layer IDs, exact dimensions in mm and vendor bleed/safe-zone values; check flap overlaps and fold orientation with a folded proof. Export at 1:1, verify physical page size, and distinguish spot color/separations from screen approximation. No arbitrary universal bleed.

## Official technical references (verify current version when using)
- https://www.w3.org/TR/SVG2/
- https://cadquery.readthedocs.io/
