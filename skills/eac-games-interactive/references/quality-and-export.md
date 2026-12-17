# Games and Interactive Experiences: quality gates

## Required checks (where applicable)
Run playable build, test input/state transitions, reset, boundaries and collisions; inspect actual frames, measure performance on stated environment, test resize and asset loading; no unsupported device compatibility claims.

## Failure challenge
Detect nonfunctional controls or missing model asset in deployed-equivalent local build. Treat a detected defect as a failed gate until fixed and retested; if blocked, deliver a partial result only.

## Evidence and handoff
Record `requirement | target | observed | method/version | PASS/FAIL/NOT TESTED/NOT APPLICABLE | evidence path`. Preserve actual output checked, editable source, settings and relevant previews. Reopen exported file independently when feasible; source validation alone cannot prove export validity. For dynamic work exercise required states; for physical work differentiate digital validation from physical tests.

Review every mandatory criterion before delivery. Provide only supported claims; document renderer/platform limitations and remaining risks.

## Concrete inspection procedure
Define deterministic test fixtures and use fixed-step simulation for physics where applicable; assert state transitions and transforms numerically, then inspect actual frames. Explode viewer must restore exact original transforms, not accumulate offsets. Check resize, loading/error state and resource disposal; report measured FPS with hardware and scene.

## Official technical references (verify current version when using)
- https://threejs.org/docs/
- https://docs.godotengine.org/
