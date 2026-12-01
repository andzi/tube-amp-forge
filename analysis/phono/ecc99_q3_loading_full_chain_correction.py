#!/usr/bin/env python3
"""Reproduce the ECC99 Q4 grid-return loading correction at 1 kHz.

Small-signal Q3 loading is derived from the documented Q3 plate resistor,
incremental plate resistance and the proposed Q4 grid-return resistor.
No SPICE simulation or tube-curve validation is performed.
"""
from math import log10, pi, sqrt

RA3_OHM = 180e3
RP3_OHM = 68.7e3
RGRID4_OHM = 200e3
RLOAD_OLD_OHM = 1e6
Q3_GAIN_OLD_VV = 67.1094
Q4_GRID_OLD_VRMS = 4.600623691
Q4_GAIN_OLD_VV = 0.97310
Q4_GAIN_ECC99_VV = 0.9388426341757486
Q4_VGK_Q_V = -7.5
BASE_NET_GAIN_DB = 41.412
MM_SOURCE_MV = 5.5
LINE_GAIN_DB = 10.0
Q_RED_MV = 7.610
Q_RED_1_32_MV = 13.726
DL103_1_16_MV = 3.899093668


def parallel(*values):
    return 1.0 / sum(1.0 / value for value in values)


def main():
    q3_source_ohm = parallel(RA3_OHM, RP3_OHM)
    old_load_ohm = parallel(RA3_OHM, RP3_OHM, RLOAD_OLD_OHM)
    new_load_ohm = parallel(RA3_OHM, RP3_OHM, RGRID4_OHM)
    q3_gain_new = Q3_GAIN_OLD_VV * new_load_ohm / old_load_ohm
    gain_ratio = q3_gain_new / Q3_GAIN_OLD_VV
    q4_grid_new = Q4_GRID_OLD_VRMS * gain_ratio
    q4_peak = sqrt(2.0) * q4_grid_new
    q4_vgk_max = Q4_VGK_Q_V + q4_peak
    q4_output = q4_grid_new * Q4_GAIN_ECC99_VV

    net_gain_db = (
        BASE_NET_GAIN_DB
        + 20.0 * log10(gain_ratio)
        + 20.0 * log10(Q4_GAIN_ECC99_VV / Q4_GAIN_OLD_VV)
    )
    phono_out = MM_SOURCE_MV * 1e-3 * 10.0 ** (net_gain_db / 20.0)
    system_out = phono_out * 10.0 ** (LINE_GAIN_DB / 20.0)
    required_line_gain_db = 20.0 * log10(2.0 / phono_out)

    q4_grid_1_32 = q4_grid_new * Q_RED_1_32_MV / Q_RED_MV
    q4_vgk_1_32_max = Q4_VGK_Q_V + sqrt(2.0) * q4_grid_1_32
    q4_grid_dl103_5x = q4_grid_new * (5.0 * DL103_1_16_MV) / (5.0 * Q_RED_MV)

    r_parallel = parallel(q3_source_ohm, RGRID4_OHM)
    c_grid_f = 5.1e-12 + 5.8e-12 * (1.0 - Q4_GAIN_ECC99_VV)
    f_pole_hz = 1.0 / (2.0 * pi * r_parallel * c_grid_f)
    attenuation_20k_db = -10.0 * log10(1.0 + (20e3 / f_pole_hz) ** 2)

    print(f"Q3 source resistance: {q3_source_ohm / 1e3:.3f} kOhm")
    print(f"Q3 effective load, old 1 MOhm: {old_load_ohm / 1e3:.3f} kOhm")
    print(f"Q3 effective load, new 200 kOhm: {new_load_ohm / 1e3:.3f} kOhm")
    print(f"Q3 loaded gain: {Q3_GAIN_OLD_VV:.4f} -> {q3_gain_new:.4f} V/V")
    print(f"Q4 grid drive, 5x Quintet Red / LL1941 1:16: {q4_grid_new:.4f} V RMS")
    print(f"Q4 peak Vgk: {q4_vgk_max:+.4f} V")
    print(f"Q4 small-signal output: {q4_output:.4f} V RMS")
    print(f"Q4 1:32 / 5x peak Vgk: {q4_vgk_1_32_max:+.4f} V")
    print(f"Q4 DL-103 / 1:16 / 5x grid drive: {q4_grid_dl103_5x:.4f} V RMS")
    print(f"Corrected net MM gain: {net_gain_db:.4f} dB")
    print(f"2M Red phono output: {phono_out:.4f} V RMS")
    print(f"System output with +10 dB line gain: {system_out:.4f} V RMS")
    print(f"Line gain required for 2.00 V system output: {required_line_gain_db:.4f} dB")
    print(f"Q4 input capacitance estimate: {c_grid_f * 1e12:.3f} pF")
    print(f"Loaded Q4 grid-node pole: {f_pole_hz / 1e3:.1f} kHz")
    print(f"Loaded pole attenuation at 20 kHz: {attenuation_20k_db:.5f} dB")


if __name__ == "__main__":
    main()
