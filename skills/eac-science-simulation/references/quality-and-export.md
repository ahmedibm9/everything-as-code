# Science and Simulation: quality gates

## Required checks (where applicable)
Re-run from source, compare residuals and numerical error against tolerance, test edge conditions and convergence, verify plots reflect raw results; distinguish simulated results from experiment; no medical/engineering certification.

## Failure challenge
Reject physically impossible negative mass or unstable timestep instead of presenting graph as valid. Treat a detected defect as a failed gate until fixed and retested; if blocked, deliver a partial result only.

## Evidence and handoff
Record `requirement | target | observed | method/version | PASS/FAIL/NOT TESTED/NOT APPLICABLE | evidence path`. Preserve actual output checked, editable source, settings and relevant previews. Reopen exported file independently when feasible; source validation alone cannot prove export validity. For dynamic work exercise required states; for physical work differentiate digital validation from physical tests.

Review every mandatory criterion before delivery. Provide only supported claims; document renderer/platform limitations and remaining risks.

## Concrete inspection procedure
Define relative/absolute tolerance and compare an analytic case at multiple step sizes; report convergence trend and residuals rather than a single attractive plot. Check dimensional consistency and invariants; run sensitivity to initial conditions where relevant. Document numerical vs model uncertainty separately.

## Official technical references (verify current version when using)
- https://docs.scipy.org/doc/scipy/reference/
- https://docs.sympy.org/
