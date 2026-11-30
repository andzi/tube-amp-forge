#!/usr/bin/env python3
"""Quasi-static nonlinear screen of the proposed active ECC88 XLR chain.

Analytical Koren-model calculation, not SPICE. Excludes tube capacitances,
grid current, tube spread, mismatch, coupling-capacitor ESR/ESL, wiring and
feedback. The ideal tail current is held constant.

Dependencies: Python 3, NumPy, SciPy.
"""
from math import exp, log, sqrt, pi
import numpy as np
from scipy.optimize import brentq

MODEL = dict(mu=35.56, ex=1.134, kg1=196.7, kp=278.19,
             kvb=300.0, vct=0.0)
BPLUS = 180.0
RA = 10_000.0
TAIL = 16.2272e-3
RK = 10_000.0
RLOAD_ODD = 4_975.0
TARGET_LEVELS = (1.0, 5.0)
COUT = 470e-6
FTEST = 1_000.0


def softplus(x):
    return max(x, 0.0) + log(1.0 + exp(-abs(x)))


def triode_current(vpk, vgk):
    if vpk <= 0.0:
        return 0.0
    e1 = (vpk / MODEL["kp"]) * softplus(
        MODEL["kp"] * (
            1.0 / MODEL["mu"]
            + (vgk + MODEL["vct"]) / sqrt(MODEL["kvb"] + vpk * vpk)
        )
    )
    return 2.0 * max(e1, 0.0) ** MODEL["ex"] / MODEL["kg1"]


def plate_stage_current(vg, vk):
    return brentq(
        lambda current: triode_current(BPLUS - current * RA - vk,
                                       vg - vk) - current,
        1e-10, 0.03
    )


def differential_pair(vdiff):
    vg1, vg2 = 0.5 * vdiff, -0.5 * vdiff
    vk = brentq(
        lambda cathode: (
            plate_stage_current(vg1, cathode)
            + plate_stage_current(vg2, cathode) - TAIL
        ),
        0.0, 4.0
    )
    i1 = plate_stage_current(vg1, vk)
    i2 = plate_stage_current(vg2, vk)
    return BPLUS - i1 * RA, BPLUS - i2 * RA, vk, i1, i2


def follower_dc(grid):
    return brentq(
        lambda cathode: (
            triode_current(BPLUS - cathode, grid - cathode)
            - cathode / RK
        ),
        0.0, 170.0
    )


def follower_loaded(grid, cathode_dc):
    # The 470 uF coupling capacitor is approximated as an AC short at 1 kHz.
    return brentq(
        lambda cathode: (
            triode_current(BPLUS - cathode, grid - cathode)
            - cathode / RK
            - (cathode - cathode_dc) / RLOAD_ODD
        ),
        70.0, 130.0
    )


def make_waveforms(input_peak, samples, follower_quiescent):
    theta = 2.0 * pi * np.arange(samples) / samples
    leg1 = np.empty(samples)
    leg2 = np.empty(samples)
    plate1 = np.empty(samples)
    pair_cathode = np.empty(samples)
    pair_current1 = np.empty(samples)
    for index, phase in enumerate(theta):
        p1, p2, vk, i1, _ = differential_pair(input_peak * np.sin(phase))
        k1 = follower_loaded(p1, follower_quiescent)
        k2 = follower_loaded(p2, follower_quiescent)
        leg1[index] = k1 - follower_quiescent
        leg2[index] = k2 - follower_quiescent
        plate1[index] = p1
        pair_cathode[index] = vk
        pair_current1[index] = i1
    return leg1, leg2, plate1, pair_cathode, pair_current1


def harmonics_rms(signal, maximum=10):
    spectrum = np.fft.rfft(signal) / len(signal)
    return np.array([np.sqrt(2.0) * abs(spectrum[h])
                     for h in range(1, maximum + 1)])


def main():
    p0, _, pair_vk0, pair_i0, _ = differential_pair(0.0)
    follower_vk0 = follower_dc(p0)

    print("Analytical quasi-static Koren-model screen; not SPICE")
    print(f"Pair Q-point: Ia={pair_i0*1e3:.4f} mA/triode, "
          f"Vp={p0:.4f} V, Vk={pair_vk0:.4f} V")
    print(f"Follower Q-point: Vk={follower_vk0:.4f} V")

    for target in TARGET_LEVELS:
        def rms_at_input(input_peak):
            a, b, _, _, _ = make_waveforms(input_peak, 1024, follower_vk0)
            return np.sqrt(np.mean((a - b) ** 2))
        input_peak = brentq(
            lambda value: rms_at_input(value) - target, 0.01, 0.40
        )
        leg1, leg2, plate, pair_vk, pair_i = make_waveforms(
            input_peak, 8192, follower_vk0
        )
        differential = leg1 - leg2
        h = harmonics_rms(differential, 10)
        thd = np.sqrt(np.sum(h[1:] ** 2)) / h[0]
        print(f"At {target:.1f} V RMS differential: input="
              f"{input_peak/sqrt(2):.6f} V RMS, output="
              f"{np.sqrt(np.mean(differential**2)):.6f} V RMS, "
              f"THD H2-H10={100*thd:.6f} %")
        if target == 5.0:
            follower_current = np.array([
                triode_current(BPLUS - (follower_vk0 + x),
                               p - (follower_vk0 + x))
                for p, x in zip(plate, leg1)
            ])
            follower_pd = (BPLUS - (follower_vk0 + leg1)) * follower_current
            pair_pd = (plate - pair_vk) * pair_i
            leg_h = harmonics_rms(leg1, 10)
            leg_thd = np.sqrt(np.sum(leg_h[1:] ** 2)) / leg_h[0]
            print(f"Individual-leg THD H2-H10: {100*leg_thd:.6f} %")
            print(f"Individual-leg H2: {leg_h[1]*1e3:.6f} mV RMS")
            print("Differential H2-H10 (mV RMS): " +
                  ", ".join(f"{value*1e3:.6f}" for value in h[1:]))
            print(f"Pair plate range: {plate.min():.4f}..{plate.max():.4f} V")
            print(f"Pair cathode range: {pair_vk.min():.4f}..{pair_vk.max():.4f} V")
            print(f"Follower cathode range: "
                  f"{(follower_vk0+leg1).min():.4f}.."
                  f"{(follower_vk0+leg1).max():.4f} V")
            print(f"Pair plate dissipation range: {pair_pd.min():.4f}.."
                  f"{pair_pd.max():.4f} W")
            print(f"Follower plate dissipation range: {follower_pd.min():.4f}.."
                  f"{follower_pd.max():.4f} W")
            print(f"Follower current range: {follower_current.min()*1e3:.4f}.."
                  f"{follower_current.max()*1e3:.4f} mA")
    print(f"470 uF output capacitor Xc at 1 kHz: "
          f"{1/(2*pi*FTEST*COUT):.4f} ohm")


if __name__ == "__main__":
    main()
