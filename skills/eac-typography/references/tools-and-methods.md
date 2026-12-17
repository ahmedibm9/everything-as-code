# Typography: production routes

## Tool selection
FontTools/fontmake for compiling and inspecting fonts; FontForge scripting for outline construction; HarfBuzz or hb-shape for complex text; use shaping-capable renderer for proof.

Candidate tools are examples, not installed dependencies. Verify supported output features and native/editable format before choosing. Check installed version and exact exporter capabilities; use local fixtures to test questionable conversions. Prefer the route that retains semantic objects, units, and source over flattened visuals.

## Domain workflow
Define Unicode repertoire, design axes, units-per-em, baseline, x-height/cap height, ascenders/descenders and overshoots; design related glyph families, sidebearings and kerning; build cmap and appropriate GSUB/GPOS/GDEF, names and licensing; use real contextual Arabic forms and bidi handling where promised.

## Deliverable contract
Required output candidates: UFO or editable glyph source, TTF/OTF, WOFF2, specimen. Choose only requested formats. Record input provenance, reference authority, version and reproduction commands. If export is unsupported, preserve the closest native source and label missing files; do not rename an incompatible format.

## Small proof before full production
Use the following representative request as an optional minimal fixture, scaling down without changing the critical format/feature: Create Latin display font for A–Z and 0–9 with specimen and TTF. Validate actual format support before spending effort on final styling. Do not treat this example as a completed test.
