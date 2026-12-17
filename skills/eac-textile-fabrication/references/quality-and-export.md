# Textile and Fabrication: quality gates

## Required checks (where applicable)
Reopen exported format, check path/stitch counts, extents, travel and jumps, closed contours and duplicate cuts; verify machine-specific format and simulation, mark physical result untested; no automatic machine operation.

## Failure challenge
Reject unsafe unknown CNC postprocessor or out-of-bounds toolpath. Treat a detected defect as a failed gate until fixed and retested; if blocked, deliver a partial result only.

## Evidence and handoff
Record `requirement | target | observed | method/version | PASS/FAIL/NOT TESTED/NOT APPLICABLE | evidence path`. Preserve actual output checked, editable source, settings and relevant previews. Reopen exported file independently when feasible; source validation alone cannot prove export validity. For dynamic work exercise required states; for physical work differentiate digital validation from physical tests.

Review every mandatory criterion before delivery. Provide only supported claims; document renderer/platform limitations and remaining risks.

## Concrete inspection procedure
Check machine-specific unit and coordinate conventions on reimport. For embroidery inspect stitch density, jumps, trims, underlay and hoop limits; for laser check kerf sign, path duplication, inner-before-outer cuts and bounds. For CNC require known postprocessor, material and machine limits plus simulation and operator approval; no generic executable G-code defaults.

## Official technical references (verify current version when using)
- https://github.com/EmbroidePy/pyembroidery
- https://linuxcnc.org/docs/
