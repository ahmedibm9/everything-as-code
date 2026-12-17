# Precision protocol

Use for exact references, manufacturing dimensions, numerical results, critical visual quality, format conversions or other fidelity-sensitive work. Precision is closeness to a defined target, not the number of decimal places or complexity of the implementation.

## Requirements and source priority

Use the current user brief, original native assets and explicit measurements as ground truth; then authoritative design specs, format specifications and relevant official documentation; then measured image evidence; then labeled assumptions. Resolve contradictory sources rather than silently selecting one. Identify which values are exact, approximate, derived or unknown. A reference photograph cannot establish hidden geometry, real material properties or absolute size without a scale or other evidence. Distinguish visible fidelity from inferred structure.

For complex work use a matrix such as:

| ID | Requirement | Source | Acceptance criterion | Test | Result |
|---|---|---|---|---|---|
| D1 | Hole diameter | user dimension | 10 mm within user tolerance | CAD measurement | pending |
| V1 | Logo silhouette | supplied vector | preserve paths/transforms | normalized geometry/overlay | pending |
| F1 | Animation duration | brief | 10 seconds at target FPS | decoded timeline | pending |

Never treat example values as actual requirements. If tolerances are unspecified, choose and justify a working tolerance when domain knowledge supports it; otherwise report raw error and label any assumption. For safety-critical tolerances obtain appropriate engineering review. Do not silently weaken acceptance criteria after generation.

## Visual recreation workflow

1. Inspect originals at their native resolution; read embedded vector paths, source code, metadata, fonts, tokens and dimensions before relying on screenshots. Prefer copying allowed exact assets, then reconstruction from known geometry, then constrained fitting from image evidence. If vectorization is needed, clean path topology rather than accepting noisy auto-tracing blindly.
2. Map viewBox/canvas, units, origin, scale, layout grid, feature landmarks, proportions, alignment, stroke widths, corner radii, color space and typography. Distinguish actual design details from raster compression, antialiasing, lighting and perspective. For photos or 3D references, separate camera and lighting from model geometry.
3. Reconstruct with explicit geometry and constraints. Use real font shaping, measured spacing and baselines. Reuse exact design tokens and authorized assets. Match visible features; label hidden/inferred geometry.
4. Render the actual output at the same resolution, viewport, aspect ratio, background, camera, frame time and color conditions as the reference where possible. Preserve a raw comparison; if aligning for analysis, document the transformation and do not hide scale/layout errors through arbitrary warping.
5. Inspect side-by-side, transparent overlays, difference maps and landmark deviations. Use appropriate metrics in addition to human-visible review: pixel error for like-for-like raster rendering; SSIM for structural appearance; silhouette IoU or contour distances for marks; color difference (e.g. Delta E 2000 in suitable calibrated color spaces) for palette; bounding boxes/baseline deviations for layout. Metrics have limits, particularly with different renderers and backgrounds. Do not interpret a generic embedding or SSIM value as a percentage of overall fidelity.
6. Fix high-impact defects first (wrong silhouette, layout, type, scale, color), then smaller details. Re-render and compare. Report measured residual errors, unknowns and whether the requested match was achieved under defined checks. If no reference renderer or visual inspection is available, disclose the limitation.

## Numerical and geometric precision

- Keep units explicit at import, calculation, modeling and export; confirm scale after reimport. Use a consistent coordinate frame and verify transforms, handedness and rotation conventions. Preserve source values; round only where intended, normally at presentation or specified manufacturing/export tolerance.
- Use suitable numerical methods and domain kernels, not manual approximations where exact constrained geometry is available. Test known cases, dimensional consistency, conservation or invariants as applicable. For numerical solvers check convergence and sensitivity; avoid claims of exact arithmetic from floating-point output.
- CAD: measure every critical dimension and interface on the actual exported/reimported model; distinguish nominal dimensions, clearance, manufacturing tolerance and mesh tessellation tolerance. Check solids, holes, wall thickness, clearances and interferences as applicable. STL often does not encode units; record the unit convention. Render and inspect multiple views and exploded/assembled states if requested. Slicer checks and test prints are separate evidence.
- Conversions: verify round-trip structure, geometry, content, layers, text, units, metadata and compatibility where relevant. Explicitly disclose lossy conversions or flattened elements.

## Motion, behavior and systems

Define expected state transitions, input sequences, keyframes, durations and edge cases. Execute representative tests against the actual runtime. For video decode output and check frames/duration/audio. For animations inspect start, end, key states and loop seam. For software check behavior at actual target viewports, keyboard and error states. For performance use actual measurements on a described environment, not invented FPS or latency claims.

## Evidence and refinement

Maintain a concise defect list for complex work: expected, observed, measured error, severity, root cause, change, retest result. Never conceal regressions; retain best passing revision. Avoid unbounded optimization and unnecessary changes. Stop when required criteria pass and quality is appropriate or a material blocker remains; report which checks ran and what was not verified. Exact digital source preservation can sometimes be proven; exact visual, physical and commercial equivalence often cannot.
