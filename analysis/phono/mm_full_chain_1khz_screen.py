#!/usr/bin/env python3
"""1 kHz quasi-static four-triode MM phono-chain screen.

Models E88CC input gain + E88CC RIAA follower + passive N1 RIAA network
(linear complex transfer) + ECC83S post-RIAA gain + ECC83S output follower.
The follower's N1 input load is approximated by the magnitude of the exact
network input impedance at 1 kHz, held constant for the nonlinear harmonics.

The tube stages use third-party Koren DC equations. This is not SPICE,
a transient simulation, a validated tube model, or a full frequency/groove
overload analysis. See the accompanying report for all limitations.
"""
from math import cos, exp, log1p, log10, pi, sin, sqrt

E88 = {"mu": 35.56, "ex": 1.134, "kg1": 196.7, "kp": 278.19,
       "kvb": 300.0, "vct": 0.0}
ECC83 = {"mu": 98.32, "ex": 1.456, "kg1": 1722.8, "kp": 749.41,
         "kvb": 131.2, "vct": 0.5}
B1, RA1, RK1, RL1 = 250.0, 100e3, 1.5e3, 1e6
B2, VG2, RK2 = 180.0, 80.0, 6.8e3
B3, RA3, RK3, RL3 = 250.0, 180e3, 1.5e3, 1e6
B4, VG4, RK4, RL4 = 250.0, 80.0, 40.2e3, 100e3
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


def triode_current(vpk, vgk, model):
    if vpk <= 0.0:
        return 0.0
    e1 = vpk / model["kp"] * softplus(
        model["kp"] * (1.0 / model["mu"]
        + (vgk + model["vct"]) / sqrt(model["kvb"] + vpk * vpk))
    )
    return 2.0 * max(e1, 0.0) ** model["ex"] / model["kg1"]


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


def riaa_input_impedance(freq):
    s = 1j * 2.0 * pi * freq
    zc1 = 1.0 / (s * 293e-9)
    zc2 = 1.0 / (s * 100e-9)
    z_branch = parallel(806.0, zc2) + zc1
    z_grid = parallel(1e6, 1.0 / (s * 170e-12))
    z_output = 1.0 / (s * 2.2e-6)
    z_load = z_output + z_grid
    z_parallel = parallel(z_branch, z_load)
    return 1.0 / (s * 22e-6) + 10.2e3 + z_parallel


def riaa_node_to_grid(freq):
    """Transfer from actual loaded follower-output node to ECC83S grid."""
    s = 1j * 2.0 * pi * freq
    zc1 = 1.0 / (s * 293e-9)
    zc2 = 1.0 / (s * 100e-9)
    z_branch = parallel(806.0, zc2) + zc1
    z_grid = parallel(1e6, 1.0 / (s * 170e-12))
    z_output = 1.0 / (s * 2.2e-6)
    z_load = z_output + z_grid
    z_parallel = parallel(z_branch, z_load)
    z_input_cap = 1.0 / (s * 22e-6)
    v_node = z_parallel / (z_input_cap + 10.2e3 + z_parallel)
    return v_node * z_grid / (z_output + z_grid)


R_RIAA_LOAD = abs(riaa_input_impedance(1_000.0))


def solve_q(model, kind):
    if kind == "cc1":
        def residual(i):
            vk = i * RK1
            vp = B1 - i * RA1
            return triode_current(vp - vk, -vk, model) - i
        i = bisect(residual, 1e-10, 0.01)
        return i, B1 - i * RA1, i * RK1
    if kind == "cf2":
        def residual(i):
            vk = i * RK2
            return triode_current(B2 - vk, VG2 - vk, model) - i
        i = bisect(residual, 1e-10, 0.03)
        return i, B2, i * RK2
    if kind == "cc3":
        def residual(i):
            vk = i * RK3
            vp = B3 - i * RA3
            return triode_current(vp - vk, -vk, model) - i
        i = bisect(residual, 1e-10, 0.01)
        return i, B3 - i * RA3, i * RK3
    if kind == "cf4":
        def residual(i):
            vk = i * RK4
            return triode_current(B4 - vk, VG4 - vk, model) - i
        i = bisect(residual, 1e-10, 0.01)
        return i, B4, i * RK4
    raise ValueError(kind)


I1Q, VP1Q, VK1Q = solve_q(E88, "cc1")
I2Q, _, VK2Q = solve_q(E88, "cf2")
I3Q, VP3Q, VK3Q = solve_q(ECC83, "cc3")
I4Q, _, VK4Q = solve_q(ECC83, "cf4")


def stage1(vin):
    def residual(i):
        vk = i * RK1
        vp = (B1 / RA1 + VP1Q / RL1 - i) / (1.0 / RA1 + 1.0 / RL1)
        return triode_current(vp - vk, vin - vk, E88) - i
    i = bisect(residual, 1e-10, 0.02)
    vk = i * RK1
    vp = (B1 / RA1 + VP1Q / RL1 - i) / (1.0 / RA1 + 1.0 / RL1)
    return i, vp, vk, vin - vk, vp - vk


def follower2(grid_ac):
    def residual(i):
        vk = (i + VK2Q / R_RIAA_LOAD) / (1.0 / RK2 + 1.0 / R_RIAA_LOAD)
        return triode_current(B2 - vk, VG2 + grid_ac - vk, E88) - i
    i = bisect(residual, 1e-10, 0.04)
    vk = (i + VK2Q / R_RIAA_LOAD) / (1.0 / RK2 + 1.0 / R_RIAA_LOAD)
    return i, vk, VG2 + grid_ac - vk, B2 - vk


