# Animation: production routes

## Tool selection
SVG/CSS/WAAPI for simple web motion; GSAP for timelines; Blender rig for 3D; Lottie only if target player supports used features; Manim for mathematical motion.

Candidate tools are examples, not installed dependencies. Verify supported output features and native/editable format before choosing. Check installed version and exact exporter capabilities; use local fixtures to test questionable conversions. Prefer the route that retains semantic objects, units, and source over flattened visuals.

## Domain workflow
Define states, durations, transition graph, pivot points, constraints and motion curves; separate character anatomy from state logic; implement meaningful poses, anticipation, follow-through and stable anchoring; use deterministic timeline and frame sampling; honor reduced motion.

## Deliverable contract
Required output candidates: editable rig/timeline, runnable animation, Lottie JSON when supported. Choose only requested formats. Record input provenance, reference authority, version and reproduction commands. If export is unsupported, preserve the closest native source and label missing files; do not rename an incompatible format.

## Small proof before full production
Use the following representative request as an optional minimal fixture, scaling down without changing the critical format/feature: Build SVG companion with idle/walk/sleep/reaction and all transitions. Validate actual format support before spending effort on final styling. Do not treat this example as a completed test.
