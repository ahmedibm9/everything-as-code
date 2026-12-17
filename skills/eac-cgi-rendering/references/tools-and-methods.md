# CGI and Rendering: production routes

## Tool selection
Blender Cycles for physical light transport; Eevee for realtime preview; procedural materials and geometry nodes; use color-managed output pipeline and render passes where justified.

Candidate tools are examples, not installed dependencies. Verify supported output features and native/editable format before choosing. Check installed version and exact exporter capabilities; use local fixtures to test questionable conversions. Prefer the route that retains semantic objects, units, and source over flattened visuals.

## Domain workflow
Define shot intent, camera focal length/sensor, framing, lighting ratios, material roughness/metalness and scene scale; construct real scene and test lighting with previews; tune contact shadows, reflections, texture scale and depth of field; preserve scene and asset provenance.

## Deliverable contract
Required output candidates: editable scene, render image sequence, optional passes. Choose only requested formats. Record input provenance, reference authority, version and reproduction commands. If export is unsupported, preserve the closest native source and label missing files; do not rename an incompatible format.

## Small proof before full production
Use the following representative request as an optional minimal fixture, scaling down without changing the critical format/feature: Render procedural perfume bottle studio shot with editable scene. Validate actual format support before spending effort on final styling. Do not treat this example as a completed test.
