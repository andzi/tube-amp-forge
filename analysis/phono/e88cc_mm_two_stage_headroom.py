#!/usr/bin/env python3
"""Two-triode quasi-static E88CC MM input-stage headroom screen.

Models the E88CC common-cathode input triode and its AC-coupled E88CC
cathode-follower RIAA driver at 1 kHz using the project's third-party Koren
equation. The follower's RIAA-network load is approximated by the magnitude
of the calculated complex input impedance at 1 kHz.

No grid-current, tube capacitance, frequency-domain dynamics, noise, supply
impedance, or validated tube-variation model is included. This is not SPICE.
"""
from math import cos, exp, log1p, pi, sin, sqrt


MODEL = {"mu": 35.56, "ex": 1.134, "kg1": 196.7, "kp": 278.19,
         "kvb": 300.0, "vct": 0.0}
B1, RA1, RK1, RL1 = 250.0, 100e3, 1.5e3, 1e6
B2, VG2, RK2 = 180.0, 80.0, 6.8e3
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


def parallel(a, b):
    return 1.0 / (1.0 / a + 1.0 / b)


def riaa_input_impedance_1k():
    s = 1j * 2.0 * pi * 1_000.0
    zc1 = 1.0 / (s * 293e-9)
    zc2 = 1.0 / (s * 100e-9)
    z_branch = parallel(806.0, zc2) + zc1
    z_grid = parallel(1e6, 1.0 / (s * 170e-12))
    z_output = 1.0 / (s * 2.2e-6)
    z_load = z_output + z_grid
    z_parallel = parallel(z_branch, z_load)
    return 1.0 / (s * 22e-6) + 10.2e3 + z_parallel


R_RIAA_LOAD = abs(riaa_input_impedance_1k())


def solve_first_q():
    def residual(i):
        vk = i * RK1
        vp = B1 - i * RA1
        return triode_current(vp - vk, -vk) - i
    i = bisect(residual, 1e-10, 0.01)
    return i, B1 - i * RA1, i * RK1


I1Q, VP1Q, VK1Q = solve_first_q()


def solve_follower_q():
    def residual(i):
        vk = i * RK2
        return triode_current(B2 - vk, VG2 - vk) - i
    i = bisect(residual, 1e-10, 0.03)
    return i, i * RK2


I2Q, VK2Q = solve_follower_q()


def first_stage(vin):
    def residual(i):
        vk = i * RK1
        vp = (B1 / RA1 + VP1Q / RL1 - i) / (1.0 / RA1 + 1.0 / RL1)
        return triode_current(vp - vk, vin - vk) - i
    i = bisect(residual, 1e-10, 0.02)
    vk = i * RK1
    vp = (B1 / RA1 + VP1Q / RL1 - i) / (1.0 / RA1 + 1.0 / RL1)
    return i, vp, vk, vin - vk


def follower(grid_ac):
    def residual(i):
        vk = (i + VK2Q / R_RIAA_LOAD) / (1.0 / RK2 + 1.0 / R_RIAA_LOAD)
        return triode_current(B2 - vk, VG2 + grid_ac - vk) - i
    i = bisect(residual, 1e-10, 0.04)
    vk = (i + VK2Q / R_RIAA_LOAD) / (1.0 / RK2 + 1.0 / R_RIAA_LOAD)
    return i, vk, VG2 + grid_ac - vk, B2 - vk


def harmonics(values):
    count = len(values)
    result = []
    for order in range(1, 11):
        a = 2.0 / count * sum(
            values[i] * cos(order * 2.0 * pi * i / count)
            for i in range(count)
        )
        b = 2.0 / count * sum(
            values[i] * sin(order * 2.0 * pi * i / count)
            for i in range(count)
        )
        result.append(sqrt(a * a + b * b))
    return result


def evaluate(input_rms_v, phase_count):
    input_peak = input_rms_v * sqrt(2.0)
    first_plate, follower_cathode = [], []
    first_states, follower_states = [], []

    for i in range(phase_count):
        vin = input_peak * sin(2.0 * pi * i / phase_count)
        q1 = first_stage(vin)
        q2 = follower(q1[1] - VP1Q)
        first_plate.append(q1[1])
        follower_cathode.append(q2[1])
        first_states.append(q1)
        follower_states.append(q2)

    h1 = harmonics(first_plate)
    h2 = harmonics(follower_cathode)
    thd1 = sqrt(sum(x * x for x in h1[1:])) / h1[0]
    thd2 = sqrt(sum(x * x for x in h2[1:])) / h2[0]

    return {
        "input_mV_RMS": input_rms_v * 1e3,
        "first_stage_output_V_RMS": h1[0] / sqrt(2.0),
        "first_stage_THd_percent": thd1 * 100.0,
        "follower_output_V_RMS": h2[0] / sqrt(2.0),
        "combined_gain_dB": 20.0 * __import__("math").log10(h2[0] / input_peak),
        "follower_output_THd_percent": thd2 * 100.0,
        "first_plate_min_V": min(x[1] for x in first_states),
        "first_plate_max_V": max(x[1] for x in first_states),
        "first_Vgk_max_V": max(x[3] for x in first_states),
        "follower_cathode_min_V": min(x[1] for x in follower_states),
        "follower_cathode_max_V": max(x[1] for x in follower_states),
        "follower_Vgk_min_V": min(x[2] for x in follower_states),
        "follower_Vgk_max_V": max(x[2] for x in follower_states),
        "follower_current_min_mA": min(x[0] for x in follower_states) * 1e3,
        "follower_current_max_mA": max(x[0] for x in follower_states) * 1e3,
        "follower_plate_dissipation_min_W": min(
            x[3] * x[0] for x in follower_states
        ),
        "follower_plate_dissipation_max_W": max(
            x[3] * x[0] for x in follower_states
        ),
        "follower_cathode_resistor_power_max_W": max(
            x[1] * x[1] / RK2 for x in follower_states
        ),
    }


def main():
    print(f"RIAA input impedance at 1 kHz: {riaa_input_impedance_1k()} ohm")
    print(f"Follower load approximation: {R_RIAA_LOAD:.3f} ohm")
    print(f"Q1: Ia={I1Q*1e3:.6f} mA, Vp={VP1Q:.6f} V, Vk={VK1Q:.6f} V")
    print(f"Q2: Ia={I2Q*1e3:.6f} mA, Vk={VK2Q:.6f} V, "
          f"Vgk={VG2-VK2Q:.6f} V, Pd={(B2-VK2Q)*I2Q:.6f} W")
    for name, mv in CASES_MV_RMS.items():
        low = evaluate(mv * 1e-3, PHASE_COUNTS[0])
        high = evaluate(mv * 1e-3, PHASE_COUNTS[1])
        print(name)
        print(high)
        print("4096/8192 THD (%):",
              low["follower_output_THd_percent"],
              high["follower_output_THd_percent"])


if __name__ == "__main__":
    main()
