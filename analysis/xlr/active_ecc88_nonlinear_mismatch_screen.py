#!/usr/bin/env python3
"""Illustrative nonlinear mismatch screen for the active ECC88 XLR chain.

This is an analytical quasi-static Koren-model calculation, not SPICE.
The +/-5% KG1 cases are arbitrary model-parameter sensitivity cases, not
manufacturer tube-spread limits or measured tube matching data.

Dependencies: Python 3, NumPy, SciPy.
"""
from math import exp, log, sqrt, pi
import numpy as np
from scipy.optimize import brentq

BASE_MODEL = dict(mu=35.56, ex=1.134, kg1=196.7, kp=278.19,
                  kvb=300.0, vct=0.0)
BPLUS = 180.0
TAIL = 16.2272e-3
RA_NOM = 10_000.0
RK_NOM = 10_000.0
RLOAD_ODD = 4_975.0
TARGET_VDIFF = 5.0


def softplus(x):
    return max(x, 0.0) + log(1.0 + exp(-abs(x)))


def triode_current(vpk, vgk, model):
    if vpk <= 0.0:
        return 0.0
    e1 = (vpk / model["kp"]) * softplus(
        model["kp"] * (
            1.0 / model["mu"]
            + (vgk + model["vct"]) / sqrt(model["kvb"] + vpk * vpk)
        )
    )
    return 2.0 * max(e1, 0.0) ** model["ex"] / model["kg1"]


def stage_current(vg, vk, model, ra):
    return brentq(
        lambda current: triode_current(BPLUS - current * ra - vk,
                                       vg - vk, model) - current,
        1e-10, 0.03
    )


def differential_pair(vdiff, model1, model2, ra1, ra2):
    vg1, vg2 = 0.5 * vdiff, -0.5 * vdiff
    vk = brentq(
        lambda cathode: (
            stage_current(vg1, cathode, model1, ra1)
            + stage_current(vg2, cathode, model2, ra2) - TAIL
        ),
        0.0, 4.0
    )
    i1 = stage_current(vg1, vk, model1, ra1)
    i2 = stage_current(vg2, vk, model2, ra2)
    return BPLUS - i1 * ra1, BPLUS - i2 * ra2, vk, i1, i2


def follower_dc(grid, model, rk):
    return brentq(
        lambda cathode: (
            triode_current(BPLUS - cathode, grid - cathode, model)
            - cathode / rk
        ),
        0.0, 170.0
    )


def follower_loaded(grid, cathode_dc, model, rk):
    return brentq(
        lambda cathode: (
            triode_current(BPLUS - cathode, grid - cathode, model)
            - cathode / rk
            - (cathode - cathode_dc) / RLOAD_ODD
        ),
        70.0, 130.0
    )


def make_waveforms(input_peak, samples, models, resistors):
    mp1, mp2, mf1, mf2 = models
    ra1, ra2, rk1, rk2 = resistors
    p10, p20, _, _, _ = differential_pair(0.0, mp1, mp2, ra1, ra2)
    k10 = follower_dc(p10, mf1, rk1)
    k20 = follower_dc(p20, mf2, rk2)
    theta = 2.0 * pi * np.arange(samples) / samples
    leg1 = np.empty(samples)
    leg2 = np.empty(samples)
    for index, phase in enumerate(theta):
        p1, p2, _, _, _ = differential_pair(
            input_peak * np.sin(phase), mp1, mp2, ra1, ra2
        )
        leg1[index] = follower_loaded(p1, k10, mf1, rk1) - k10
        leg2[index] = follower_loaded(p2, k20, mf2, rk2) - k20
    return leg1, leg2


def harmonics_rms(signal, maximum=10):
    spectrum = np.fft.rfft(signal) / len(signal)
    return np.array([sqrt(2.0) * abs(spectrum[h])
                     for h in range(1, maximum + 1)])


def run_case(name):
    mp1, mp2, mf1, mf2 = (dict(BASE_MODEL) for _ in range(4))
    ra1 = ra2 = RA_NOM
    rk1 = rk2 = RK_NOM
    if name == "pair_KG1_5pct":
        mp1["kg1"] *= 0.95
        mp2["kg1"] *= 1.05
    elif name == "follower_KG1_5pct":
        mf1["kg1"] *= 0.95
        mf2["kg1"] *= 1.05
    elif name == "plate_R_1pct":
        ra1 *= 1.01
        ra2 *= 0.99
    elif name == "follower_Rk_1pct":
        rk1 *= 1.01
        rk2 *= 0.99
    elif name != "matched":
        raise ValueError(f"unknown case: {name}")

    models = (mp1, mp2, mf1, mf2)
    resistors = (ra1, ra2, rk1, rk2)

    def differential_rms(input_peak):
        a, b = make_waveforms(input_peak, 512, models, resistors)
        return np.sqrt(np.mean((a - b) ** 2))

    input_peak = brentq(
        lambda value: differential_rms(value) - TARGET_VDIFF,
        0.20, 0.40
    )
    leg1, leg2 = make_waveforms(input_peak, 4096, models, resistors)
    differential = leg1 - leg2
    hd = harmonics_rms(differential)
    h1 = harmonics_rms(leg1)
    h2 = harmonics_rms(leg2)
    thd = 100.0 * sqrt(np.sum(hd[1:] ** 2)) / hd[0]
    leg1_thd = 100.0 * sqrt(np.sum(h1[1:] ** 2)) / h1[0]
    leg2_thd = 100.0 * sqrt(np.sum(h2[1:] ** 2)) / h2[0]
    balance_db = 20.0 * np.log10(h1[0] / h2[0])
    return input_peak / sqrt(2.0), thd, hd[1] * 1e3, balance_db, leg1_thd, leg2_thd


def main():
    print("Illustrative quasi-static mismatch screen; not SPICE")
    print("All cases are adjusted to 5.000 V RMS differential output.")
    print("Case                    Vin RMS    THD H2-H10    H2 diff    Leg balance")
    for case in ("matched", "pair_KG1_5pct", "follower_KG1_5pct",
                 "plate_R_1pct", "follower_Rk_1pct"):
        vin, thd, h2, balance, leg1_thd, leg2_thd = run_case(case)
        print(f"{case:23s} {vin:8.5f} V   {thd:9.6f}%"
              f"   {h2:8.4f} mV   {balance:+.5f} dB")
        print(f"  Individual-leg THD: {leg1_thd:.6f}% / {leg2_thd:.6f}%")


if __name__ == "__main__":
    main()
