# Data Visualization: production routes

## Tool selection
Vega-Lite for declarative charts; D3 for bespoke graphics; Plotly for interactive exploration; matplotlib for static scientific plots.

Candidate tools are examples, not installed dependencies. Verify supported output features and native/editable format before choosing. Check installed version and exact exporter capabilities; use local fixtures to test questionable conversions. Prefer the route that retains semantic objects, units, and source over flattened visuals.

## Domain workflow
Validate schema, units, missing values and aggregation; choose encoding appropriate to question; make scale and transformations explicit; preserve raw values and source; use accessible contrast, direct labels and uncertainty where justified.

## Deliverable contract
Required output candidates: data, chart spec, SVG/HTML or accessible report. Choose only requested formats. Record input provenance, reference authority, version and reproduction commands. If export is unsupported, preserve the closest native source and label missing files; do not rename an incompatible format.

## Small proof before full production
Use the following representative request as an optional minimal fixture, scaling down without changing the critical format/feature: Build revenue chart from fixed CSV including missing month without invented data. Validate actual format support before spending effort on final styling. Do not treat this example as a completed test.
