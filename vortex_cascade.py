#!/usr/bin/env python3
"""
Multi-Scale Nested Vortex Cascade Simulator
Demonstrates how a primary pressure differential inside a container spawns
successive nested vortical scales (cascade) driven by heat gradients.

Conceptual design and investigation: Adam Lee Hatchett (Hampton Roads)
ADA40 / Jarvis X-1218 lineage — pressure-as-primitive playground
Phenomenological model for exploration.

Run: python vortex_cascade.py
"""

import math

def cascade(heat: float = 150.0, scales: int = 4, radius: float = 1.0):
    print(f"=== Multi-Scale Nested Vortex Cascade ===")
    print(f"Adam Lee Hatchett / ADA40 | Heat = {heat} W | Scales = {scales}")
    print("Primary differential → nested vortical cascade\n")
    for s in range(scales):
        scale_factor = 2 ** s
        amp = heat * 0.008 / scale_factor
        print(f"Scale {s+1} (wavelength ~ {radius/scale_factor:.3f} m):")
        for i in range(6):
            r = (i + 0.5) / 6 * (radius / scale_factor)
            vort = amp * math.sin(r * math.pi * (s + 2)) * math.exp(-r * scale_factor)
            bar = "#" * max(1, int(abs(vort) * 400))
            print(f"  r={r:.3f} | vort={vort:+.5f} {bar}")
        print()
    print("Cascade complete. Stronger nesting near heat source (bottom).")
    print("Attribution: Adam Lee Hatchett — Hampton Roads.")

if __name__ == "__main__":
    cascade()
