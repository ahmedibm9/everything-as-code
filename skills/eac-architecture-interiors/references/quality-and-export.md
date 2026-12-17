# Architecture and Interiors: quality gates

## Required checks (where applicable)
Reopen IFC/DXF and inspect entities, units, geometry, dimensions and room connectivity; verify plan and model consistency; flag structural/fire/accessibility review as required, no construction certification.

## Failure challenge
Reject claim of structural or code compliance based on conceptual render. Treat a detected defect as a failed gate until fixed and retested; if blocked, deliver a partial result only.

## Evidence and handoff
Record `requirement | target | observed | method/version | PASS/FAIL/NOT TESTED/NOT APPLICABLE | evidence path`. Preserve actual output checked, editable source, settings and relevant previews. Reopen exported file independently when feasible; source validation alone cannot prove export validity. For dynamic work exercise required states; for physical work differentiate digital validation from physical tests.

Review every mandatory criterion before delivery. Provide only supported claims; document renderer/platform limitations and remaining risks.

## Concrete inspection procedure
Record source survey and datum, levels, wall thickness, clear opening vs nominal door size, and room boundary. Reopen IFC and inspect storeys, units and placements; compare plan/section model dimensions and areas. Do not infer structural loads, fire ratings or jurisdictional requirements from visuals.

## Official technical references (verify current version when using)
- https://docs.ifcopenshell.org/
- https://technical.buildingsmart.org/standards/ifc/
