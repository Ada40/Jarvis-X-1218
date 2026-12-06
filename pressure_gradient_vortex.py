#!/usr/bin/env python3
"""
Pressure Differential Container — Heat Gradient Nested Vortex Simulator
Models pressure differentials inside a closed container driven by heat gradients,
producing nested vortices as emergent structures from the differential field.

Conceptual design and investigation: Adam Lee Hatchett (Hampton Roads)
Associated framework: ADA40 / Jarvis X-1218 lineage
Phenomenological model — not a full CFD solver. For exploration and alignment
with pressure-as-primitive and nested vorticity concepts.

Run: python pressure_gradient_vortex.py
"""

import math
import time
from dataclasses import dataclass
from typing import List

# Container parameters
R_MAX = 0.5          # m radius
H_MAX = 1.0          # m height
N_R = 12
N_Z = 16
DT = 0.02

@dataclass
class Cell:
    r: float
    z: float
    pressure: float = 101325.0
    temp: float = 20.0
    vorticity: float = 0.0
    density: float = 1.2

class Container:
    def __init__(self, bottom_heat_w: float = 100.0, top_cool: float = 15.0):
        self.bottom_heat = bottom_heat_w
        self.top_cool = top_cool
        self.cells: List[List[Cell]] = []
        for i in range(N_R):
            row = []
            for j in range(N_Z):
                r = (i + 0.5) / N_R * R_MAX
                z = (j + 0.5) / N_Z * H_MAX
                row.append(Cell(r=r, z=z))
            self.cells.append(row)
        self.time = 0.0

    def apply_heat_gradient(self):
        """Bottom heat creates vertical temperature gradient → pressure differential."""
        for i in range(N_R):
            for j in range(N_Z):
                cell = self.cells[i][j]
                # Linear gradient + radial variation
                z_frac = cell.z / H_MAX
                heat_effect = self.bottom_heat * (1.0 - z_frac) * 0.05
                cool_effect = self.top_cool * z_frac * 0.02
                cell.temp += (heat_effect - cool_effect) * DT
                cell.temp = max(10.0, min(cell.temp, 80.0))
                # Ideal-gas-ish density response
                cell.density = 1.2 * (293.0 / (cell.temp + 273.0))

    def compute_pressure(self):
        """Hydrostatic + thermal expansion pressure field."""
        for i in range(N_R):
            for j in range(N_Z):
                cell = self.cells[i][j]
                # Base hydrostatic
                p_hydro = 101325.0 + cell.density * 9.81 * (H_MAX - cell.z)
                # Thermal pressure contribution
                p_thermal = 1000.0 * (cell.temp - 20.0)
                cell.pressure = p_hydro + p_thermal

    def compute_vortices(self):
        """Nested vortices emerge from radial and vertical pressure gradients."""
        for i in range(1, N_R - 1):
            for j in range(1, N_Z - 1):
                cell = self.cells[i][j]
                # Finite difference gradients
                dp_dr = (self.cells[i+1][j].pressure - self.cells[i-1][j].pressure) / (2 * R_MAX / N_R)
                dp_dz = (self.cells[i][j+1].pressure - self.cells[i][j-1].pressure) / (2 * H_MAX / N_Z)
                # Vorticity ~ cross product of gradients (simplified 2D)
                cell.vorticity = (dp_dr * 0.001 - dp_dz * 0.0005) * (1.0 + 0.2 * math.sin(self.time * 0.5))
                # Nesting: stronger near bottom heat source
                if cell.z < 0.3:
                    cell.vorticity *= 1.8

    def step(self):
        self.apply_heat_gradient()
        self.compute_pressure()
        self.compute_vortices()
        self.time += DT

    def report(self) -> dict:
        max_vort = max(abs(c.vorticity) for row in self.cells for c in row)
        avg_temp = sum(c.temp for row in self.cells for c in row) / (N_R * N_Z)
        delta_p = max(c.pressure for row in self.cells for c in row) - min(c.pressure for row in self.cells for c in row)
        return {
            "t": round(self.time, 2),
            "avg_temp_c": round(avg_temp, 1),
            "delta_p_pa": round(delta_p, 0),
            "max_vorticity": round(max_vort, 4),
            "bottom_heat_w": self.bottom_heat,
        }

def run_interactive(duration: float = 15.0):
    print("=== Pressure Differential Container — Nested Vortex Simulator ===")
    print("Adam Lee Hatchett / ADA40 — heat gradients → pressure differentials → nested vortices")
    print("Container: closed cylinder | Bottom heat drives the system\n")

    cont = Container(bottom_heat_w=120.0)
    t = 0.0
    while t < duration:
        cont.step()
        if int(t * 5) % 10 == 0:
            r = cont.report()
            print(f"t={r['t']:5.1f}s | Avg T={r['avg_temp_c']:4.1f}°C | ΔP={r['delta_p_pa']:6.0f} Pa | "
                  f"Max Vort={r['max_vorticity']:.4f} | Heat={r['bottom_heat_w']} W")
        t += DT
        time.sleep(0.02)

    print("\nFinal state:")
    print(cont.report())
    print("\nNested vortices form where pressure gradients are strongest (bottom heat zone).")
    print("This is a phenomenological model aligned with pressure-as-primitive concepts.")

if __name__ == "__main__":
    run_interactive()
