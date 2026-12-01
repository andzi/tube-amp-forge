#!/usr/bin/env python3
"""Reproduce the JJ ECC99 capacitance / Koren subcircuit audit.

First-order cathode-follower Miller capacitance and grid-return RC pole only.
Not a full circuit AC simulation and not a tube-noise model.
"""
from math import atan, log10, pi, sqrt

R_GRID_OHM = 200e3
AV = 0.94
T_K = 293.15
K_B = 1.380649e-23
F1_HZ = 200.0
F2_HZ = 20_000.0

CAPACITANCE_BASES = {
    "JJ typical": (5.8e-12, 5.1e-12),
    "Unmodified Koren subcircuit": (2.3e-12, 2.2e-12),
}


def evaluate(cgk_f, cga_f):
    # Cathode follower: plate is AC ground; Cga is direct, Cgk is bootstrapped.
    c_grid = cga_f + cgk_f * (1.0 - AV)
    fc = 1.0 / (2.0 * pi * R_GRID_OHM * c_grid)
    attenuation_db = -10.0 * log10(1.0 + (F2_HZ / fc) ** 2)
    noise_squared = (
        4.0 * K_B * T_K * R_GRID_OHM * fc
        * (atan(F2_HZ / fc) - atan(F1_HZ / fc))
    )
    return c_grid, fc, attenuation_db, sqrt(noise_squared)


def main():
    print("ECC99 200 kOhm grid-return capacitance audit")
    for label, (cgk, cga) in CAPACITANCE_BASES.items():
        c_grid, fc, att, noise = evaluate(cgk, cga)
        print(
            f"{label}: Cgrid={c_grid * 1e12:.3f} pF, "
            f"fc={fc / 1e3:.1f} kHz, "
            f"20 kHz attenuation={att:.4f} dB, "
            f"200 Hz-20 kHz resistor noise={noise * 1e6:.3f} uV RMS"
        )


if __name__ == "__main__":
    main()
