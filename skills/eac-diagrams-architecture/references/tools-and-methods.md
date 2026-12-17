# Diagrams and Architecture: production routes

## Tool selection
Mermaid for supported diagram grammars; D2/Graphviz for explicit graph layout; PlantUML for UML; SVG for custom layout when semantic graph retained.

Candidate tools are examples, not installed dependencies. Verify supported output features and native/editable format before choosing. Check installed version and exact exporter capabilities; use local fixtures to test questionable conversions. Prefer the route that retains semantic objects, units, and source over flattened visuals.

## Domain workflow
Extract nodes, relationships, direction, cardinality and hierarchy from requirements; choose diagram notation suited to semantics; maintain canonical graph data; group logically and route edges to reduce crossing; distinguish documented facts from proposed architecture.

## Deliverable contract
Required output candidates: Mermaid/D2/PlantUML/Graphviz source, SVG/PDF. Choose only requested formats. Record input provenance, reference authority, version and reproduction commands. If export is unsupported, preserve the closest native source and label missing files; do not rename an incompatible format.

## Small proof before full production
Use the following representative request as an optional minimal fixture, scaling down without changing the critical format/feature: Create flowchart of approval/rejection process with explicit retry edge. Validate actual format support before spending effort on final styling. Do not treat this example as a completed test.
