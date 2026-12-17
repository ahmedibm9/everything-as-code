# Animation: quality gates

## Required checks (where applicable)
Exercise every state and transition including interrupt/reset; sample frames at boundaries; inspect clipping, pivots, jitter and seam; test actual target player and reduced-motion behavior; export native timeline and playable proof.

## Failure challenge
Detect unsupported Lottie effect and provide compatible export or mark blocked. Treat a detected defect as a failed gate until fixed and retested; if blocked, deliver a partial result only.

## Evidence and handoff
Record `requirement | target | observed | method/version | PASS/FAIL/NOT TESTED/NOT APPLICABLE | evidence path`. Preserve actual output checked, editable source, settings and relevant previews. Reopen exported file independently when feasible; source validation alone cannot prove export validity. For dynamic work exercise required states; for physical work differentiate digital validation from physical tests.

Review every mandatory criterion before delivery. Provide only supported claims; document renderer/platform limitations and remaining risks.

## Concrete inspection procedure
Build a transition table with allowed events and interrupt policy; use monotonic timeline time, explicit easing and transform origin. For loops compare first/last poses and derivatives, then play several cycles. Test prefers-reduced-motion with browser emulation, and never assume a Lottie renderer supports arbitrary SVG filters.

## Official technical references (verify current version when using)
- https://developer.mozilla.org/en-US/docs/Web/API/Web_Animations_API
- https://lottie.github.io/lottie-spec/
