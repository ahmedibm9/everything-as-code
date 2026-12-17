# Games and Interactive Experiences: production routes

## Tool selection
Three.js for web 3D; Phaser for 2D; Godot for full games; choose native engine based on target and performance; use browser automation or engine test tools.

Candidate tools are examples, not installed dependencies. Verify supported output features and native/editable format before choosing. Check installed version and exact exporter capabilities; use local fixtures to test questionable conversions. Prefer the route that retains semantic objects, units, and source over flattened visuals.

## Domain workflow
Define core loop, input map, states, physics/time step, camera, assets and target device; separate simulation from rendering; implement actual controls and feedback; manage asset loading and cleanup; support keyboard/touch where requested.

## Deliverable contract
Required output candidates: runnable source project, assets, playable build. Choose only requested formats. Record input provenance, reference authority, version and reproduction commands. If export is unsupported, preserve the closest native source and label missing files; do not rename an incompatible format.

## Small proof before full production
Use the following representative request as an optional minimal fixture, scaling down without changing the critical format/feature: Build WebGL assembly viewer with functional explode/reset and orbit. Validate actual format support before spending effort on final styling. Do not treat this example as a completed test.
