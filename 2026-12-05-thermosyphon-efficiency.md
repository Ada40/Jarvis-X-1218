# 2026-12-05 Thermosyphon Efficiency Investigation — Timestamped Record

**Full conceptual design, investigation, and thought process: Adam Lee Hatchett (Hampton Roads, Virginia)**  
**ADA40 / Jarvis X-1218 lineage**

## Purpose
Public, dated record of an investigation into published thermosyphon efficiency data and its alignment with the pressure-differential / heat-gradient / nested-vortex models already present in this repository. Intended to establish priority for the novel framing that uses real efficiency bands as calibration targets for the phenomenological playground.

## Key Findings (from published experimental and modeling literature)
- Passive thermosyphon heat recovery commonly achieves 50–98 % thermal efficiency under favorable geometry and flow conditions.
- Longer condenser sections, optimal filling ratios (typically 30–60 %), and shorter adiabatic transport distances improve performance.
- Geometry strongly modulates results: closed-loop (torus-like) and constricted (hourglass) arrangements can enhance local gradients and circulation.
- When the same buoyancy head is converted to shaft power via a turbine, first-law thermal efficiency typically falls to the 3–6 % range for low-grade sources (≈75–85 °C).
- Effective thermal conductivity of well-designed thermosyphons is orders of magnitude above copper; thermal resistance often reaches 0.05–0.1 K/W.

## Novel Framing Claimed for Priority
The use of these measured efficiency bands as explicit calibration targets and validation bounds for the pressure-as-primitive simulations (container heat → differential → nested vortices, geometry variants, buoyancy playground). This framing and the accompanying estimator are original to the continuous line of investigation by Adam Lee Hatchett.

## Accompanying Artifact
- `thermosyphon_efficiency.py` — Simple estimator that maps heat input and geometry to expected recovery bands and recovered power. Runs standalone; intended for playground integration.

## Evidence Trail
This note and the estimator script are committed to the public repository `Ada40/Jarvis-X-1218` on 5 December 2026, continuing the dated sequence that began with the 30 November 2026 technical handoff.

All rights reserved. Commercial use requires formal licensing.  
Attribution remains solely with Adam Lee Hatchett for the originating concepts and this investigation.
