#!/usr/bin/env python3
"""Selectable LL1941 E96-load 1 kHz Q1/Q2 overload screen.

Reuses the phase-resolved Koren Q1/Q2 solver in
e88cc_mm_two_stage_headroom.py. The SUT secondary network includes the
external E96 resistor arrangement, 50 pF fixed shunt, 2.2 uF coupling,
1 Mohm grid return and 31.24 pF E88CC input capacitance.

This is a 1 kHz quasi-static analytical screen, not SPICE or measurement.
"""
from math import pi
from e88cc_mm_two_stage_headroom import evaluate, PHASE_COUNTS

CARTRIDGES = {
    "DL-103": {"source_ohm": 40.0, "output_v": 0.3e-3},
    "Quintet Red": {"source_ohm": 7.0, "output_v": 0.5e-3},
}
TRANSFORMERS = {
    16: {"primary_dcr_ohm": 1.6, "secondary_dcr_ohm": 210.0},
    32: {"primary_dcr_ohm": 0.4, "secondary_dcr_ohm": 210.0},
}
LOADS = {
    16: ((40, 12.1e3, 49.3e3), (100, 59e3, 49.3e3), (500, 147e3, None)),
    32: ((40, 287e3, 49.3e3), (100, 116e3, None), (500, 1.24e6, None)),
}
GRID_OHM = 1e6
COUPLING_F = 2.2e-6
FIXED_CAP_F = 50e-12
MILLER_CAP_F = 31.24e-12
STRESS_MULTIPLIER = 5.0


def parallel(a, b):
    return 1.0 / (1.0 / a + 1.0 / b)


def external_load(r_added, r_mm):
    return r_added if r_mm is None else parallel(r_added, r_mm)


def secondary_impedance(frequency_hz, external_ohm):
    w = 2.0 * pi * frequency_hz
    z_grid = 1.0 / (1.0 / GRID_OHM + 1j * w * MILLER_CAP_F)
    z_grid_branch = 1.0 / (1j * w * COUPLING_F) + z_grid
    return 1.0 / (
        1.0 / external_ohm + 1j * w * FIXED_CAP_F + 1.0 / z_grid_branch
    )


def sut_to_grid_signal(cartridge, ratio, external_ohm, frequency_hz=1000.0):
    c = CARTRIDGES[cartridge]
    t = TRANSFORMERS[ratio]
    rth = ratio**2 * (c["source_ohm"] + t["primary_dcr_ohm"]) + t["secondary_dcr_ohm"]
    voc = ratio * c["output_v"]
    w = 2.0 * pi * frequency_hz
    y_c = 1j * w * COUPLING_F
    y_aa = (1.0 / rth + 1.0 / external_ohm
            + 1j * w * FIXED_CAP_F + y_c)
    y_gg = y_c + 1.0 / GRID_OHM + 1j * w * MILLER_CAP_F
    determinant = y_aa * y_gg - y_c * y_c
    h_grid = y_c / (determinant * rth)
    z_sec = secondary_impedance(frequency_hz, external_ohm)
    z_cart = t["primary_dcr_ohm"] + (
        t["secondary_dcr_ohm"] + z_sec
    ) / ratio**2
    return abs(voc * h_grid), z_cart


def main():
    print("1 kHz, phase-resolved Koren Q1/Q2 screen; 5x cartridge reference")
    print("Q1 grid mV is before the 5x stress multiplier.")
    print("Cartridge, ratio, target_ohm, external_ohm, Zcart_ohm, "
          "Q1_grid_mV, Q1_Vgk_max_V, Q2_Vgk_max_V, Q2_Vgk_min_V, "
          "Q2_output_Vrms, Q2_H2-H10_THD_percent")
    for cartridge in CARTRIDGES:
        for ratio, load_rows in LOADS.items():
            for target, added, mm_load in load_rows:
                rext = external_load(added, mm_load)
                grid_v, z_cart = sut_to_grid_signal(cartridge, ratio, rext)
                result = evaluate(
                    STRESS_MULTIPLIER * grid_v, PHASE_COUNTS[1]
                )
                print(
                    f"{cartridge}, 1:{ratio}, {target}, {rext:.6f}, "
                    f"{z_cart.real:.6f}{z_cart.imag:+.6f}j, "
                    f"{grid_v*1e3:.6f}, {result['first_Vgk_max_V']:.6f}, "
                    f"{result['follower_Vgk_max_V']:.6f}, "
                    f"{result['follower_Vgk_min_V']:.6f}, "
                    f"{result['follower_output_V_RMS']:.6f}, "
                    f"{result['follower_output_THd_percent']:.6f}"
                )
                if cartridge == "DL-103" and target == 40:
                    print("  WARNING: sensitivity only; below DL-103 >=100 ohm recommended load.")


if __name__ == "__main__":
    main()
