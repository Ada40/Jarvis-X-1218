#!/usr/bin/env python3
"""
JARVIS X-1218 Vertical Ferris Wheel & Thermosyphon Optimization Lab
Prototype simulation of 24-channel Venturi rotor with mechanical switching,
hydrostatic columns, Venturi area-ratio effects, bottom-heat thermosyphon buoyancy,
live center-of-mass tracking, and multi-trace telemetry.

Original concept and architecture: Adam Lee Hatchett / ADA40
This is a starting computational model for energy-recovery investigation
(low-grade heat / fluid circulation / rotational dynamics).
Not a validated physical prototype. Coefficients are phenomenological.

Run: python jarvis_x1218_lab.py
"""

import math
import time
from dataclasses import dataclass, field
from typing import List, Dict
import random

# Physical constants / design parameters
NUM_CHANNELS = 24
SECTORS = 3
ARMS_PER_SECTOR = 8
SPACING_DEG = 15.0
R_INNER = 0.15  # m
R_OUTER = 0.45  # m
FLUID_DENSITY = 1200.0  # kg/m³ (ferrofluid-ish or dense working fluid)
G = 9.81  # m/s²
DT = 0.05  # s simulation step

# Channel states
STATE_NEUTRAL = "N"
STATE_RETRIEVING = "R"
STATE_FIRING = "F"

@dataclass
class Channel:
    id: int
    angle_deg: float
    state: str = STATE_NEUTRAL
    fluid_mass: float = 0.05  # kg
    height: float = 0.3  # m (effective column)
    temp: float = 20.0  # °C
    pressure: float = 0.0  # Pa
    flow_rate: float = 0.0  # L/min

