# Generative Art: quality gates

## Required checks (where applicable)
Render representative seeds and edge parameters; inspect actual outputs for overlap/clipping/degeneracy; verify reproducibility and diversity using suitable metrics plus visual review; no worldwide uniqueness claims.

## Failure challenge
Reject palette-only variations as distinct concepts in requested batch. Treat a detected defect as a failed gate until fixed and retested; if blocked, deliver a partial result only.

## Evidence and handoff
Record `requirement | target | observed | method/version | PASS/FAIL/NOT TESTED/NOT APPLICABLE | evidence path`. Preserve actual output checked, editable source, settings and relevant previews. Reopen exported file independently when feasible; source validation alone cannot prove export validity. For dynamic work exercise required states; for physical work differentiate digital validation from physical tests.

Review every mandatory criterion before delivery. Provide only supported claims; document renderer/platform limitations and remaining risks.

## Concrete inspection procedure
Store seed, PRNG implementation/version and parameter schema; compare same seed geometry after serialization and sample multiple seeds from each family. Use normalized monochrome mask/contour or embeddings for candidate screening, then manually review meaningful differences. Calibrate threshold on known duplicates; no universal uniqueness cutoff.

## Official technical references (verify current version when using)
- https://p5js.org/reference/
- https://paperjs.org/reference/
