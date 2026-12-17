# Electronics and Robotics: production routes

## Tool selection
KiCad CLI/native project for ERC/DRC; SKiDL for programmatic netlists; URDF/ROS or MuJoCo for robot models; verify exact datasheets and footprints.

Candidate tools are examples, not installed dependencies. Verify supported output features and native/editable format before choosing. Check installed version and exact exporter capabilities; use local fixtures to test questionable conversions. Prefer the route that retains semantic objects, units, and source over flattened visuals.

## Domain workflow
Define power domains, signal levels, pinout, current and thermal limits, constraints and component availability; separate schematic/netlist from layout; select footprints by actual package; for robotics define link frames, joints, inertias and limits; simulate before hardware claims.

## Deliverable contract
Required output candidates: KiCad project/netlist/BOM, URDF, simulation source. Choose only requested formats. Record input provenance, reference authority, version and reproduction commands. If export is unsupported, preserve the closest native source and label missing files; do not rename an incompatible format.

## Small proof before full production
Use the following representative request as an optional minimal fixture, scaling down without changing the critical format/feature: Produce low-voltage LED indicator schematic with calculated resistor and BOM. Validate actual format support before spending effort on final styling. Do not treat this example as a completed test.