@dataclass
class Rotor:
    channels: List[Channel] = field(default_factory=list)
    rpm: float = 0.0
    omega: float = 0.0  # rad/s
    inertia: float = 0.8  # kg·m² base
    angle: float = 0.0  # rad
    chamber_psi: float = 0.0
    radial_flow: float = 0.0  # L/min
    net_torque: float = 0.0
    com_offset: float = 0.0  # m
    heat_input_w: float = 0.0  # bottom heat for thermosyphon

    def __post_init__(self):
        if not self.channels:
            for i in range(NUM_CHANNELS):
                ang = i * SPACING_DEG
                self.channels.append(Channel(id=i+1, angle_deg=ang))

    def update_inertia(self):
        """Variable polar moment from fluid radial position."""
        I = 0.5  # structural base
        for ch in self.channels:
            r = R_INNER + (ch.fluid_mass / 0.1) * (R_OUTER - R_INNER) * 0.5
            I += ch.fluid_mass * r * r
        self.inertia = max(0.3, I)

    def update_com(self):
        """Live center-of-mass tracking (radial)."""
        sum_mx = 0.0
        sum_my = 0.0
        total_m = 0.0
        for ch in self.channels:
            r = R_INNER + 0.1 + ch.fluid_mass * 2.0
            rad = math.radians(ch.angle_deg) + self.angle
            sum_mx += ch.fluid_mass * r * math.cos(rad)
            sum_my += ch.fluid_mass * r * math.sin(rad)
            total_m += ch.fluid_mass
        if total_m > 0:
            self.com_offset = math.hypot(sum_mx, sum_my) / total_m
        else:
            self.com_offset = 0.0

    def hydrostatic_pressure(self, ch: Channel) -> float:
        """1g hydrostatic column + rotational pressure."""
        h_eff = ch.height * (1.0 + 0.3 * math.sin(math.radians(ch.angle_deg) + self.angle))
        p_hydro = FLUID_DENSITY * G * h_eff
        p_rot = 0.5 * FLUID_DENSITY * self.omega**2 * (R_OUTER**2 - R_INNER**2)
        return p_hydro + p_rot * 0.4

    def venturi_flow(self, ch: Channel) -> float:
        """Simple Venturi area-ratio effect on flow."""
        area_ratio = 1.8 if ch.state == STATE_FIRING else 0.6
        delta_p = max(0.0, ch.pressure - 101325.0)
        flow = area_ratio * math.sqrt(2 * delta_p / FLUID_DENSITY) * 0.002  # m³/s scale
        return flow * 60000.0  # L/min

    def thermosyphon_buoyancy(self, ch: Channel) -> float:
        """Bottom-heat driven buoyancy force contribution."""
        if self.heat_input_w < 10:
            return 0.0
        delta_t = (self.heat_input_w / 200.0) * (1.0 if ch.state == STATE_FIRING else 0.3)
        # Ideal gas-ish expansion / density reduction
        buoyancy = FLUID_DENSITY * G * ch.fluid_mass * (delta_t / 300.0) * 0.01
        return buoyancy

    def step(self, heat_w: float = 50.0, target_rpm: float = 80.0):
        self.heat_input_w = heat_w
        self.update_inertia()
        self.update_com()

        total_torque = 0.0
        total_flow = 0.0
        total_p = 0.0

        for ch in self.channels:
            ch.pressure = self.hydrostatic_pressure(ch)
            ch.flow_rate = self.venturi_flow(ch)
            buoyancy = self.thermosyphon_buoyancy(ch)

            # Torque from buoyancy and mass redistribution (simplified)
            arm = R_OUTER * 0.7
            torque_ch = buoyancy * arm * math.sin(math.radians(ch.angle_deg) + self.angle)
            if ch.state == STATE_FIRING:
                torque_ch *= 1.4
            elif ch.state == STATE_RETRIEVING:
                torque_ch *= -0.6
            total_torque += torque_ch
            total_flow += ch.flow_rate
            total_p += ch.pressure

        # Inertia change torque (conservation of angular momentum approx)
        if self.omega > 0.1:
            dI = self.inertia - 0.8
            total_torque -= dI * self.omega * 0.1

        # Drag / friction
        drag = 0.015 * self.omega * self.omega * (1.0 + 0.2 * abs(self.com_offset))
        total_torque -= drag

        # Integrate
        alpha = total_torque / max(self.inertia, 0.1)
        self.omega += alpha * DT
        self.omega = max(0.0, min(self.omega, 50.0))  # cap
        self.rpm = self.omega * 60.0 / (2 * math.pi)
        self.angle += self.omega * DT
        self.angle %= (2 * math.pi)

        self.chamber_psi = (total_p / NUM_CHANNELS - 101325.0) / 6894.76
        self.radial_flow = total_flow / NUM_CHANNELS * 0.3
        self.net_torque = total_torque

        # Simple mechanical switching schedule (9:3:12-ish cycling)
        phase = int((self.angle / (2 * math.pi)) * NUM_CHANNELS) % NUM_CHANNELS
        for i, ch in enumerate(self.channels):
            offset = (i + phase) % NUM_CHANNELS
            if offset < 9:
                ch.state = STATE_FIRING
            elif offset < 12:
                ch.state = STATE_RETRIEVING
            else:
                ch.state = STATE_NEUTRAL

    def telemetry(self) -> Dict:
        states = {STATE_FIRING: 0, STATE_RETRIEVING: 0, STATE_NEUTRAL: 0}
        for ch in self.channels:
            states[ch.state] += 1
        return {
            "rpm": round(self.rpm, 1),
            "chamber_psi": round(self.chamber_psi, 1),
            "radial_flow_lmin": round(self.radial_flow, 1),
            "net_torque_nm": round(self.net_torque, 3),
            "com_offset_m": round(self.com_offset, 4),
            "inertia_kgm2": round(self.inertia, 3),
            "heat_input_w": round(self.heat_input_w, 1),
            "states": states,
            "omega": round(self.omega, 2),
        }

def run_lab(duration_s: float = 30.0, heat_w: float = 80.0):
    print("=== JARVIS X-1218 Vertical Ferris Wheel & Thermosyphon Optimization Lab ===")
    print("Adam Lee Hatchett / ADA40 — starting prototype simulation")
    print(f"Channels: {NUM_CHANNELS} | Heat input: {heat_w} W | DT: {DT}s\n")

    rotor = Rotor()
    # Jumpstart
    rotor.omega = 8.0  # ~76 RPM initial pulse
    t = 0.0
    samples = []

    while t < duration_s:
        rotor.step(heat_w=heat_w)
        telem = rotor.telemetry()
        samples.append(telem)
        if int(t * 2) % 10 == 0:  # print every ~5s
            print(f"t={t:5.1f}s | RPM={telem['rpm']:5.1f} | PSI={telem['chamber_psi']:5.1f} | "
                  f"Flow={telem['radial_flow_lmin']:5.1f} L/min | Torque={telem['net_torque_nm']:+6.3f} | "
                  f"COM={telem['com_offset_m']:.4f}m | States F:{telem['states']['F']} R:{telem['states']['R']} N:{telem['states']['N']}")
        t += DT
        time.sleep(0.01)  # gentle real-time-ish

    print("\n=== Final telemetry ===")
    final = rotor.telemetry()
    for k, v in final.items():
        print(f"  {k}: {v}")
    print("\nSimulation complete. This is a starting model for further calibration against physical measurements.")
    return samples

if __name__ == "__main__":
    run_lab(duration_s=20.0, heat_w=60.0)
