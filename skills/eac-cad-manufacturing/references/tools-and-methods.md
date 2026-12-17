# CAD and Manufacturing: production routes

## Tool selection
CadQuery/OCP or FreeCAD for B-rep solids and STEP; OpenSCAD for CSG and meshes; slicer for machine constraints; trimesh for mesh verification, not substitute for solid kernel.

Candidate tools are examples, not installed dependencies. Verify supported output features and native/editable format before choosing. Check installed version and exact exporter capabilities; use local fixtures to test questionable conversions. Prefer the route that retains semantic objects, units, and source over flattened visuals.

## Domain workflow
Establish datum, units, dimensioned sketches, constraints and tolerance stack; model positive/negative features parametrically; define assembly mates and explicit clearance convention (total vs per-side); model chamfers/fillets and manufacturing limits; export solid and tessellate with recorded deflection.

## Deliverable contract
Required output candidates: parametric source, STEP, STL, technical drawing, fit report. Choose only requested formats. Record input provenance, reference authority, version and reproduction commands. If export is unsupported, preserve the closest native source and label missing files; do not rename an incompatible format.

## Small proof before full production
Use the following representative request as an optional minimal fixture, scaling down without changing the critical format/feature: Make parametric 120×80×60 mm base and 24×10×12 mm key with agreed total clearance. Validate actual format support before spending effort on final styling. Do not treat this example as a completed test.
