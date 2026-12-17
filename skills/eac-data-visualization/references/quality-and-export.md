# Data Visualization: quality gates

## Required checks (where applicable)
Recompute aggregates independently; inspect exported graphic and interactive tooltips/filter state; check axis labels, units, legends, overflow and keyboard alternatives where applicable; verify accessibility of non-color distinctions.

## Failure challenge
Catch percent versus fraction conversion and misleading bar baseline. Treat a detected defect as a failed gate until fixed and retested; if blocked, deliver a partial result only.

## Evidence and handoff
Record `requirement | target | observed | method/version | PASS/FAIL/NOT TESTED/NOT APPLICABLE | evidence path`. Preserve actual output checked, editable source, settings and relevant previews. Reopen exported file independently when feasible; source validation alone cannot prove export validity. For dynamic work exercise required states; for physical work differentiate digital validation from physical tests.

Review every mandatory criterion before delivery. Provide only supported claims; document renderer/platform limitations and remaining risks.

## Concrete inspection procedure
Use a data dictionary and explicit aggregation formula; recompute sum/count/percent from fixture independently. Verify missing values remain missing, sort order and axis units; use zero baseline for length-encoded bars unless justified otherwise. Check chart data in tooltip and export against source, not the screenshot alone.

## Official technical references (verify current version when using)
- https://vega.github.io/vega-lite/docs/
- https://d3js.org/
