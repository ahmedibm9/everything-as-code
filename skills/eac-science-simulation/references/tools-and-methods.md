# Science and Simulation: production routes

## Tool selection
SymPy for symbolic reference; NumPy/SciPy for numerical methods; domain solvers for validated physics; use appropriate units library and numerical error analysis.

Candidate tools are examples, not installed dependencies. Verify supported output features and native/editable format before choosing. Check installed version and exact exporter capabilities; use local fixtures to test questionable conversions. Prefer the route that retains semantic objects, units, and source over flattened visuals.

## Domain workflow
Specify model equations, assumptions, initial/boundary conditions, units, parameters and solver tolerances; derive analytical baseline when possible; select algorithm for stiffness/stability; separate model from visualization; store seeds and environment.

## Deliverable contract
Required output candidates: scripts/notebooks, data, equations and reproducible plots. Choose only requested formats. Record input provenance, reference authority, version and reproduction commands. If export is unsupported, preserve the closest native source and label missing files; do not rename an incompatible format.

## Small proof before full production
Use the following representative request as an optional minimal fixture, scaling down without changing the critical format/feature: Simulate ideal projectile with analytical baseline and units. Validate actual format support before spending effort on final styling. Do not treat this example as a completed test.
