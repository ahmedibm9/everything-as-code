# Local validation report — V3.0.0

**Status:** statically validated preview. No external publication, deployment, installation or agent invocation.

## Executed static checks
- PASS: 22/22 skill manifests pass name, YAML, description, metadata, length and four-mode checks
- PASS: 109 local Markdown links resolved (historical approval inputs excluded)
- PASS: 90/90 scenario records pass schema, unique ID, routing and status checks (66 domain, 12 cross-domain, 12 negative)
- PASS: Skills-only file types; V2 ZIP SHA-256 unchanged

## Executed toolchain smoke checks
These minimal independently scripted fixtures exercise available production/export tools, not EAC agent behavior or the 90 scenarios. They are deliberately not bundled as production deliverables.

| Toolchain | Status | Observation |
|---|---|---|
| SVG | PASS | CairoSVG rendered 100×100 SVG; XML parse, transparent counter and opaque outer region verified by pixel samples. No aesthetic review. |
| CAD STEP | PASS | CadQuery STEP export/reimport valid; measured bounding box (24.0, 10.0, 12.0) mm; key only, no fit/print test. |
| TTF | PASS | FontTools compiled and reopened a one-glyph TTF; cmap and advance verified. No shaping or OS installation test. |
| WAV | PASS | 48 kHz WAV reopened, 4800 samples (0.1 s), no clipping, zero endpoint samples. No listening review. |
| MP4 | PASS | FFmpeg encoded/decoded 320×240 MP4; ffprobe verified 30 fps and 30 frames. No visual review. |

## Agent and case study tests
- Codex, Claude Code, OpenCode CLIs not found on PATH; no runtime runs attempted.
- 90 written scenarios: 0 executed as agent evaluations.
- 144 planned controlled runs: 0 executed.
- Activation, artifact hard-gate rate and quality ratings: undefined; no measured comparative improvement.
- Physical fabrication, cross-agent invocation, visual craft and platform-specific rendering not certified.
- Fixture files for the full benchmark must be prepared and frozen before runs, as specified in the protocol.

The archive is a complete authored skills package, not a claim that the acceptance targets for runtime performance have been met.

## Package
The archive is verified by the build process for member integrity and byte-for-byte equality with the authored files. The separate SHA-256 checksum identifies the delivered ZIP.
