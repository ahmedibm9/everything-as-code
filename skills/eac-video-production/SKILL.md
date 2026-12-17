---
name: eac-video-production
description: Create, recreate, refine and verify video editing, captions, reels, MP4, motion graphics rendering through code and native authoring tools. Use when the requested artifact involves video production or needs editable timeline/source, encoded MP4/WebM, frame proofs. Skip tasks whose primary deliverable is unrelated; coordinate with relevant specialists for multi-domain work.
metadata:
  version: 3.0.0
  suite: everything-as-code
---

# EAC Video Production

Produce actual editable timeline/source, encoded MP4/WebM, frame proofs. Use independently or alongside `eac-core`; no custom runtime is required.

## Contract and mode
Identify the native deliverable, source/reference, target platform, dimensions/units, fidelity criteria, constraints and permitted tools. Use Creation for original work, Recreation for matching a reference, Refinement for repairing existing work, and Generative for meaningful variation. Combine modes when useful. Never invent missing measurements or treat aesthetic scores as accuracy. Use code-first, code-only when requested; do not replace the requested artifact with an image or send assets externally without permission. Preserve exact supplied assets, licenses and project constraints. Do not install tools or publish/deploy without authorization.

## Production
Storyboard beats and frame-accurate shot list; choose resolution, frame rate, codec, color space, audio rate and caption safe zones; use rational frame timestamps and explicit transitions; normalize assets; render representative frames before full encode; preserve editable timeline.

Remotion for React motion scenes; FFmpeg for encoding, muxing and transforms; use native NLE interchange only when supported; ffprobe for metadata.

Read [tools and methods](references/tools-and-methods.md) for the domain route and proof plan. Select the highest-fidelity feasible route, check current docs and version where relevant, run a minimal export/reopen if support is uncertain.

## Precision and craft
Match cuts, framing, type and transitions to reference with same fps and time origin; inspect at intended display size; preserve audio sync and dialogue intelligibility; avoid over-compression, clipped captions and unlicensed media.

Read [craft and fidelity](references/craft-and-fidelity.md) for mode-specific checks and comparison limits.

## Verification and delivery
Inspect ffprobe stream dimensions, duration, fps, codec and audio; decode actual file to check errors, sample cuts and first/last frames; verify A/V sync by timeline and listening when available; captions and text proof; check playback on available target.

Read [quality and export](references/quality-and-export.md). Render or run actual output; inspect, measure, fix and regenerate until mandatory checks pass or a documented blocker prevents progress. Reopen the final export; regression-test changes. Report requirement, target, observed value, method/version, status (PASS / FAIL / NOT TESTED / NOT APPLICABLE), and evidence path. Deliver source, native files and relevant proof; disclose assumptions and blockers. Never call an output verified if a mandatory gate failed or was not tested. Do not promise universal fidelity, legal clearance, safety or physical performance.

## Optional collaboration
Relevant skills: `eac-animation`, `eac-audio-music`, `eac-graphic-design`, `eac-science-simulation`. Invoke only installed skills needed for the job. Share the artifact contract, source, units, and acceptance checks; don't independently regenerate authoritative assets.
