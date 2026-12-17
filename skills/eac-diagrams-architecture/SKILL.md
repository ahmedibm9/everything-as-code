---
name: eac-diagrams-architecture
description: Create, recreate, refine and verify flowcharts, mind maps, UML, ERD, network and system diagrams through code and native authoring tools. Use when the requested artifact involves diagrams and architecture or needs Mermaid/D2/PlantUML/Graphviz source, SVG/PDF. Skip tasks whose primary deliverable is unrelated; coordinate with relevant specialists for multi-domain work.
metadata:
  version: 3.0.0
  suite: everything-as-code
---

# EAC Diagrams and Architecture

Produce actual Mermaid/D2/PlantUML/Graphviz source, SVG/PDF. Use independently or alongside `eac-core`; no custom runtime is required.

## Contract and mode
Identify the native deliverable, source/reference, target platform, dimensions/units, fidelity criteria, constraints and permitted tools. Use Creation for original work, Recreation for matching a reference, Refinement for repairing existing work, and Generative for meaningful variation. Combine modes when useful. Never invent missing measurements or treat aesthetic scores as accuracy. Use code-first, code-only when requested; do not replace the requested artifact with an image or send assets externally without permission. Preserve exact supplied assets, licenses and project constraints. Do not install tools or publish/deploy without authorization.

## Production
Extract nodes, relationships, direction, cardinality and hierarchy from requirements; choose diagram notation suited to semantics; maintain canonical graph data; group logically and route edges to reduce crossing; distinguish documented facts from proposed architecture.

Mermaid for supported diagram grammars; D2/Graphviz for explicit graph layout; PlantUML for UML; SVG for custom layout when semantic graph retained.

Read [tools and methods](references/tools-and-methods.md) for the domain route and proof plan. Select the highest-fidelity feasible route, check current docs and version where relevant, run a minimal export/reopen if support is uncertain.

## Precision and craft
For recreation compare node inventory, edge endpoints, labels and groups before visual alignment; check arrow direction and correct notation; use layout constraints to improve legibility without changing meaning.

Read [craft and fidelity](references/craft-and-fidelity.md) for mode-specific checks and comparison limits.

## Verification and delivery
Parse/render actual source in target version; independently compare nodes and edges with canonical graph, inspect crossing/labels/contrast and clipping; ensure exported SVG/PDF readable; no invented system dependencies.

Read [quality and export](references/quality-and-export.md). Render or run actual output; inspect, measure, fix and regenerate until mandatory checks pass or a documented blocker prevents progress. Reopen the final export; regression-test changes. Report requirement, target, observed value, method/version, status (PASS / FAIL / NOT TESTED / NOT APPLICABLE), and evidence path. Deliver source, native files and relevant proof; disclose assumptions and blockers. Never call an output verified if a mandatory gate failed or was not tested. Do not promise universal fidelity, legal clearance, safety or physical performance.

## Optional collaboration
Relevant skills: `eac-ui-ux`, `eac-electronics-robotics`, `eac-cad-manufacturing`, `eac-presentations`. Invoke only installed skills needed for the job. Share the artifact contract, source, units, and acceptance checks; don't independently regenerate authoritative assets.
