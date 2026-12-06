#!/usr/bin/env python3
"""
Buoyancy-Driven Pressure Differential Playground
Interactive parameter lab: vary heat gradient, container aspect ratio,
and fluid properties to explore resulting pressure fields and vortex strength.

Conceptual design: Adam Lee Hatchett (Hampton Roads) / ADA40
Jarvis X-1218 pressure-differential and thermosyphon alignment.
Pure Python interactive console.

Run: python buoyancy_playground.py
"""

import math

def run_case(heat, height, radius, viscosity=0.001):
    print(f"\n--- Case: Heat={heat}W | H={height}m | R={radius}m | μ={viscosity} ---")
    # Simple Rayleigh-like number proxy
    delta_t = heat * 0.1
    ra_proxy = (9.81 * 0.003 * delta_t * height**3) / (viscosity * 1e-6)
    # Pressure differential
    dp = 1000 * delta_t * (height / 2)
    # Vortex strength proxy
    vort_max = math.sqrt(max(0, ra_proxy)) * 0.0001
    print(f"ΔT ≈ {delta_t:.1f} °C")
    print(f"Ra proxy ≈ {ra_proxy:.0e}")
    print(f"ΔP ≈ {dp:.0f} Pa")
    print(f"Max vorticity proxy ≈ {vort_max:.5f}")
    if ra_proxy > 1e6:
        print("→ Strong convection / nested vortices likely")
    elif ra_proxy > 1e4:
        print("→ Moderate convective cells")
    else:
        print("→ Conduction-dominated, weak vortices")

def playground():
    print("=== Buoyancy-Driven Pressure Differential Playground ===")
    print("Adam Lee Hatchett / ADA40 — physicists' playground")
    print("Tune heat, geometry, viscosity → see pressure & vortex response\n")
    while True:
        try:
            cmd = input("\nEnter heat (W), or 'q' to quit [default 120]: ").strip() or "120"
            if cmd.lower() == "q":
                break
            heat = float(cmd)
            height = float(input("Height (m) [1.0]: ") or "1.0")
            radius = float(input("Radius (m) [0.4]: ") or "0.4")
            visc = float(input("Viscosity (Pa·s) [0.001]: ") or "0.001")
            run_case(heat, height, radius, visc)
        except ValueError:
            print("Invalid number.")
        except KeyboardInterrupt:
            break
    print("\nPlayground closed. Attribution: Adam Lee Hatchett — Hampton Roads.")

if __name__ == "__main__":
    playground()
