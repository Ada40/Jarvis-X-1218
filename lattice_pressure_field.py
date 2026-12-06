#!/usr/bin/env python3
"""
2D Lattice Pressure Field Evolution
Simple lattice model of pressure differentials and emerging vortical pairs
inside a container under a heat gradient. ASCII visualization.

Conceptual design and investigation: Adam Lee Hatchett (Hampton Roads)
ADA40 / Jarvis X-1218 — pressure gradients as primitive
Phenomenological playground model.

Run: python lattice_pressure_field.py
"""

import random

SIZE = 12

def init_field(heat: float):
    field = [[0.0 for _ in range(SIZE)] for _ in range(SIZE)]
    for i in range(SIZE):
        for j in range(SIZE):
            # Bottom heat bias
            field[i][j] = heat * 0.5 * (1 - j / SIZE) + random.uniform(-2, 2)
    return field

def evolve(field, steps=20):
    for _ in range(steps):
        new = [row[:] for row in field]
        for i in range(1, SIZE-1):
            for j in range(1, SIZE-1):
                # Diffusion + gradient-driven advection proxy
                lap = (field[i+1][j] + field[i-1][j] + field[i][j+1] + field[i][j-1] - 4*field[i][j])
                new[i][j] += 0.1 * lap
                # Vortical pair tendency
                new[i][j] += 0.02 * (field[i][j+1] - field[i][j-1])
        field = new
    return field

def ascii_plot(field, title):
    print(f"\n{title}")
    for row in field:
        line = ""
        for v in row:
            if v > 30:
                line += "█"
            elif v > 15:
                line += "▓"
            elif v > 5:
                line += "▒"
            elif v > 0:
                line += "░"
            else:
                line += "·"
        print(line)

def main():
    print("=== 2D Lattice Pressure Field Evolution ===")
    print("Adam Lee Hatchett / ADA40")
    heat = 80.0
    field = init_field(heat)
    ascii_plot(field, f"Initial field (heat={heat} W)")
    field = evolve(field, steps=30)
    ascii_plot(field, "After evolution — pressure differentials & vortical pairs")
    print("\nLattice playground complete.")
    print("Attribution: Adam Lee Hatchett — Hampton Roads.")

if __name__ == "__main__":
    main()
