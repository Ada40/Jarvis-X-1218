#!/usr/bin/env python3
"""
Geometry Variants — Pressure Differential Playground
Explores how container geometry (cylinder, torus, hourglass, diamond/lattice)
modifies pressure differentials and nested vortex formation under heat gradients.

Conceptual design and investigation: Adam Lee Hatchett (Hampton Roads)
ADA40 Fractal Harmonic / Unified Pressure framework — Jarvis X-1218 lineage
Phenomenological models for exploration and proof of concept.

Run: python geometry_variants.py
"""

import math

def cylinder(heat: float, h: float = 1.0, r: float = 0.4):
    print(f"Cylinder | H={h} R={r} Heat={heat}W")
    dp = 980 * (heat * 0.08) * h
    vort = math.sqrt(max(0, heat)) * 0.002
    print(f"  Vertical ΔP ≈ {dp:.0f} Pa | Nested vorticity proxy ≈ {vort:.4f}")
    return dp, vort

def torus(heat: float, major: float = 0.6, minor: float = 0.15):
    print(f"Torus | Major={major} Minor={minor} Heat={heat}W")
    # Closed loop favors sustained circulation
    circ = heat * 0.15 * (major / minor)
    print(f"  Circulation strength ≈ {circ:.1f} | Preferential nesting along major radius")
    return circ

def hourglass(heat: float, waist: float = 0.1, ends: float = 0.4):
    print(f"Hourglass | Waist={waist} Ends={ends} Heat={heat}W")
    # Constriction amplifies local gradients
    amp = (ends / waist) * heat * 0.01
    print(f"  Gradient amplification at waist ≈ {amp:.2f}× | Strong nested pair formation")
    return amp

def diamond_lattice(heat: float, steps: int = 6):
    print(f"Diamond / Lattice (P2/FB style) | Steps={steps} Heat={heat}W")
    for s in range(1, steps+1):
        scale = 2 ** (s % 3)
        strength = heat * 0.005 / scale
        print(f"  Lattice step {s}: nested strength ≈ {strength:.4f}")
    print("  Hourglass/diamond refinements concentrate differentials at vertices.")
    return steps

def main():
    print("=== Geometry Variants — Pressure Differential Playground ===")
    print("Adam Lee Hatchett / ADA40 / Jarvis X-1218\n")
    heat = 140.0
    cylinder(heat)
    print()
    torus(heat)
    print()
    hourglass(heat)
    print()
    diamond_lattice(heat)
    print("\nGeometry shapes the differential field and therefore the nesting pattern.")
    print("Attribution: Adam Lee Hatchett — Hampton Roads.")

if __name__ == "__main__":
    main()
