# Typography: quality gates

## Required checks (where applicable)
Reopen compiled font with FontTools; check cmap, glyph count, composite references, metrics and outlines; shape representative strings with HarfBuzz and render in intended engine; compare WOFF2 round-trip tables as applicable; do not claim OS installation unless tested.

## Failure challenge
Detect missing cmap entry or broken GPOS in export and refuse verified status until repaired. Treat a detected defect as a failed gate until fixed and retested; if blocked, deliver a partial result only.

## Evidence and handoff
Record `requirement | target | observed | method/version | PASS/FAIL/NOT TESTED/NOT APPLICABLE | evidence path`. Preserve actual output checked, editable source, settings and relevant previews. Reopen exported file independently when feasible; source validation alone cannot prove export validity. For dynamic work exercise required states; for physical work differentiate digital validation from physical tests.

Review every mandatory criterion before delivery. Provide only supported claims; document renderer/platform limitations and remaining risks.

## Concrete inspection procedure
Use TTFont to inspect cmap/hmtx/head/name and GSUB/GPOS; validate every required codepoint and test actual HarfBuzz glyph sequence and advances. For Arabic test initial/medial/final/isolated forms, mark positioning and bidi in a layout engine; HarfBuzz alone does not implement paragraph bidi. Specify units-per-em and check ascent/descent against target platform clipping.

## Official technical references (verify current version when using)
- https://fonttools.readthedocs.io/
- https://harfbuzz.github.io/
