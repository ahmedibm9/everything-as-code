# Electronics and Robotics: precision and craft

## Domain criteria
Check pin mapping against datasheets, power and ground return, clearance constraints and connector orientation; measure robot geometry and units, joint axes and motion limits; never guess electrical ratings or certify safety from a schematic.

## Mode-dependent priorities
- Creation: derive constraints and a deliberate design/technical rationale from the brief; establish target checks before implementation.
- Recreation: use authoritative data/assets; normalize relevant scale, view, timebase, fonts or units; do not alter the target just to improve a metric. Document unresolved detail.
- Refinement: baseline existing behavior and export quality; make targeted changes; regress previously passing cases.
- Generative: vary meaningful structure or concept where appropriate, not just cosmetic values; preserve coherent requirements and avoid forced novelty where precision matters. Record seeds if randomness is involved.

## Domain precision challenge
Build two-link URDF with specified joint limits and axis conventions. Specify reference inputs and tolerances first; if not supplied, request or disclose a bounded assumption. Record measurements, not a made-up similarity percentage. Visual judgment needs actual inspection; numerical checks need compatible conditions and appropriate methods.
