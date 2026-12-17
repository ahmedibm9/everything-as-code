---
name: eac-audio-music
description: Create, recreate, refine and verify original music, sound effects, MIDI, DSP, synthesis through code and native authoring tools. Use when the requested artifact involves audio and music or needs WAV/FLAC/MIDI, score or synthesis source. Skip tasks whose primary deliverable is unrelated; coordinate with relevant specialists for multi-domain work.
metadata:
  version: 3.0.0
  suite: everything-as-code
---

# EAC Audio and Music

Produce actual WAV/FLAC/MIDI, score or synthesis source. Use independently or alongside `eac-core`; no custom runtime is required.

## Contract and mode
Identify the native deliverable, source/reference, target platform, dimensions/units, fidelity criteria, constraints and permitted tools. Use Creation for original work, Recreation for matching a reference, Refinement for repairing existing work, and Generative for meaningful variation. Combine modes when useful. Never invent missing measurements or treat aesthetic scores as accuracy. Use code-first, code-only when requested; do not replace the requested artifact with an image or send assets externally without permission. Preserve exact supplied assets, licenses and project constraints. Do not install tools or publish/deploy without authorization.

## Production
Define sample rate, bit depth, channels, duration, tempo, musical structure and target loudness if given; synthesize or edit at explicit sample times; control envelopes and headroom; preserve source and track routing; avoid copying protected compositions without permission.

Python/NumPy/SciPy for DSP; SuperCollider or Sonic Pi for synthesis; MIDI libraries for note events; FFmpeg for media conversion; use licensed or original source only.

Read [tools and methods](references/tools-and-methods.md) for the domain route and proof plan. Select the highest-fidelity feasible route, check current docs and version where relevant, run a minimal export/reopen if support is uncertain.

## Precision and craft
Measure sample counts, timing and tempo, inspect spectrum and envelope; listen for clicks, noise and balance when possible; ensure loop boundary continuity; do not use loudness as proxy for quality.

Read [craft and fidelity](references/craft-and-fidelity.md) for mode-specific checks and comparison limits.

## Verification and delivery
Decode file and inspect format, length, peak/clipping, channels and silence; verify MIDI note-on/off and tempo; check integrated loudness only with appropriate method and target; report listening review unavailable if so.

Read [quality and export](references/quality-and-export.md). Render or run actual output; inspect, measure, fix and regenerate until mandatory checks pass or a documented blocker prevents progress. Reopen the final export; regression-test changes. Report requirement, target, observed value, method/version, status (PASS / FAIL / NOT TESTED / NOT APPLICABLE), and evidence path. Deliver source, native files and relevant proof; disclose assumptions and blockers. Never call an output verified if a mandatory gate failed or was not tested. Do not promise universal fidelity, legal clearance, safety or physical performance.

## Optional collaboration
Relevant skills: `eac-animation`, `eac-video-production`, `eac-games-interactive`. Invoke only installed skills needed for the job. Share the artifact contract, source, units, and acceptance checks; don't independently regenerate authoritative assets.
