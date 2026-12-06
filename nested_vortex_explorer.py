#!/usr/bin/env python3
"""
Interactive Nested Vortex & Pressure Field Explorer
Console-driven exploration of how heat gradients and pressure differentials
inside a container generate and nest vortical structures.

Conceptual design: Adam Lee Hatchett (Hampton Roads) / ADA40
Aligns with Jarvis X-1218 pressure-differential and fluid-inertia lineage.
Simple interactive parameter sweeps — no external dependencies.

Run: python nested_vortex_explorer.py
"""

import math

def compute_field(bottom_heat: float, radius_scale: float = 1.0, n: int = 8):
    """Generate a radial pressure and vorticity field."""
    field = []
    for i in range(n):
        r = (i + 0.5) / n * radius_scale
        # Pressure falls with radius under rotation-like differential
        p = 101325 + bottom_heat * 20 * math.exp(-r * 2.5)
        # Nested vorticity peaks in annular bands
        vort = bottom_heat * 0.01 * math.sin(r * math.pi * 3) * math.exp(-r)
        field.append((r, p, vort))
    return field

def print_field(field, title: str):
    print(f"\n--- {title} ---")
    print(" r (m) | Pressure (Pa) | Vorticity")
    for r, p, v in field:
        bar = "#" * int(abs(v) * 200)
        print(f"{r:6.3f} | {p:10.0f} | {v:+.4f} {bar}")

def interactive():
    print("=== Interactive Nested Vortex & Pressure Field Explorer ===")
    print("Adam Lee Hatchett / ADA40")
    print("Heat gradient → pressure differential → nested vortices\n")

    while True:
        try:
            heat = float(input("Bottom heat input (W, 0-500, or q to quit): ") or "100")
            if heat < 0:
                break
            scale = float(input("Container radius scale (0.5-2.0): ") or "1.0")
            field = compute_field(heat, scale)
            print_field(field, f"Heat={heat} W | Scale={scale}")
            # Simple nesting metric
            peaks = sum(1 for _, _, v in field if abs(v) > 0.005)
            print(f"Nested vortex bands detected: {peaks}")
        except ValueError:
            print("Invalid input. Try again.")
        except KeyboardInterrupt:
            break
    print("\nExplorer closed. Attribution: Adam Lee Hatchett — Hampton Roads.")

if __name__ == "__main__":
    interactive()
