# Electronics and Robotics: quality gates

## Required checks (where applicable)
Run ERC/DRC on actual design if tools exist, reconcile BOM and netlist, inspect footprint orientation and layout; parse URDF, validate positive inertias and limits, simulate motion; hardware tests and specialist review required for physical safety.

## Failure challenge
Reject incorrect footprint pin mapping or ERC error; mark hardware not tested. Treat a detected defect as a failed gate until fixed and retested; if blocked, deliver a partial result only.

## Evidence and handoff
Record `requirement | target | observed | method/version | PASS/FAIL/NOT TESTED/NOT APPLICABLE | evidence path`. Preserve actual output checked, editable source, settings and relevant previews. Reopen exported file independently when feasible; source validation alone cannot prove export validity. For dynamic work exercise required states; for physical work differentiate digital validation from physical tests.

Review every mandatory criterion before delivery. Provide only supported claims; document renderer/platform limitations and remaining risks.

## Concrete inspection procedure
Trace schematic pin numbers to exact component datasheet/package and PCB pad IDs; compare netlist against expected connectivity, power and grounding. Use KiCad ERC/DRC and inspect each exemption. For URDF check origin xyz/rpy, SI units, joint axis, positive physical inertia and expected transform at limits. No energizing hardware automatically.

## Official technical references (verify current version when using)
- https://docs.kicad.org/
- https://docs.ros.org/
