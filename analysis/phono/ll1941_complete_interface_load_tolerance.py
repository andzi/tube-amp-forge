#!/usr/bin/env python3
"""Deterministic resistor-tolerance screen for the complete LL1941/MM input load.

Includes the 1 MOhm grid return behind 2.2 uF, 50 pF fixed shunt,
31.24 pF E88CC input capacitance, and LL1941 winding DCR.
This is a 1 kHz small-signal load calculation, not transformer response,
noise, overload, or hardware validation.
"""
from math import pi

F_HZ = 1000.0
GRID_OHM = 1.0e6
COUPLING_F = 2.2e-6
FIXED_CAP_F = 50e-12
MILLER_CAP_F = 31.24e-12

CASES = {
    "1:16 / 40 ohm": {"n": 16, "rp": 1.6, "rs": 210.0,
                      "resistors": (47e3, 12.1e3), "target": 40.0},
    "1:16 / 100 ohm": {"n": 16, "rp": 1.6, "rs": 210.0,
                       "resistors": (47e3, 56.6e3), "target": 100.0},
    "1:16 / 500 ohm": {"n": 16, "rp": 1.6, "rs": 210.0,
                       "resistors": (147e3,), "target": 500.0},
    "1:32 / 40 ohm": {"n": 32, "rp": 0.4, "rs": 210.0,
                      "resistors": (47e3, 402e3), "target": 40.0},
    "1:32 / 100 ohm": {"n": 32, "rp": 0.4, "rs": 210.0,
                       "resistors": (115e3,), "target": 100.0},
    "1:32 / 500 ohm": {"n": 32, "rp": 0.4, "rs": 210.0,
                       "resistors": (1.24e6,), "target": 500.0},
}


def secondary_load_impedance(resistors, tolerance=0.0):
    """Complex secondary load with all external resistors at one tolerance corner."""
    w = 2.0 * pi * F_HZ
    s = 1j * w
    y_resistors = sum(1.0 / (r * (1.0 + tolerance)) for r in resistors)
    y_fixed = s * FIXED_CAP_F
    z_grid = 1.0 / (1.0 / GRID_OHM + s * MILLER_CAP_F)
    z_grid_branch = 1.0 / (s * COUPLING_F) + z_grid
    return 1.0 / (y_resistors + y_fixed + 1.0 / z_grid_branch)


def cartridge_impedance(case, tolerance=0.0):
    z_secondary = secondary_load_impedance(case["resistors"], tolerance)
    return case["rp"] + (case["rs"] + z_secondary) / case["n"]**2


def main():
    print("LL1941 complete MM-interface secondary-load tolerance screen")
    print(f"Frequency: {F_HZ:.0f} Hz; external load resistors at common tolerance corner")
    print("Fixed network: 1 MOhm || 31.24 pF behind 2.2 uF; 50 pF secondary shunt")
    for name, case in CASES.items():
        z_nom = cartridge_impedance(case, 0.0)
        z_low = cartridge_impedance(case, -0.01)
        z_high = cartridge_impedance(case, +0.01)
        z_low5 = cartridge_impedance(case, -0.05)
        z_high5 = cartridge_impedance(case, +0.05)
        print(f"\n{name}: target={case['target']:.0f} ohm")
        print(f"  nominal Z: {z_nom.real:.3f}{z_nom.imag:+.3f}j ohm; |Z|={abs(z_nom):.3f} ohm")
        print(f"  real(Z), ±1%: {z_low.real:.3f}–{z_high.real:.3f} ohm")
        print(f"  real(Z), ±5%: {z_low5.real:.3f}–{z_high5.real:.3f} ohm")
        assert z_low.real < z_nom.real < z_high.real
        assert z_low5.real < z_nom.real < z_high5.real


if __name__ == "__main__":
    main()