def post_gain3(vin):
    def residual(i):
        vk = VK3Q
        vp = (B3 / RA3 + VP3Q / RL3 - i) / (1.0 / RA3 + 1.0 / RL3)
        return triode_current(vp - vk, vin - vk, ECC83) - i
    i = bisect(residual, 1e-10, 0.01)
    vk = VK3Q
    vp = (B3 / RA3 + VP3Q / RL3 - i) / (1.0 / RA3 + 1.0 / RL3)
    return i, vp, vk, vin - vk, vp - vk


def follower4(grid_ac):
    def residual(i):
        vk = (i + VK4Q / RL4) / (1.0 / RK4 + 1.0 / RL4)
        return triode_current(B4 - vk, VG4 + grid_ac - vk, ECC83) - i
    i = bisect(residual, 1e-10, 0.02)
    vk = (i + VK4Q / RL4) / (1.0 / RK4 + 1.0 / RL4)
    return i, vk, VG4 + grid_ac - vk, B4 - vk


def fourier(values):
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
        result.append((a, b))
    return result


def apply_riaa(values, phase_count):
    input_harmonics = fourier(values)
    output_harmonics = []
    for order, (a, b) in enumerate(input_harmonics, 1):
        phasor = complex(a, -b) * riaa_node_to_grid(order * 1_000.0)
        output_harmonics.append((phasor.real, -phasor.imag))
    output = []
    for i in range(phase_count):
        theta = 2.0 * pi * i / phase_count
        output.append(sum(
            a * cos(order * theta) + b * sin(order * theta)
            for order, (a, b) in enumerate(output_harmonics, 1)
        ))
    return output


def thd_percent(harmonics):
    fundamental = sqrt(harmonics[0][0] ** 2 + harmonics[0][1] ** 2)
    higher = sqrt(sum(a * a + b * b for a, b in harmonics[1:]))
    return 100.0 * higher / fundamental


def fundamental_rms(harmonics):
    return sqrt(harmonics[0][0] ** 2 + harmonics[0][1] ** 2) / sqrt(2.0)


def evaluate(input_rms_v, phase_count):
    input_peak = input_rms_v * sqrt(2.0)
    first, second = [], []
    states1, states2 = [], []
    for i in range(phase_count):
        vin = input_peak * sin(2.0 * pi * i / phase_count)
        q1 = stage1(vin)
        q2 = follower2(q1[1] - VP1Q)
        first.append(q1[1])
        second.append(q2[1])
        states1.append(q1)
        states2.append(q2)

    riaa_grid = apply_riaa(second, phase_count)
    third, states3 = [], []
    for vin in riaa_grid:
        q3 = post_gain3(vin)
        third.append(q3[1])
        states3.append(q3)

    fourth, states4 = [], []
    for vp in third:
        q4 = follower4(vp - VP3Q)
        fourth.append(q4[1])
        states4.append(q4)

    h1, h2 = fourier(first), fourier(second)
    h3, h4 = fourier(third), fourier(fourth)
    return {
        "input_mV_RMS": input_rms_v * 1e3,
        "first_stage_output_V_RMS": fundamental_rms(h1),
        "first_stage_THD_percent": thd_percent(h1),
        "riaa_driver_output_V_RMS": fundamental_rms(h2),
        "riaa_driver_THD_percent": thd_percent(h2),
        "post_RIAA_grid_V_RMS": fundamental_rms(fourier(riaa_grid)),
        "post_gain_output_V_RMS": fundamental_rms(h3),
        "post_gain_THD_percent": thd_percent(h3),
        "phono_output_V_RMS": fundamental_rms(h4),
        "phono_output_THD_percent": thd_percent(h4),
        "post_gain_plate_min_V": min(x[1] for x in states3),
        "post_gain_plate_max_V": max(x[1] for x in states3),
        "post_gain_Vgk_min_V": min(x[3] for x in states3),
        "post_gain_Vgk_max_V": max(x[3] for x in states3),
        "final_cathode_min_V": min(x[1] for x in states4),
        "final_cathode_max_V": max(x[1] for x in states4),
        "final_Vgk_min_V": min(x[2] for x in states4),
        "final_Vgk_max_V": max(x[2] for x in states4),
        "final_current_min_mA": min(x[0] for x in states4) * 1e3,
        "final_current_max_mA": max(x[0] for x in states4) * 1e3,
        "final_plate_dissipation_min_W": min(x[3] * x[0] for x in states4),
        "final_plate_dissipation_max_W": max(x[3] * x[0] for x in states4),
        "final_cathode_resistor_power_max_W": max(x[1] * x[1] / RK4 for x in states4),
    }


def main():
    print(f"N1 input impedance at 1 kHz: {riaa_input_impedance(1000.0)} ohm")
    print(f"Follower load approximation: {R_RIAA_LOAD:.3f} ohm")
    print(f"Q1 E88CC: Ia={I1Q*1e3:.6f} mA, Vp={VP1Q:.6f} V, Vk={VK1Q:.6f} V")
    print(f"Q2 E88CC: Ia={I2Q*1e3:.6f} mA, Vk={VK2Q:.6f} V, Vgk={VG2-VK2Q:.6f} V")
    print(f"Q3 ECC83S: Ia={I3Q*1e3:.6f} mA, Vp={VP3Q:.6f} V, Vk={VK3Q:.6f} V")
    print(f"Q4 ECC83S: Ia={I4Q*1e3:.6f} mA, Vk={VK4Q:.6f} V, Vgk={VG4-VK4Q:.6f} V")
    for name, mv in CASES_MV_RMS.items():
        low = evaluate(mv * 1e-3, PHASE_COUNTS[0])
        high = evaluate(mv * 1e-3, PHASE_COUNTS[1])
        print(name)
        print(high)
        print("4096/8192 phono THD (%):",
              low["phono_output_THD_percent"],
              high["phono_output_THD_percent"])


if __name__ == "__main__":
    main()
