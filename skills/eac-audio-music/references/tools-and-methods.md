# Audio and Music: production routes

## Tool selection
Python/NumPy/SciPy for DSP; SuperCollider or Sonic Pi for synthesis; MIDI libraries for note events; FFmpeg for media conversion; use licensed or original source only.

Candidate tools are examples, not installed dependencies. Verify supported output features and native/editable format before choosing. Check installed version and exact exporter capabilities; use local fixtures to test questionable conversions. Prefer the route that retains semantic objects, units, and source over flattened visuals.

## Domain workflow
Define sample rate, bit depth, channels, duration, tempo, musical structure and target loudness if given; synthesize or edit at explicit sample times; control envelopes and headroom; preserve source and track routing; avoid copying protected compositions without permission.

## Deliverable contract
Required output candidates: WAV/FLAC/MIDI, score or synthesis source. Choose only requested formats. Record input provenance, reference authority, version and reproduction commands. If export is unsupported, preserve the closest native source and label missing files; do not rename an incompatible format.

## Small proof before full production
Use the following representative request as an optional minimal fixture, scaling down without changing the critical format/feature: Synthesize original 2-second UI notification WAV at 48 kHz. Validate actual format support before spending effort on final styling. Do not treat this example as a completed test.
