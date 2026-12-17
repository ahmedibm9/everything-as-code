# Audio and Music: quality gates

## Required checks (where applicable)
Decode file and inspect format, length, peak/clipping, channels and silence; verify MIDI note-on/off and tempo; check integrated loudness only with appropriate method and target; report listening review unavailable if so.

## Failure challenge
Detect clipping or hanging MIDI notes; regenerate with corrected envelope. Treat a detected defect as a failed gate until fixed and retested; if blocked, deliver a partial result only.

## Evidence and handoff
Record `requirement | target | observed | method/version | PASS/FAIL/NOT TESTED/NOT APPLICABLE | evidence path`. Preserve actual output checked, editable source, settings and relevant previews. Reopen exported file independently when feasible; source validation alone cannot prove export validity. For dynamic work exercise required states; for physical work differentiate digital validation from physical tests.

Review every mandatory criterion before delivery. Provide only supported claims; document renderer/platform limitations and remaining risks.

## Concrete inspection procedure
For 2 s at 48000 Hz expect 96000 samples per channel; compute peak amplitude from decoded PCM and distinguish peak from integrated loudness. For MIDI resolve ticks-per-quarter and tempo map to seconds, balance note-on/off, and inspect loop discontinuity in waveform; listen when available.

## Official technical references (verify current version when using)
- https://docs.scipy.org/doc/scipy/reference/signal.html
- https://supercollider.github.io/
