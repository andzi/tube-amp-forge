#!/usr/bin/env python3
"""Reproduce ECC99 Q4 grid-return loading, gain and resistor-noise trade-offs.

This is a 1 kHz analytical small-signal screen plus a 200 Hz-20 kHz
thermal-noise integration. It is not SPICE or a tube-curve validation.
"""
from math import atan, log10, pi, sqrt
import numpy as np

# Q3 ECC83S post-RIAA stage
RA3_OHM = 180e3
RP3_OHM = 68.7e3
C_Q3_COUPLING_F = 22e-6
Q3_GAIN_AT_1M_VV = 67.1094

# Q4 ECC99 parallel follower, Koren-model candidate point
MU, EX, KG1, KP, KVB, VCT = 23.21, 1.482, 460.3, 178.32, 300.0, 0.0
BPLUS_V = 250.0
GRID_REF_V = 80.0
VGK_Q_V = -7.5
R_BALLAST_OHM = 22.0
R_K_COMMON_OHM = 34.9542926775e3
C_GK_F = 5.8e-12
C_GA_F = 5.1e-12
C_OUTPUT_F = 22e-6
R_OUTPUT_OHM = 100e3
N_SECTIONS = 2

# Reference chain levels and gain allocation
Q4_GRID_AT_1M_VRMS = 4.600623691  # 5x Quintet Red / LL1941 1:16
BASE_NET_GAIN_DB = 41.412        # old 1 MOhm Q3 load / ECC83S Q4 baseline
Q4_GAIN_OLD_VV = 0.97310
MM_SOURCE_VRMS = 5.5e-3
LINE_GAIN_DB = 10.0

# Noise integration
K_B = 1.380649e-23
TEMP_K = 293.15
F_MIN_HZ, F_MAX_HZ, N_FREQ = 200.0, 20_000.0, 100_001
GRID_RESISTOR_OPTIONS_OHM = (200e3, 330e3, 470e3, 1e6)


def parallel(*values):
    return 1.0 / sum(1.0 / value for value in values)


def softplus(x):
    return max(x, 0.0) + np.log1p(np.exp(-abs(x)))


def triode_current(vpk, vgk):
    if vpk <= 0.0:
        return 0.0
    e1 = vpk / KP * softplus(
        KP * (1.0 / MU + (vgk + VCT) / np.sqrt(KVB + vpk * vpk))
    )
    return 2.0 * max(e1, 0.0) ** EX / KG1


def q4_small_signal(f_hz, gm, rp):
    s = 1j * 2.0 * pi * f_hz
    g = gm + 1.0 / rp
    z_load = 1.0 / (s * C_OUTPUT_F) + R_OUTPUT_OHM
    y_load = 1.0 / z_load
    return (
        N_SECTIONS * gm / (1.0 + g * R_BALLAST_OHM)
    ) / (
        N_SECTIONS * g / (1.0 + g * R_BALLAST_OHM)
        + 1.0 / R_K_COMMON_OHM + y_load
    )


def q4_model_parameters():
    vpk = BPLUS_V - (GRID_REF_V - VGK_Q_V)
    h = 1e-3
    ia = triode_current(vpk, VGK_Q_V)
    gm = (
        triode_current(vpk, VGK_Q_V + h)
        - triode_current(vpk, VGK_Q_V - h)
    ) / (2.0 * h)
    gp = (
        triode_current(vpk + h, VGK_Q_V)
        - triode_current(vpk - h, VGK_Q_V)
    ) / (2.0 * h)
    return ia, gm, 1.0 / gp


def main():
    q3_source_ohm = parallel(RA3_OHM, RP3_OHM)
    old_q3_load = parallel(RA3_OHM, RP3_OHM, 1e6)
    freqs = np.geomspace(F_MIN_HZ, F_MAX_HZ, N_FREQ)
    ia_q, gm_q4, rp_q4 = q4_model_parameters()
    q4_gains = np.array([q4_small_signal(f, gm_q4, rp_q4) for f in freqs])
    av_q4_1k = abs(q4_small_signal(1000.0, gm_q4, rp_q4))
    c_grid = C_GA_F + C_GK_F * (1.0 - av_q4_1k)

    print(f"Q3 source resistance: {q3_source_ohm / 1e3:.3f} kOhm")
    print(f"Q4 Koren point: Ia={ia_q * 1e3:.5f} mA/section, "
          f"gm={gm_q4 * 1e3:.5f} mS, rp={rp_q4 / 1e3:.3f} kOhm")
    print(f"Q4 Av at 1 kHz: {av_q4_1k:.6f}; Cgrid={c_grid * 1e12:.4f} pF")
    print("Rgrid  Q3 gain  Q4 grid  Q4 max Vgk  MM system out  "
          "Line gain for 2V  Rgrid noise  Tau")
    for r_grid in GRID_RESISTOR_OPTIONS_OHM:
        q3_load = parallel(RA3_OHM, RP3_OHM, r_grid)
        q3_gain = Q3_GAIN_AT_1M_VV * q3_load / old_q3_load
        gain_ratio = q3_gain / Q3_GAIN_AT_1M_VV
        q4_grid = Q4_GRID_AT_1M_VRMS * gain_ratio
        q4_vgk_max = VGK_Q_V + sqrt(2.0) * q4_grid

        net_gain_db = (
            BASE_NET_GAIN_DB
            + 20.0 * log10(gain_ratio)
            + 20.0 * log10(av_q4_1k / Q4_GAIN_OLD_VV)
        )
        phono_out = MM_SOURCE_VRMS * 10.0 ** (net_gain_db / 20.0)
        system_out = phono_out * 10.0 ** (LINE_GAIN_DB / 20.0)
        line_gain_for_2v = 20.0 * log10(2.0 / phono_out)

        z_source = q3_source_ohm + 1.0 / (1j * 2.0 * pi * freqs * C_Q3_COUPLING_F)
        y_node = 1.0 / r_grid + 1.0 / z_source + 1j * 2.0 * pi * freqs * c_grid
        z_node = 1.0 / y_node
        current_noise_psd = 4.0 * K_B * TEMP_K / r_grid
        output_noise_psd = current_noise_psd * np.abs(z_node * q4_gains) ** 2
        output_noise = np.sqrt(np.trapezoid(output_noise_psd, freqs))

        r_parallel = parallel(q3_source_ohm, r_grid)
        loaded_pole = 1.0 / (2.0 * pi * r_parallel * c_grid)
        tau = (q3_source_ohm + r_grid) * C_Q3_COUPLING_F
        print(
            f"{r_grid/1e3:5.0f}k  {q3_gain:7.3f}  {q4_grid:7.3f}  "
            f"{q4_vgk_max:+10.3f}  {system_out:13.3f}  "
            f"{line_gain_for_2v:16.3f} dB  {output_noise*1e6:10.3f} uV  "
            f"{tau:6.2f} s"
        )
        print(
            f"       loaded pole={loaded_pole/1e3:.1f} kHz; "
            f"20 kHz pole attenuation="
            f"{-10.0*log10(1.0+(20e3/loaded_pole)**2):.5f} dB"
        )


if __name__ == "__main__":
    main()
