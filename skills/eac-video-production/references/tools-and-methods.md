# Video Production: production routes

## Tool selection
Remotion for React motion scenes; FFmpeg for encoding, muxing and transforms; use native NLE interchange only when supported; ffprobe for metadata.

Candidate tools are examples, not installed dependencies. Verify supported output features and native/editable format before choosing. Check installed version and exact exporter capabilities; use local fixtures to test questionable conversions. Prefer the route that retains semantic objects, units, and source over flattened visuals.

## Domain workflow
Storyboard beats and frame-accurate shot list; choose resolution, frame rate, codec, color space, audio rate and caption safe zones; use rational frame timestamps and explicit transitions; normalize assets; render representative frames before full encode; preserve editable timeline.

## Deliverable contract
Required output candidates: editable timeline/source, encoded MP4/WebM, frame proofs. Choose only requested formats. Record input provenance, reference authority, version and reproduction commands. If export is unsupported, preserve the closest native source and label missing files; do not rename an incompatible format.

## Small proof before full production
Use the following representative request as an optional minimal fixture, scaling down without changing the critical format/feature: Render 15 s 1080p 30 fps educational MP4 from editable timeline. Validate actual format support before spending effort on final styling. Do not treat this example as a completed test.
