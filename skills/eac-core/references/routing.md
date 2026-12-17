# Static specialist routing
Read only relevant installed skills; names below are invocation names, not mandatory dependencies. When a specialist is absent, use its listed output/check examples as a fallback and disclose the limitation. No automatic loader or external runtime.
| Skill | Trigger | Native outputs | Handoff candidates |
|---|---|---|---|
| `eac-graphic-design` | logos, visual identities, icons, posters, vector artwork | SVG, editable design source, PNG/PDF proofs | typography, generative-art, packaging-physical, ui-ux |
| `eac-typography` | typefaces, glyphs, wordmarks, TTF, OTF, WOFF2, Arabic shaping | UFO or editable glyph source, TTF/OTF, WOFF2, specimen | graphic-design, documents-publishing, ui-ux |
| `eac-animation` | motion graphics, mascots, rigs, SVG animation, Lottie, timeline | editable rig/timeline, runnable animation, Lottie JSON when supported | graphic-design, video-production, 3d-modeling, games-interactive, ui-ux |
| `eac-video-production` | video editing, captions, reels, MP4, motion graphics rendering | editable timeline/source, encoded MP4/WebM, frame proofs | animation, audio-music, graphic-design, science-simulation |
| `eac-3d-modeling` | mesh modeling, sculpting, GLB, OBJ, topology, UVs | editable BLEND/source, GLB/OBJ, mesh previews | cgi-rendering, cad-manufacturing, games-interactive |
| `eac-cgi-rendering` | lighting, cameras, photorealistic render, product mockups, cinematic scenes | editable scene, render image sequence, optional passes | 3d-modeling, graphic-design, animation, video-production |
| `eac-cad-manufacturing` | parametric CAD, parts, STEP, STL, assemblies, 3D printing | parametric source, STEP, STL, technical drawing, fit report | 3d-modeling, packaging-physical, games-interactive, diagrams-architecture |
| `eac-ui-ux` | responsive websites, design systems, components, interactive interfaces | working HTML/CSS/JS or app source, tokens, screenshots | graphic-design, typography, animation, data-visualization |
| `eac-presentations` | slide decks, editable PPTX, Slidev, keynote-style layouts | PPTX or agreed editable deck source, PDF/PNG previews | graphic-design, documents-publishing, data-visualization, typography |
| `eac-documents-publishing` | PDF, DOCX, books, exams, reports, typesetting | editable source/DOCX, PDF, page proofs | typography, graphic-design, presentations, data-visualization |
| `eac-diagrams-architecture` | flowcharts, mind maps, UML, ERD, network and system diagrams | Mermaid/D2/PlantUML/Graphviz source, SVG/PDF | ui-ux, electronics-robotics, cad-manufacturing, presentations |
| `eac-audio-music` | original music, sound effects, MIDI, DSP, synthesis | WAV/FLAC/MIDI, score or synthesis source | animation, video-production, games-interactive |
| `eac-electronics-robotics` | schematics, PCB, netlists, BOM, URDF and robot models | KiCad project/netlist/BOM, URDF, simulation source | cad-manufacturing, science-simulation, diagrams-architecture |
| `eac-science-simulation` | mathematical models, numerical solvers, physics, educational simulations | scripts/notebooks, data, equations and reproducible plots | data-visualization, electronics-robotics, animation |
| `eac-data-visualization` | charts, dashboards, infographics, data graphics | data, chart spec, SVG/HTML or accessible report | science-simulation, ui-ux, presentations, documents-publishing |
| `eac-maps-gis` | geospatial maps, GeoJSON, projections, spatial analysis | GeoJSON/GeoPackage, map source, SVG/PDF or interactive map | data-visualization, architecture-interiors, ui-ux |
| `eac-games-interactive` | games, WebGL, Three.js, interactive 3D, simulations with controls | runnable source project, assets, playable build | 3d-modeling, animation, ui-ux, cad-manufacturing |
| `eac-generative-art` | procedural visuals, algorithmic art, patterns, generative design | generator source, seed manifest, SVG/PNG or shader outputs | graphic-design, animation, typography, packaging-physical |
| `eac-packaging-physical` | packaging, dielines, labels, product mockups, folding cartons | dimensioned dieline SVG/PDF/DXF, editable source, mockup | graphic-design, cad-manufacturing, cgi-rendering |
| `eac-architecture-interiors` | BIM, floor plans, room layout, architectural concept, IFC | dimensioned plans, IFC/DXF/model source, rendered proof | cad-manufacturing, 3d-modeling, cgi-rendering, maps-gis |
| `eac-textile-fabrication` | embroidery, laser cutting, CNC, stitch/path generation | DST/PES or machine-approved DXF/SVG, editable source, simulation proof | graphic-design, cad-manufacturing, packaging-physical |

## Unlisted domains
For spreadsheets use openpyxl or native spreadsheet APIs, verify formulas, cached values, references and rendered layout; for infrastructure use Terraform/Pulumi or provider APIs, validate plan and permissions, do not apply without approval. For any unfamiliar artifact identify native specification, suitable libraries, proof export, domain constraints and checks; do not claim a dedicated skill exists.

## Cross-domain handoffs
- Branding: graphic-design owns mark, palette and layout; typography owns glyphs and shaping; generative-art owns seeds and diversity; animation uses approved vectors; CGI uses approved assets; UI uses tokens; documents assemble guidelines.
- Mechanical assembly: CAD owns dimensions/solids; 3D modeling handles tessellation without scale drift; interactive owns viewer transforms and controls. CAD fit checks are separate from viewer checks.
- Video: animation owns timelines/keyframes; science owns validated equations; audio owns tracks; video owns encode, cuts and sync.
- Deck/report: data-viz owns verified dataset and chart spec; graphic-design owns visual assets; presentation/document skills own page layout and final exports.
- Packaging: CAD owns measured product and fit; packaging owns dieline and vendor layers; graphic-design owns artwork; CGI produces mockup but does not certify fit.
- Robot: electronics owns component data and URDF frames; CAD owns parts; science owns model assumptions; interactive renders validated motion.

For broader candidate tools, consult [tool atlas](tool-atlas.md).
