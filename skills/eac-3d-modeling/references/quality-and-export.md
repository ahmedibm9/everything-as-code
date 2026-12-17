# 3D Modeling: quality gates

## Required checks (where applicable)
Check actual exported mesh bounds, faces, normals, degenerate triangles, manifoldness when required, UV/material bindings and scene transforms; reopen GLB or OBJ and inspect multi-view; check mesh density vs use case.

## Failure challenge
Find inverted normals or missing GLB material and fix export. Treat a detected defect as a failed gate until fixed and retested; if blocked, deliver a partial result only.

## Evidence and handoff
Record `requirement | target | observed | method/version | PASS/FAIL/NOT TESTED/NOT APPLICABLE | evidence path`. Preserve actual output checked, editable source, settings and relevant previews. Reopen exported file independently when feasible; source validation alone cannot prove export validity. For dynamic work exercise required states; for physical work differentiate digital validation from physical tests.

Review every mandatory criterion before delivery. Provide only supported claims; document renderer/platform limitations and remaining risks.

## Concrete inspection procedure
Before exporting, record local and world bounding boxes, axis convention and applied scale; glTF uses meters by convention. Inspect normals, degenerate triangles and disconnected components using mesh analysis; do not repair intentional open surfaces into solids without instruction. Compare vertex or sampled surface distances only after meaningful registration.

## Official technical references (verify current version when using)
- https://docs.blender.org/api/current/
- https://registry.khronos.org/glTF/specs/2.0/glTF-2.0.html
