#!/usr/bin/env python3
"""
Thermosyphon Efficiency Estimator — Pressure Differential Alignment
Simple estimator that maps bottom-heat input and geometry factors to expected
thermal-recovery efficiency bands drawn from published thermosyphon data,
then links them to the pressure-differential / nested-vortex models.

Conceptual design, investigation, and thought process:
Adam Lee Hatchett (Hampton Roads, Virginia)
ADA40 / Jarvis X-1218 lineage
Novel framing: efficiency bands used as calibration targets for the
pressure-as-primitive playground models.

Run: python thermosyphon_efficiency.py
"""

def estimate(heat_w: float, height_m: float = 1.0, geometry: str = "cylinder"):
    """Return efficiency band and notes based on published ranges."""
    # Baseline from experimental literature (heat-recovery focus)
    base_low, base_high = 0.50, 0.85
    # Geometry modifiers (qualitative, aligned with geometry_variants.py)
    mod = {
        "cylinder": 1.00,
        "torus": 1.10,          # closed loop favors sustained circulation
        "hourglass": 1.15,      # constriction amplifies local gradients
        "diamond": 1.05,
        "lattice": 1.05,
    }.get(geometry.lower(), 1.0)
    # Height / transport penalty (longer adiabatic sections raise resistance)
    height_factor = max(0.6, 1.0 - 0.15 * max(0, height_m - 1.0))
    eff_low = min(0.95, base_low * mod * height_factor)
    eff_high = min(0.98, base_high * mod * height_factor)
    recovered = heat_w * (eff_low + eff_high) / 2
    return {
        "geometry": geometry,
        "heat_input_w": heat_w,
        "eff_low": round(eff_low, 2),
        "eff_high": round(eff_high, 2),
        "expected_recovered_w": round(recovered, 1),
        "notes": "Bands drawn from published thermosyphon heat-recovery data (≈50–98 %). "
                 "Power-generation conversion of the same buoyancy head typically falls to 3–6 % thermal efficiency. "
                 "Use as calibration target for pressure-differential models."
    }

def main():
    print("=== Thermosyphon Efficiency Estimator ===")
    print("Adam Lee Hatchett / ADA40 / Jarvis X-1218")
    print("Novel calibration framing for pressure-differential playground\n")
    cases = [
        (120, 1.0, "cylinder"),
        (200, 1.5, "hourglass"),
        (80, 0.8, "torus"),
        (150, 1.2, "diamond"),
    ]
    for heat, h, geo in cases:
        r = estimate(heat, h, geo)
        print(f"{geo.capitalize():10} | {heat:4} W | H={h:.1f} m | "
              f"Eff {r['eff_low']*100:.0f}–{r['eff_high']*100:.0f}% | "
              f"~{r['expected_recovered_w']} W recovered")
    print("\n" + estimate(100)["notes"])
    print("\nAttribution: Adam Lee Hatchett — Hampton Roads.")
    print("Timestamped public record for priority.")

if __name__ == "__main__":
    main()
