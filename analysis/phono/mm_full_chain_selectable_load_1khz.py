#!/usr/bin/env python3
"""Corrected E96-load 1 kHz full-chain MM/SUT headroom screen.

Uses the project's phase-resolved four-triode Koren solver and the corrected
LL1941 complete-MM-interface E96 secondary loads. This is quasi-static,
single-frequency analysis, not SPICE or physical validation.
"""
from math import pi
from mm_full_chain_1khz_screen import evaluate, PHASE_COUNTS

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
GRID_OHM, COUPLING_F = 1e6, 2.2e-6
FIXED_CAP_F, MILLER_CAP_F = 50e-12, 31.24e-12
STRESS = 5.0


def parallel(a, b):
    return 1.0 / (1.0 / a + 1.0 / b)


def external_load(r_added, r_mm):
    return r_added if r_mm is None else parallel(r_added, r_mm)


def secondary_impedance(f, rext):
    w = 2.0 * pi * f
    zg = 1.0 / (1.0 / GRID_OHM + 1j * w * MILLER_CAP_F)
    zb = 1.0 / (1j * w * COUPLING_F) + zg
    return 1.0 / (1.0 / rext + 1j * w * FIXED_CAP_F + 1.0 / zb)


def sut_grid_signal(cartridge, ratio, rext, f=1000.0):
    c, t = CARTRIDGES[cartridge], TRANSFORMERS[ratio]
    rth = ratio**2 * (c["source_ohm"] + t["primary_dcr_ohm"]) + t["secondary_dcr_ohm"]
    voc = ratio * c["output_v"]
    w = 2.0 * pi * f
    yc = 1j * w * COUPLING_F
    yaa = 1.0 / rth + 1.0 / rext + 1j * w * FIXED_CAP_F + yc
    ygg = yc + 1.0 / GRID_OHM + 1j * w * MILLER_CAP_F
    hgrid = yc / ((yaa * ygg - yc * yc) * rth)
    zsec = secondary_impedance(f, rext)
    zcart = t["primary_dcr_ohm"] + (
        t["secondary_dcr_ohm"] + zsec
    ) / ratio**2
    return abs(voc * hgrid), zcart


def main():
    print("1 kHz four-triode Koren quasi-static screen; 5x cartridge reference")
    print("Cartridge, ratio, load, Q1_grid_1x_mV, Zcart_ohm, "
          "Q3_Vgk_max_V, Q4_Vgk_max_V, Q4_Vgk_min_V, "
          "Q4_Imax_mA, Q4_Pdmax_W, Q4_Rkmax_W, "
          "phono_output_Vrms, phono_H2-H10_THD_percent")
    for cartridge in CARTRIDGES:
        for ratio, load_rows in LOADS.items():
            for target, added, mm in load_rows:
                if cartridge == "DL-103" and target == 40:
                    continue
                rext = external_load(added, mm)
                grid_v, zcart = sut_grid_signal(cartridge, ratio, rext)
                q = evaluate(STRESS * grid_v, PHASE_COUNTS[1])
                print(
                    f"{cartridge}, 1:{ratio}, {target}, {grid_v*1e3:.6f}, "
                    f"{zcart.real:.6f}{zcart.imag:+.6f}j, "
                    f"{q['post_gain_Vgk_max_V']:.6f}, "
                    f"{q['final_Vgk_max_V']:.6f}, {q['final_Vgk_min_V']:.6f}, "
                    f"{q['final_current_max_mA']:.6f}, "
                    f"{q['final_plate_dissipation_max_W']:.6f}, "
                    f"{q['final_cathode_resistor_power_max_W']:.6f}, "
                    f"{q['phono_output_V_RMS']:.6f}, "
                    f"{q['phono_output_THD_percent']:.6f}"
                )


if __name__ == "__main__":
    main()
