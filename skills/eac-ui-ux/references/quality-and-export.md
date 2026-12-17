# UI and UX: quality gates

## Required checks (where applicable)
Run build and browser smoke tests; test required flows, keyboard/focus, reduced motion, responsive overflow and contrast; inspect actual screenshots at defined viewport sizes; verify no console errors or fake buttons; note untested browsers.

## Failure challenge
Catch keyboard-inaccessible modal or horizontal overflow before delivery. Treat a detected defect as a failed gate until fixed and retested; if blocked, deliver a partial result only.

## Evidence and handoff
Record `requirement | target | observed | method/version | PASS/FAIL/NOT TESTED/NOT APPLICABLE | evidence path`. Preserve actual output checked, editable source, settings and relevant previews. Reopen exported file independently when feasible; source validation alone cannot prove export validity. For dynamic work exercise required states; for physical work differentiate digital validation from physical tests.

Review every mandatory criterion before delivery. Provide only supported claims; document renderer/platform limitations and remaining risks.

## Concrete inspection procedure
Use Playwright viewport + deviceScaleFactor, wait for fonts and stable content, disable unrelated animations for screenshots, check boundingClientRect and scrollWidth. Exercise real clicks, keyboard tab order, focus restoration and invalid input; test accessible name and role. WCAG contrast applies to relevant UI/text, not a blanket logo requirement.

## Official technical references (verify current version when using)
- https://playwright.dev/docs/intro
- https://www.w3.org/TR/WCAG22/
