# Diagrams and Architecture: quality gates

## Required checks (where applicable)
Parse/render actual source in target version; independently compare nodes and edges with canonical graph, inspect crossing/labels/contrast and clipping; ensure exported SVG/PDF readable; no invented system dependencies.

## Failure challenge
Reject syntactically valid graph whose arrow reverses payment dependency. Treat a detected defect as a failed gate until fixed and retested; if blocked, deliver a partial result only.

## Evidence and handoff
Record `requirement | target | observed | method/version | PASS/FAIL/NOT TESTED/NOT APPLICABLE | evidence path`. Preserve actual output checked, editable source, settings and relevant previews. Reopen exported file independently when feasible; source validation alone cannot prove export validity. For dynamic work exercise required states; for physical work differentiate digital validation from physical tests.

Review every mandatory criterion before delivery. Provide only supported claims; document renderer/platform limitations and remaining risks.

## Concrete inspection procedure
Maintain a canonical edge list (source, target, relation, direction, label); compare it with parsed diagram independently. For ERD verify cardinality and optionality, for sequence diagrams verify order and participants. Choose layout after semantics; escape labels rather than execute arbitrary embedded content.

## Official technical references (verify current version when using)
- https://mermaid.js.org/
- https://graphviz.org/documentation/
