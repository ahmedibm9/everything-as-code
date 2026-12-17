---
name: eac-maps-gis
description: Create, recreate, refine and verify geospatial maps, GeoJSON, projections, spatial analysis through code and native authoring tools. Use when the requested artifact involves maps and gis or needs GeoJSON/GeoPackage, map source, SVG/PDF or interactive map. Skip tasks whose primary deliverable is unrelated; coordinate with relevant specialists for multi-domain work.
metadata:
  version: 3.0.0
  suite: everything-as-code
---

# EAC Maps and GIS

Produce actual GeoJSON/GeoPackage, map source, SVG/PDF or interactive map. Use independently or alongside `eac-core`; no custom runtime is required.

## Contract and mode
Identify the native deliverable, source/reference, target platform, dimensions/units, fidelity criteria, constraints and permitted tools. Use Creation for original work, Recreation for matching a reference, Refinement for repairing existing work, and Generative for meaningful variation. Combine modes when useful. Never invent missing measurements or treat aesthetic scores as accuracy. Use code-first, code-only when requested; do not replace the requested artifact with an image or send assets externally without permission. Preserve exact supplied assets, licenses and project constraints. Do not install tools or publish/deploy without authorization.

## Production
Identify source CRS, datum, coordinate order, units, extent and attribution; validate geometries; reproject to suitable projected CRS for distance/area; choose cartographic layers and scale; avoid fabricated geographic positions.

GeoPandas/Shapely for spatial ops; pyproj for CRS; QGIS for native GIS; MapLibre for web; OSMnx for permitted street data.

Read [tools and methods](references/tools-and-methods.md) for the domain route and proof plan. Select the highest-fidelity feasible route, check current docs and version where relevant, run a minimal export/reopen if support is uncertain.

## Precision and craft
Compare control points and known distances in correct CRS, inspect topology and spatial joins; account for antimeridian, projection distortion and precision; distinguish illustrative maps from navigation or surveying data.

Read [craft and fidelity](references/craft-and-fidelity.md) for mode-specific checks and comparison limits.

## Verification and delivery
Reopen spatial exports and check CRS, bounds, valid geometries, coordinates and feature count; verify known test point; inspect map legend, labels and attribution; do not claim survey-grade accuracy or live routing without evidence.

Read [quality and export](references/quality-and-export.md). Render or run actual output; inspect, measure, fix and regenerate until mandatory checks pass or a documented blocker prevents progress. Reopen the final export; regression-test changes. Report requirement, target, observed value, method/version, status (PASS / FAIL / NOT TESTED / NOT APPLICABLE), and evidence path. Deliver source, native files and relevant proof; disclose assumptions and blockers. Never call an output verified if a mandatory gate failed or was not tested. Do not promise universal fidelity, legal clearance, safety or physical performance.

## Optional collaboration
Relevant skills: `eac-data-visualization`, `eac-architecture-interiors`, `eac-ui-ux`. Invoke only installed skills needed for the job. Share the artifact contract, source, units, and acceptance checks; don't independently regenerate authoritative assets.
