#!/usr/bin/env python3
"""Explicit input-network cross-check of the 2M Red MM loading model.

Compares the existing single-shunt-capacitance approximation with the actual
candidate input topology: 49.3 kOhm input resistor, 50 pF fixed shunt,
2.2 uF grid coupling capacitor, 1 MOhm grid return and E88CC Miller
capacitance. Cartridge is the existing 1.3 kOhm + 700 mH series R-L model.

The Miller capacitance is a small-signal estimate using fixed |Av|=19.1.
This is not a tube AC simulation or physical measurement.
"""
from math import log10, pi

R_CAR_OHM = 1_300.0
L_CAR_H = 0.700
R_INPUT_OHM = 49_300.0
C_FIXED_F = 50e-12
C_COUPLING_F = 2.2e-6
R_GRID_OHM = 1_000_000.0
AV_MAG = 19.1
JJ_CGK_F = 3.1e-12
JJ_CGA_F = 1.4e-12
KOREN_CGK_F = 3.7e-12
KOREN_CGA_F = 2.3e-12
TOTAL_C_PF = (150.0, 200.0, 250.0, 300.0)
F_MIN_HZ = 20.0
F_MAX_HZ = 20_000.0
POINTS = 100_001


def miller_capacitance(cgk_f, cga_f):
    return cgk_f + cga_f * (1.0 + AV_MAG)


def exact_transfer(f_hz, c_miller_f, c_external_f):
    w = 2.0 * pi * f_hz
    z_coupling = 1.0 / (1j * w * C_COUPLING_F)
    z_grid = 1.0 / (1.0 / R_GRID_OHM + 1j * w * c_miller_f)
    z_grid_branch = z_coupling + z_grid
    y_input = (
        1.0 / R_INPUT_OHM
        + 1j * w * (C_FIXED_F + c_external_f)
        + 1.0 / z_grid_branch
    )
    z_input = 1.0 / y_input
    z_cartridge = R_CAR_OHM + 1j * w * L_CAR_H
    return (z_input / (z_cartridge + z_input)) * (
        z_grid / (z_coupling + z_grid)
    )


def simplified_transfer(f_hz, c_total_f):
    w = 2.0 * pi * f_hz
    z_load = 1.0 / (1.0 / 47_000.0 + 1j * w * c_total_f)
    z_source = R_CAR_OHM + 1j * w * L_CAR_H
    return z_load / (z_source + z_load)


def db(value):
    return 20.0 * log10(abs(value))


def main():
    cases = (
        ("JJ typical capacitances", miller_capacitance(JJ_CGK_F, JJ_CGA_F)),
        ("Koren-model capacitances", miller_capacitance(KOREN_CGK_F, KOREN_CGA_F)),
    )
    frequencies = [
        F_MIN_HZ * (F_MAX_HZ / F_MIN_HZ) ** (i / (POINTS - 1))
        for i in range(POINTS)
    ]
    frequencies.extend((1_000.0, F_MAX_HZ))
    frequencies = sorted(set(frequencies))

    print("Explicit MM input network vs 47 kOhm / total-C approximation")
    print("Fixed |Av|=19.1 for Miller capacitance; linear small-signal network")
    print("basis,total_C_pF,external_C_pF,peak_Hz,peak_dB_vs_1k,"
          "20k_dB_vs_1k,max_abs_model_delta_dB")
    for basis, c_miller in cases:
        c_preamp = C_FIXED_F + c_miller
        for total_pf in TOTAL_C_PF:
            c_total = total_pf * 1e-12
            c_external = c_total - c_preamp
            if c_external < 0:
                raise ValueError("Selected total capacitance is below preamp capacitance")
            exact = [exact_transfer(f, c_miller, c_external) for f in frequencies]
            simple = [simplified_transfer(f, c_total) for f in frequencies]
            i_1k = min(range(len(frequencies)), key=lambda i: abs(frequencies[i] - 1_000.0))
            exact_ref = db(exact[i_1k])
            simple_ref = db(simple[i_1k])
            exact_rel = [db(v) - exact_ref for v in exact]
            simple_rel = [db(v) - simple_ref for v in simple]
            i_peak = max(range(len(frequencies)), key=lambda i: exact_rel[i])
            max_delta = max(abs(a - b) for a, b in zip(exact_rel, simple_rel))
            i_20k = min(range(len(frequencies)), key=lambda i: abs(frequencies[i] - 20_000.0))
            print(
                f"{basis},{total_pf:.0f},{c_external*1e12:.2f},"
                f"{frequencies[i_peak]:.1f},{exact_rel[i_peak]:.6f},"
                f"{exact_rel[i_20k]:.6f},{max_delta:.6f}"
            )


if __name__ == "__main__":
    main()
