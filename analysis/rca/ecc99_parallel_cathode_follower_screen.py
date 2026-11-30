#!/usr/bin/env python3
"""Quasi-static JJ ECC99 parallel cathode-follower RCA output screen.

Analytical Koren phase-domain calculation; NOT SPICE.
Two ECC99 triode sections are paralleled per channel. Each cathode has
22 ohm ballast to the common output node; the common node returns through
2.8 kOhm to signal reference and drives 10 kOhm through 220 uF.
Both grids are driven in phase and both plates connect to B+.

Omitted: tube/section mismatch, capacitances, grid current, aging, noise,
capacitor ESR/ESL/leakage, wiring/relay parasitics, thermal coupling,
feedback, startup, fault and safety behavior. Coupling capacitor is an
AC short in the 1 kHz nonlinear calculation.
"""
from math import exp, log1p, pi, sqrt
import numpy as np
from scipy.optimize import brentq

MU, EX, KG1, KP, KVB, VCT = 23.21, 1.482, 460.3, 178.32, 300.0, 0.0
BPLUS = 250.0
RK_COMMON = 2_800.0
RBALLAST = 22.0
VG_REF = 96.40993184680397
RLOAD = 10_000.0
COUT = 220e-6
SAMPLES = 8192
STEP = 1e-4


def triode_current(vpk, vgk):
    if vpk <= 0.0:
        return 0.0
    x = KP * (1.0 / MU + (vgk + VCT) / sqrt(KVB + vpk * vpk))
    softplus = max(x, 0.0) + log1p(exp(-abs(x)))
    e1 = vpk / KP * softplus
    return 2.0 * max(e1, 0.0) ** EX / KG1


def dc_current():
    def residual(current):
        output = 2.0 * current * RK_COMMON
        cathode = output + current * RBALLAST
        return triode_current(BPLUS - cathode, VG_REF - cathode) - current
    return brentq(residual, 1e-10, 0.05)


IQ = dc_current()
VOUT_Q = 2.0 * IQ * RK_COMMON
VKQ = VOUT_Q + IQ * RBALLAST
VPKQ = BPLUS - VKQ
VGKQ = VG_REF - VKQ
GM = (
    triode_current(VPKQ, VGKQ + STEP)
    - triode_current(VPKQ, VGKQ - STEP)
) / (2.0 * STEP)
GP = (
    triode_current(VPKQ + STEP, VGKQ)
    - triode_current(VPKQ - STEP, VGKQ)
) / (2.0 * STEP)
G = GM + GP
Z_STAGE = 1.0 / (1.0 / RK_COMMON + 2.0 * G / (1.0 + G * RBALLAST))
XC20 = 1.0 / (2.0 * pi * 20.0 * COUT)
Z20 = sqrt(Z_STAGE * Z_STAGE + XC20 * XC20)
FC = 1.0 / (2.0 * pi * (RLOAD + Z_STAGE) * COUT)


def waveform(grid_peak):
    theta = 2.0 * pi * np.arange(SAMPLES) / SAMPLES
    grid = VG_REF + grid_peak * np.sin(theta)
    output = np.empty(SAMPLES)
    current = np.empty(SAMPLES)
    cathode = np.empty(SAMPLES)
    conductance = 1.0 / RK_COMMON + 1.0 / RLOAD
    for index, vg in enumerate(grid):
        def current_residual(value):
            node = (2.0 * value + VOUT_Q / RLOAD) / conductance
            vk = node + value * RBALLAST
            return triode_current(BPLUS - vk, vg - vk) - value
        ia = brentq(current_residual, 1e-10, 0.20)
        node = (2.0 * ia + VOUT_Q / RLOAD) / conductance
        vk = node + ia * RBALLAST
        output[index] = node - VOUT_Q
        current[index] = ia
        cathode[index] = vk
    return output, grid, cathode, current


def harmonic_rms(signal):
    spectrum = np.fft.rfft(signal) / len(signal)
    return sqrt(2.0) * np.abs(spectrum[1:11])


def evaluate(target_rms):
    grid_peak = brentq(
        lambda value: np.sqrt(np.mean(waveform(value)[0] ** 2))
        - target_rms,
        0.001, 25.0
    )
    output, grid, cathode, current = waveform(grid_peak)
    h = harmonic_rms(output)
    thd = sqrt(float(np.sum(h[1:] ** 2))) / h[0]
    plate_dissipation = (BPLUS - cathode) * current
    return {
        "target_output_Vrms": target_rms,
        "grid_drive_Vrms": grid_peak / sqrt(2.0),
        "output_Vrms": float(np.sqrt(np.mean(output ** 2))),
        "THD_H2_H10_percent": 100.0 * thd,
        "H2_mVrms": float(h[1] * 1e3),
        "Vgk_min_V": float((grid - cathode).min()),
        "Vgk_max_V": float((grid - cathode).max()),
        "cathode_min_V": float(cathode.min()),
        "cathode_max_V": float(cathode.max()),
        "Ia_each_min_mA": float(current.min() * 1e3),
        "Ia_each_max_mA": float(current.max() * 1e3),
        "Pa_each_min_W": float(((BPLUS - cathode) * current).min()),
        "Pa_each_max_W": float(plate_dissipation.max()),
    }


def main():
    print("ANALYTICAL QUASI-STATIC KOREN SCREEN — NOT SPICE")
    print(f"Q: output node={VOUT_Q:.4f} V, cathode each={VKQ:.4f} V, "
          f"Ia each={IQ*1e3:.4f} mA, Vpk={VPKQ:.4f} V, Vgk={VGKQ:.4f} V")
    print(f"Per-triode Pa={VPKQ*IQ:.4f} W; common Rk power={VOUT_Q**2/RK_COMMON:.4f} W")
    print(f"Per-triode gm={GM*1e3:.4f} mA/V, rp={1/GP/1e3:.4f} kOhm")
    print(f"Stage Zout={Z_STAGE:.3f} ohm; Xc@20Hz={XC20:.3f} ohm; "
          f"|Zout|@20Hz={Z20:.3f} ohm; fc={FC:.5f} Hz")
    for level in (1.0, 5.0):
        print(evaluate(level))


if __name__ == "__main__":
    main()
