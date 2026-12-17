# Documents and Publishing: quality gates

## Required checks (where applicable)
Reopen PDF/DOCX; check pages, text extraction, required headings/content, font embedding as appropriate; render every page and inspect clipping, missing glyphs and alignment; distinguish editable DOCX from fixed PDF.

## Failure challenge
Catch missing answer or clipped table after PDF render. Treat a detected defect as a failed gate until fixed and retested; if blocked, deliver a partial result only.

## Evidence and handoff
Record `requirement | target | observed | method/version | PASS/FAIL/NOT TESTED/NOT APPLICABLE | evidence path`. Preserve actual output checked, editable source, settings and relevant previews. Reopen exported file independently when feasible; source validation alone cannot prove export validity. For dynamic work exercise required states; for physical work differentiate digital validation from physical tests.

Review every mandatory criterion before delivery. Provide only supported claims; document renderer/platform limitations and remaining risks.

## Concrete inspection procedure
Use explicit page dimensions and point/mm conversion; compare extracted text against fixture with normalization only for whitespace, not meaning. Validate page breaks and embedded fonts as relevant; render every page. For an exam verify each choice and answer key independently and ensure answer-only final page has no leaked answers earlier.

## Official technical references (verify current version when using)
- https://typst.app/docs/
- https://python-docx.readthedocs.io/
