# 2026-12-05 Simulations Update

**Full conceptual design, investigation, and thought process: Adam Lee Hatchett (Hampton Roads, Virginia)**  
**ADA40 / Jarvis X-1218 lineage**

Added interactive and phenomenological simulations aligned with pressure differentials inside a container, heat gradients, and nested vortices emerging from those differentials:

- `pressure_gradient_vortex.py` — Time-stepping container model: bottom heat creates temperature gradient → pressure differential → nested vorticity field.
- `nested_vortex_explorer.py` — Console-interactive explorer for sweeping heat input and radius scale, visualizing pressure and nested vortex bands.

These complement the existing `jarvis_x1218_lab.py` thermosyphon/rotor simulation. All models are starting points for further calibration. Coefficients are phenomenological.

Attribution remains solely with Adam Lee Hatchett for the originating concepts.
