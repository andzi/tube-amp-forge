#!/usr/bin/env python3
"""Quasi-static Koren-model screen of the E88CC MM input gain triode.

The plate is loaded by 100 kOhm to 250 V and AC-coupled to a 1 Megohm
follower-grid load. Cathode degeneration is 1.5 kOhm. Grid current, capacitance,
frequency dependence, supply impedance and following stages are omitted.
This is not SPICE or a validated tube-noise/distortion model.
"""
from math import cos, exp, log1p, pi, sin, sqrt


MODEL = {
    "mu": 35.56, "ex": 1.134, "kg1": 196.7, "kp": 278.19,
    "kvb": 300.0, "vct": 0.0,
}
B_PLUS = 250.0
R_PLATE = 100_000.0
R_CATHODE = 1_500.0
R_AC_LOAD = 1_000_000.0
PHASE_COUNTS = (4096, 8192)

CASES_MV_RMS = {
    "Ortofon 2M Red, 5 cm/s": 5.5,
    "Ortofon 2M Red, 50 cm/s (10x velocity)": 55.0,
    "Denon DL-103 via LL1941 1:16": 3.899093668,
    "Ortofon Quintet Red via LL1941 1:16": 7.610,
    "Ortofon Quintet Red via LL1941 1:32": 13.726,
}


def softplus(x):
    return max(x, 0.0) + log1p(exp(-abs(x)))


def triode_current(vpk, vgk):
    if vpk <= 0.0:
        return 0.0
    e1 = vpk / MODEL["kp"] * softplus(
        MODEL["kp"] * (1.0 / MODEL["mu"]
        + (vgk + MODEL["vct"]) / sqrt(MODEL["kvb"] + vpk * vpk))
    )
    return 2.0 * max(e1, 0.0) ** MODEL["ex"] / MODEL["kg1"]


def bisect(fn, lo, hi, iterations=120):
    flo = fn(lo)
    fhi = fn(hi)
    if flo * fhi > 0.0:
        raise ValueError("Current root is not bracketed")
    for _ in range(iterations):
        mid = 0.5 * (lo + hi)
        fm = fn(mid)
        if flo * fm <= 0.0:
            hi, fhi = mid, fm
        else:
            lo, flo = mid, fm
    return 0.5 * (lo + hi)


def solve_dc():
    def residual(current):
        vp = B_PLUS - current * R_PLATE
        vk = current * R_CATHODE
        return triode_current(vp - vk, -vk) - current
    current = bisect(residual, 1e-10, 0.01)
    vk = current * R_CATHODE
    vp = B_PLUS - current * R_PLATE
    return current, vp, vk


I_Q, VP_Q, VK_Q = solve_dc()


def instantaneous(vg_ac):
    def residual(current):
        vk = current * R_CATHODE
        # AC-coupled 1 Megohm load is referenced to the quiescent plate voltage.
        vp = (B_PLUS / R_PLATE + VP_Q / R_AC_LOAD - current) / (
            1.0 / R_PLATE + 1.0 / R_AC_LOAD
        )
        return triode_current(vp - vk, vg_ac - vk) - current

    current = bisect(residual, 1e-10, 0.02)
    vk = current * R_CATHODE
    vp = (B_PLUS / R_PLATE + VP_Q / R_AC_LOAD - current) / (
        1.0 / R_PLATE + 1.0 / R_AC_LOAD
    )
    return current, vp, vk, vg_ac - vk


def evaluate(input_rms_v, phases):
    peak = input_rms_v * sqrt(2.0)
    samples = []
    for i in range(phases):
        theta = 2.0 * pi * i / phases
        samples.append(instantaneous(peak * sin(theta)))

    harmonics = []
    for order in range(1, 11):
        a = 2.0 / phases * sum(
            samples[i][1] * cos(order * 2.0 * pi * i / phases)
            for i in range(phases)
        )
        b = 2.0 / phases * sum(
            samples[i][1] * sin(order * 2.0 * pi * i / phases)
            for i in range(phases)
        )
        harmonics.append(sqrt(a * a + b * b))

    fundamental_peak = harmonics[0]
    thd = sqrt(sum(x * x for x in harmonics[1:])) / fundamental_peak
    return {
        "input_mV_RMS": input_rms_v * 1e3,
        "output_fundamental_V_RMS": fundamental_peak / sqrt(2.0),
        "gain_V_per_V": fundamental_peak / peak,
        "THD_H2_H10_percent": thd * 100.0,
        "plate_min_V": min(x[1] for x in samples),
        "plate_max_V": max(x[1] for x in samples),
        "plate_cathode_min_V": min(x[1] - x[2] for x in samples),
        "grid_cathode_max_V": max(x[3] for x in samples),
    }


def main():
    print("E88CC input triode quasi-static Koren screen")
    print(f"Q-point: Ia={I_Q*1e3:.6f} mA, Vp={VP_Q:.6f} V, "
          f"Vk={VK_Q:.6f} V, Vpk={VP_Q-VK_Q:.6f} V")
    for name, mv in CASES_MV_RMS.items():
        low = evaluate(mv * 1e-3, PHASE_COUNTS[0])
        high = evaluate(mv * 1e-3, PHASE_COUNTS[1])
        print(name)
        print(high)
        print(f"THD convergence 4096/8192: "
              f"{low['THD_H2_H10_percent']:.9f}% / "
              f"{high['THD_H2_H10_percent']:.9f}%")


if __name__ == "__main__":
    main()
