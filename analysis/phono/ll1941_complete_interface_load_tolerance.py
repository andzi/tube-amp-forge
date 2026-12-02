#!/usr/bin/env python3
"""Deterministic resistor-tolerance screen for the complete LL1941/MM input load.

Includes the 1 MOhm grid return behind 2.2 uF, 50 pF fixed shunt,
31.24 pF E88CC input capacitance, and LL1941 winding DCR.
This is a 1 kHz small-signal load calculation, not transformer response,
noise, overload, or hardware validation.
"""
from math import pi
import numpy as np

F_HZ = 1000.0
COPPER_ALPHA_PER_C = 0.00393
DCR_TOLERANCE_ASSUMPTION = 0.10
DCR_REFERENCE_TEMP_C = 20.0
GRID_OHM = 1.0e6
COUPLING_F = 2.2e-6
FIXED_CAP_F = 50e-12
MILLER_CAP_F = 31.24e-12

CASES = {
    "1:16 / 40 ohm": {"n": 16, "rp": 1.6, "rs": 210.0,
                      "resistors": (49.3e3, 12.1e3), "target": 40.0},
    "1:16 / 100 ohm": {"n": 16, "rp": 1.6, "rs": 210.0,
                       "resistors": (49.3e3, 59e3), "target": 100.0},
    "1:16 / 500 ohm": {"n": 16, "rp": 1.6, "rs": 210.0,
                       "resistors": (147e3,), "target": 500.0},
    "1:32 / 40 ohm": {"n": 32, "rp": 0.4, "rs": 210.0,
                      "resistors": (49.3e3, 287e3), "target": 40.0},
    "1:32 / 100 ohm": {"n": 32, "rp": 0.4, "rs": 210.0,
                       "resistors": (116e3,), "target": 100.0},
    "1:32 / 500 ohm": {"n": 32, "rp": 0.4, "rs": 210.0,
                       "resistors": (1.24e6,), "target": 500.0},
}


def secondary_load_impedance(resistors, tolerance=0.0, frequency_hz=F_HZ,
                             switched_contact_ohm=0.0):
    """Complex secondary load; first branch is fixed MM load when two are listed."""
    w = 2.0 * pi * frequency_hz
    s = 1j * w
    if len(resistors) == 2:
        y_resistors = (
            1.0 / (resistors[0] * (1.0 + tolerance))
            + 1.0 / (resistors[1] * (1.0 + tolerance) + switched_contact_ohm)
        )
    else:
        y_resistors = 1.0 / (
            resistors[0] * (1.0 + tolerance) + switched_contact_ohm
        )
    y_fixed = s * FIXED_CAP_F
    z_grid = 1.0 / (1.0 / GRID_OHM + s * MILLER_CAP_F)
    z_grid_branch = 1.0 / (s * COUPLING_F) + z_grid
    return 1.0 / (y_resistors + y_fixed + 1.0 / z_grid_branch)


def cartridge_impedance(case, tolerance=0.0, frequency_hz=F_HZ,
                        winding_temp_c=DCR_REFERENCE_TEMP_C,
                        dcr_tolerance=0.0, switched_contact_ohm=0.0,
                        primary_contact_ohm=0.0):
    z_secondary = secondary_load_impedance(
        case["resistors"], tolerance, frequency_hz, switched_contact_ohm
    )
    copper_scale = 1.0 + COPPER_ALPHA_PER_C * (
        winding_temp_c - DCR_REFERENCE_TEMP_C
    )
    dcr_scale = copper_scale * (1.0 + dcr_tolerance)
    rp = case["rp"] * dcr_scale
    rs = case["rs"] * dcr_scale
    return rp + primary_contact_ohm + (rs + z_secondary) / case["n"]**2


def first_frequency_below_100(case, tolerance, winding_temp_c, dcr_tolerance):
    frequencies = np.geomspace(20.0, 20_000.0, 20_001)
    for frequency in frequencies:
        z = cartridge_impedance(
            case, tolerance, frequency, winding_temp_c, dcr_tolerance
        )
        if abs(z) < 100.0:
            return float(frequency)
    return None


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

    print("\nDCR / copper-temperature sensitivity (assumptions, not datasheet tolerances)")
    print("Assumed DCR ±10% at 20 C; copper alpha=0.00393/K; winding temperature 0..60 C")
    print("Minimum-load corner: external resistors -1%, DCR -10%, winding 0 C")
    print("name, Zcart_1k_worstlow_ohm, Zcart_20k_worstlow_ohm, "
          "|Zcart_20k|_ohm, first_frequency_|Z|_below_100ohm_Hz")
    for name, case in CASES.items():
        z1 = cartridge_impedance(case, -0.01, 1000.0, 0.0, -0.10)
        z20 = cartridge_impedance(case, -0.01, 20_000.0, 0.0, -0.10)
        crossing = first_frequency_below_100(case, 0.0, 20.0, 0.0)
        z_contact = cartridge_impedance(
            case, 0.0, 1000.0, 20.0, 0.0, 1.0, 0.0
        )
        print(f"{name}, {z1.real:.3f}{z1.imag:+.3f}j, "
              f"{z20.real:.3f}{z20.imag:+.3f}j, {abs(z20):.3f}, {crossing}, "
              f"1ohm_contact_delta={z_contact.real-cartridge_impedance(case).real:.6f}ohm")

    for ratio, label in ((16, "1:16 / 100 ohm"), (32, "1:32 / 100 ohm")):
        case = CASES[label]
        z1 = cartridge_impedance(case, -0.01, 1000.0, 0.0, -0.10)
        z1_5 = cartridge_impedance(case, -0.05, 1000.0, 0.0, -0.10)
        print(f"{label}: worst low real(Z) at 1 kHz, ±1% resistors={z1.real:.3f} ohm; "
              f"±5% resistors={z1_5.real:.3f} ohm")


if __name__ == "__main__":
    main()
