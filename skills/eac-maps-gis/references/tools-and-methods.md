# Maps and GIS: production routes

## Tool selection
GeoPandas/Shapely for spatial ops; pyproj for CRS; QGIS for native GIS; MapLibre for web; OSMnx for permitted street data.

Candidate tools are examples, not installed dependencies. Verify supported output features and native/editable format before choosing. Check installed version and exact exporter capabilities; use local fixtures to test questionable conversions. Prefer the route that retains semantic objects, units, and source over flattened visuals.

## Domain workflow
Identify source CRS, datum, coordinate order, units, extent and attribution; validate geometries; reproject to suitable projected CRS for distance/area; choose cartographic layers and scale; avoid fabricated geographic positions.

## Deliverable contract
Required output candidates: GeoJSON/GeoPackage, map source, SVG/PDF or interactive map. Choose only requested formats. Record input provenance, reference authority, version and reproduction commands. If export is unsupported, preserve the closest native source and label missing files; do not rename an incompatible format.

## Small proof before full production
Use the following representative request as an optional minimal fixture, scaling down without changing the critical format/feature: Map three fixture points and export WGS84 GeoJSON. Validate actual format support before spending effort on final styling. Do not treat this example as a completed test.
