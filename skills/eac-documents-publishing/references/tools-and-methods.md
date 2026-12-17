# Documents and Publishing: production routes

## Tool selection
Typst or LaTeX for controlled typesetting; python-docx for editable Word; Pandoc for conversions where fidelity permits; use PDF parser and actual renderer.

Candidate tools are examples, not installed dependencies. Verify supported output features and native/editable format before choosing. Check installed version and exact exporter capabilities; use local fixtures to test questionable conversions. Prefer the route that retains semantic objects, units, and source over flattened visuals.

## Domain workflow
Define page size, margins, grid, paragraph styles, headings, tables, pagination and required content; handle complex scripts with shaping-aware engine; use real text and accessible structure when possible; separate source content and layout; avoid brittle manual page positions.

## Deliverable contract
Required output candidates: editable source/DOCX, PDF, page proofs. Choose only requested formats. Record input provenance, reference authority, version and reproduction commands. If export is unsupported, preserve the closest native source and label missing files; do not rename an incompatible format.

## Small proof before full production
Use the following representative request as an optional minimal fixture, scaling down without changing the critical format/feature: Generate two-page exam plus final answer-key-only page from fixture. Validate actual format support before spending effort on final styling. Do not treat this example as a completed test.
