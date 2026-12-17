# 3D Modeling: production routes

## Tool selection
Blender Python for mesh and modifier workflows; trimesh for inspection; Three.js for web preview; CAD kernel for dimension-critical solid parts instead of mesh-only approximation.

Candidate tools are examples, not installed dependencies. Verify supported output features and native/editable format before choosing. Check installed version and exact exporter capabilities; use local fixtures to test questionable conversions. Prefer the route that retains semantic objects, units, and source over flattened visuals.

## Domain workflow
Set units, axes, origin and reference camera; block silhouette then refine topology and features; use meaningful mesh edge flow, normals, UVs and modifiers; preserve editable objects, material slots and transforms; use real mesh geometry where required.

## Deliverable contract
Required output candidates: editable BLEND/source, GLB/OBJ, mesh previews. Choose only requested formats. Record input provenance, reference authority, version and reproduction commands. If export is unsupported, preserve the closest native source and label missing files; do not rename an incompatible format.

## Small proof before full production
Use the following representative request as an optional minimal fixture, scaling down without changing the critical format/feature: Build editable low-poly desk lamp model with separate joints and GLB. Validate actual format support before spending effort on final styling. Do not treat this example as a completed test.
