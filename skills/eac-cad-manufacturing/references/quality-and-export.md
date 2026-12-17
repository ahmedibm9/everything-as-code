# CAD and Manufacturing: quality gates

## Required checks (where applicable)
Reopen STEP with kernel; validate B-rep, number of solids, volume, dimensions and interference/clearance; check STL closed mesh, units via convention, slicer bed limits and support assumptions; physical fit requires measured test print, no certification from CAD alone.

## Failure challenge
Reject interfering assembly even if preview looks correct; no physical fit claim without print. Treat a detected defect as a failed gate until fixed and retested; if blocked, deliver a partial result only.

## Evidence and handoff
Record `requirement | target | observed | method/version | PASS/FAIL/NOT TESTED/NOT APPLICABLE | evidence path`. Preserve actual output checked, editable source, settings and relevant previews. Reopen exported file independently when feasible; source validation alone cannot prove export validity. For dynamic work exercise required states; for physical work differentiate digital validation from physical tests.

Review every mandatory criterion before delivery. Provide only supported claims; document renderer/platform limitations and remaining risks.

## Concrete inspection procedure
For an illustrative key width 24.00 mm and total clearance 0.30 mm, nominal socket width is 24.30 mm, not 24.60 mm; distinguish per-side 0.15 mm. Reimport STEP, use kernel validity and bounding box queries, calculate intersection volume excluding intended contact. Measure mating features independently; STL unit convention must be documented. Fit print is a separate evidence gate.

## Official technical references (verify current version when using)
- https://cadquery.readthedocs.io/
- https://wiki.freecad.org/
