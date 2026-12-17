# CGI and Rendering: quality gates

## Required checks (where applicable)
Reopen scene, check asset paths and camera; inspect actual rendered frame(s) for noise, clipping, fireflies, intersections, broken textures; verify resolution, alpha/color and expected passes; render reproducibility settings.

## Failure challenge
Detect missing texture asset or transparent background mismatch in actual render. Treat a detected defect as a failed gate until fixed and retested; if blocked, deliver a partial result only.

## Evidence and handoff
Record `requirement | target | observed | method/version | PASS/FAIL/NOT TESTED/NOT APPLICABLE | evidence path`. Preserve actual output checked, editable source, settings and relevant previews. Reopen exported file independently when feasible; source validation alone cannot prove export validity. For dynamic work exercise required states; for physical work differentiate digital validation from physical tests.

Review every mandatory criterion before delivery. Provide only supported claims; document renderer/platform limitations and remaining risks.

## Concrete inspection procedure
Record active camera, focal length, sensor fit, output aspect, exposure/view transform, samples and random seed where applicable. Verify texture UV mapping and linear vs sRGB inputs. Proof at reduced resolution then inspect full-size final; avoid using pixel metrics across different tone maps.

## Official technical references (verify current version when using)
- https://docs.blender.org/manual/en/latest/render/
