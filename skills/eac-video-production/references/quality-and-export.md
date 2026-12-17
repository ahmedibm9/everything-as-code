# Video Production: quality gates

## Required checks (where applicable)
Inspect ffprobe stream dimensions, duration, fps, codec and audio; decode actual file to check errors, sample cuts and first/last frames; verify A/V sync by timeline and listening when available; captions and text proof; check playback on available target.

## Failure challenge
Reject output with wrong resolution or truncated last frame, fix encoder settings. Treat a detected defect as a failed gate until fixed and retested; if blocked, deliver a partial result only.

## Evidence and handoff
Record `requirement | target | observed | method/version | PASS/FAIL/NOT TESTED/NOT APPLICABLE | evidence path`. Preserve actual output checked, editable source, settings and relevant previews. Reopen exported file independently when feasible; source validation alone cannot prove export validity. For dynamic work exercise required states; for physical work differentiate digital validation from physical tests.

Review every mandatory criterion before delivery. Provide only supported claims; document renderer/platform limitations and remaining risks.

## Concrete inspection procedure
Use ffprobe -v error -show_streams -show_format -of json output.mp4; decode with ffmpeg -v error -i output.mp4 -f null - . For constant rate output inspect frame count using -count_frames and nb_read_frames; distinguish stream duration and container duration. Check exact rational fps, color tags, sample rate and start times; inspect transition frames ±1.

## Official technical references (verify current version when using)
- https://ffmpeg.org/ffprobe.html
- https://www.remotion.dev/docs/
