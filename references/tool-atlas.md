# Tool atlas — choose by artifact, not hype

Examples of possible routes, not installed dependencies or guaranteed current features. Verify official docs, supported formats, license, available version and runtime. Use only the relevant section. Prefer the existing project stack.

| Domain | Candidate tools / methods | Native source / target exports | Key check |
|---|---|---|---|
| Vector logos, icons, illustrations | SVG, Paper.js, Inkscape CLI, svgpathtools | SVG, PDF, PNG | clean paths, viewBox, scaling, legibility |
| Branding/design systems | SVG, CSS custom properties, Style Dictionary, Figma API/plugin or MCP where supported | SVG, JSON tokens, CSS, editable native layers when supported | shared tokens, consistent identity, licensed fonts |
| Generative art/patterns | p5.js, Processing, Canvas, SVG, custom geometry | JS/PDE, SVG/PNG | variation, composition, seed repeatability |
| Fonts and custom glyphs | FontTools, FontForge, UFO tools, HarfBuzz | UFO/TTX, TTF/OTF/WOFF2 | cmap, outlines, metrics, shaping, licenses |
| 2D layout and raster rendering | HTML/CSS, Canvas, Pillow, Skia, Sharp | HTML/SVG/PNG/WebP | size, text layout, color, alpha |
| UI and interactive prototypes | HTML/CSS/JS, React, existing framework, Figma supported APIs | source, working web app, editable design when supported | real interaction, responsive states, keyboard use |
| Web animations/mascots | CSS, Web Animations API, SVG, GSAP, Lottie-compatible tooling | HTML/JS/SVG, Lottie JSON where supported | idle/walk/react states, loops, runtime compatibility |
| Mathematical animation | Manim, matplotlib animation | Python, MP4/GIF | mathematical accuracy, frame timing |
| Motion graphics/video | Remotion, FFmpeg, MoviePy, Blender | project/source, MP4/WebM | duration, frame rate, audio sync, codec |
| Sprites and pixel art | Pillow, Canvas, procedural raster, aseprite CLI if available | sprite sheet, frame JSON, GIF/APNG | consistent cells, alignment, transparency |
| 3D scenes, CGI, rigging | Blender Python, glTF tools | BLEND, GLB/glTF, rendered image/video | normals, materials, camera, animation |
| Interactive 3D/AR | Three.js, Babylon.js, WebGL, glTF | HTML/JS, GLB/glTF | loading, controls, performance, scale |
| Parametric CAD | CadQuery, build123d, OpenSCAD, FreeCAD scripting | Python/SCAD/FCStd, STEP if supported, STL/3MF via supported exporter | actual dimensions, solid validity, fit |
| Mesh manipulation / 3D printing | trimesh, Blender, slicer CLI if available | STL, 3MF, GLB | manifoldness, orientation, units, bed fit |
| 2D CAD / laser cutting | ezdxf, SVG, CAD kernels | DXF/SVG/PDF | scale, closed paths, layers, kerf assumptions |
| Electronics / PCB | KiCad, SKiDL, SPICE tools | schematic/netlist, PCB project, Gerbers through CAD tools | ERC/DRC, footprints, ratings, connectivity |
| Robotics / simulation | URDF, ROS tooling, PyBullet, MuJoCo | URDF/MJCF, source, simulation output | joint limits, coordinate frames, units |
| Scientific computation | NumPy, SciPy, SymPy, domain-specific solvers | source, tables, plots, datasets | known cases, units, numerical convergence |
| Diagrams / mind maps | Mermaid, D2, Graphviz, PlantUML | .mmd/.d2/.dot/.puml, SVG/PDF | graph correctness, legibility, no clipped nodes |
| Architecture models | Structurizr DSL, Mermaid, PlantUML | DSL, rendered diagrams | consistency with actual code/infrastructure |
| Dashboards / charts | Vega-Lite, D3, Plotly, matplotlib | spec/source, interactive HTML, SVG/PNG | truthful scales, source data, accessible labels |
| GIS / geographic maps | GeoPandas, OSMnx, MapLibre, QGIS scripting | GeoJSON, GeoPackage, map HTML | CRS, attribution, data accuracy |
| Documents / books | Typst, LaTeX, Pandoc, python-docx | .typ/.tex/.md, PDF/DOCX | pagination, text, tables, RTL, print layout |
| Presentations | PptxGenJS, Slidev, Marp, native Slides API | PPTX, HTML, PDF | slide count, overflow, editable content |
| Spreadsheets | openpyxl, XlsxWriter, native spreadsheet API | XLSX, CSV | formulas, ranges, recalculation where supported |
| Audio / music synthesis | Web Audio API, SuperCollider, Sonic Pi, MIDI libraries | source, WAV, MIDI | timing, peaks, clipping, rights |
| Games and interactive worlds | Godot, Phaser, Three.js | project files, playable build | gameplay loop, inputs, performance |
| Packaging / dielines | SVG, ezdxf, CAD, PDF tooling | dieline SVG/DXF/PDF, 3D mockup | dimensions, bleed, fold/cut layers, printer spec |
| Embroidery | pyembroidery | stitch source, DST/PES where supported | stitch count, hoop bounds, machine compatibility |
| CNC / fabrication | CAD/CAM software and verified postprocessors | CAD, toolpaths, controller-specific G-code | simulation, machine limits, human approval before running |
| Infrastructure | Terraform/OpenTofu, Pulumi, provider APIs | IaC source, plan | plan/diff, secret handling, no unapproved apply |
| Automation / integrations | Python, Node, n8n, GitHub Actions, CLI/MCP | scripts, workflow definitions | dry run, retry/idempotency, permissions |
| Browser automation | Playwright, browser tooling | automation source, screenshots/reports | selectors, authorized actions, assertions |

## For anything not listed

1. Search the native format specification and ecosystem (e.g., “generate [format] programmatically”).
2. Prefer official library/CLI docs or existing project integrations; inspect installed binaries and versions.
3. Confirm the tool creates the actual artifact rather than merely displaying or importing it.
4. Run a minimal export and reopen it; then implement the full artifact.
5. Document the new route in the project if reuse is useful. Do not silently modify this skill.

## Useful documentation starting points

- https://developer.mozilla.org/en-US/docs/Web/SVG
- https://fonttools.readthedocs.io/ ; https://harfbuzz.github.io/
- https://threejs.org/docs/ ; https://docs.blender.org/api/current/
- https://cadquery.readthedocs.io/ ; https://openscad.org/
- https://mermaid.js.org/ ; https://d2lang.com/
- https://www.remotion.dev/docs/ ; https://ffmpeg.org/documentation.html
- https://typst.app/docs/ ; https://gitbrent.github.io/PptxGenJS/
- https://www.kicad.org/ ; https://playwright.dev/docs/intro

These are entry points, not a verified compatibility matrix. Current syntax and capabilities must be checked per task.
