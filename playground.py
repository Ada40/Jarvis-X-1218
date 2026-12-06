#!/usr/bin/env python3
"""
Physicists' Playground — Unified Menu
Single entry point that runs the pressure-differential / heat-gradient /
nested-vortex family of simulations.

Conceptual design, investigation, and thought process:
Adam Lee Hatchett (Hampton Roads, Virginia) — ADA40 / Jarvis X-1218

Run: python playground.py
"""

import subprocess
import sys

SCRIPTS = {
    "1": ("pressure_gradient_vortex.py", "Time-stepping container heat → pressure → nested vortices"),
    "2": ("nested_vortex_explorer.py", "Interactive heat & radius sweep with vortex bands"),
    "3": ("vortex_cascade.py", "Multi-scale nested vortex cascade"),
    "4": ("buoyancy_playground.py", "Interactive buoyancy / Ra-proxy playground"),
    "5": ("lattice_pressure_field.py", "2D lattice ASCII pressure field evolution"),
    "6": ("geometry_variants.py", "Cylinder / torus / hourglass / diamond-lattice geometries"),
    "7": ("jarvis_x1218_lab.py", "Original Jarvis X-1218 thermosyphon / rotor lab"),
}

def menu():
    print("╔═══════════════════════════════════════════════════════╗")
    print("║   Physicists' Playground — Pressure Differential Lab     ║")
    print("║   Adam Lee Hatchett / ADA40 / Jarvis X-1218              ║")
    print("╚═══════════════════════════════════════════════════════╝")
    print("\nChoose a simulation:")
    for k, (_, desc) in SCRIPTS.items():
        print(f"  {k}. {desc}")
    print("  q. Quit")
    return input("\nSelection: ").strip()

def main():
    while True:
        choice = menu()
        if choice.lower() in ("q", "quit", "exit"):
            print("Playground closed. Attribution remains with Adam Lee Hatchett.")
            break
        if choice in SCRIPTS:
            script, _ = SCRIPTS[choice]
            print(f"\nLaunching {script} ...\n")
            try:
                subprocess.run([sys.executable, script], check=False)
            except FileNotFoundError:
                print(f"Script {script} not found in current directory.")
            input("\nPress Enter to return to menu...")
        else:
            print("Invalid selection.")

if __name__ == "__main__":
    main()
