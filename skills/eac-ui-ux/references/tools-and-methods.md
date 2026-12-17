# UI and UX: production routes

## Tool selection
React or vanilla HTML/CSS/JS according to project; Playwright for real browser tests; CSS custom properties/design tokens; native design editor only if explicitly requested.

Candidate tools are examples, not installed dependencies. Verify supported output features and native/editable format before choosing. Check installed version and exact exporter capabilities; use local fixtures to test questionable conversions. Prefer the route that retains semantic objects, units, and source over flattened visuals.

## Domain workflow
Inventory user tasks, screens, states and breakpoints; implement semantic structure and reusable components; preserve existing tokens; build real interactions including errors/loading/empty states; adapt layout to actual content and keyboard navigation.

## Deliverable contract
Required output candidates: working HTML/CSS/JS or app source, tokens, screenshots. Choose only requested formats. Record input provenance, reference authority, version and reproduction commands. If export is unsupported, preserve the closest native source and label missing files; do not rename an incompatible format.

## Small proof before full production
Use the following representative request as an optional minimal fixture, scaling down without changing the critical format/feature: Build responsive product dashboard with functional filtering and error/empty states. Validate actual format support before spending effort on final styling. Do not treat this example as a completed test.
