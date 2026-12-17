# Maps and GIS: quality gates

## Required checks (where applicable)
Reopen spatial exports and check CRS, bounds, valid geometries, coordinates and feature count; verify known test point; inspect map legend, labels and attribution; do not claim survey-grade accuracy or live routing without evidence.

## Failure challenge
Catch swapped lon/lat or missing CRS before delivering map. Treat a detected defect as a failed gate until fixed and retested; if blocked, deliver a partial result only.

## Evidence and handoff
Record `requirement | target | observed | method/version | PASS/FAIL/NOT TESTED/NOT APPLICABLE | evidence path`. Preserve actual output checked, editable source, settings and relevant previews. Reopen exported file independently when feasible; source validation alone cannot prove export validity. For dynamic work exercise required states; for physical work differentiate digital validation from physical tests.

Review every mandatory criterion before delivery. Provide only supported claims; document renderer/platform limitations and remaining risks.

## Concrete inspection procedure
GeoJSON coordinate order is longitude, latitude; explicitly use always_xy where appropriate in pyproj. Check known control point transformation and round-trip; use appropriate projected CRS or geodesic calculation for metric distance. Validate geometries, avoid treating degrees as meters, document data license/attribution.

## Official technical references (verify current version when using)
- https://www.rfc-editor.org/rfc/rfc7946
- https://pyproj4.github.io/pyproj/stable/
