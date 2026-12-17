# Packaging and Physical Design: production routes

## Tool selection
SVG/DXF for precise dielines; CAD for dimensional fit; Blender for mockups; use printer/vendor templates as authority.

Candidate tools are examples, not installed dependencies. Verify supported output features and native/editable format before choosing. Check installed version and exact exporter capabilities; use local fixtures to test questionable conversions. Prefer the route that retains semantic objects, units, and source over flattened visuals.

## Domain workflow
Define product dimensions, material thickness, panel sequence, grain direction if known, closure and tolerances; model fold/cut/perf layers separately; reserve bleed/safe areas per vendor; place copy and barcode without distorting.

## Deliverable contract
Required output candidates: dimensioned dieline SVG/PDF/DXF, editable source, mockup. Choose only requested formats. Record input provenance, reference authority, version and reproduction commands. If export is unsupported, preserve the closest native source and label missing files; do not rename an incompatible format.

## Small proof before full production
Use the following representative request as an optional minimal fixture, scaling down without changing the critical format/feature: Design folding carton dieline for 60×40×100 mm product with vendor bleed fixture. Validate actual format support before spending effort on final styling. Do not treat this example as a completed test.
