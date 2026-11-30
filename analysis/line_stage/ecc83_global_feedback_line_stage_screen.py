#!/usr/bin/env python3
"""Quasi-static Koren screen of a two-stage ECC83S global-feedback line stage.

This is an analytical phase-domain calculation, NOT LTspice/SPICE.
It excludes tube capacitances in the waveform solution, noise, tube spread,
ageing, grid current, heater transients, parasitics and feedback-loop stability.
The first-stage input-capacitance estimate uses a static Miller approximation.

Model parameters are copied from the project's third-party JJ-ECC83S Koren
subcircuit in simulation/models/JJ_Triodes_Koren.lib. The model is not supplied
or endorsed by JJ Electronic and has not been validated over this trajectory.

Dependencies: Python 3, NumPy, SciPy.
"""
from math import exp, log1p, pi, sqrt
import numpy as np
from scipy.optimize import brentq, least_squares

# JJ-ECC83S Koren parameters from the curated third-party library.
ECC83 = dict(mu=98.32, ex=1.456, kg1=1722.8, kp=749.41,
             kvb=131.2, vct=0.50)

# Candidate topology and operating assumptions.
BPLUS_GAIN = 250.0
RA = 68_000.0
RK_GAIN = 2_260.0
BPLUS_FOLLOWER = 250.0
RK_FOLLOWER = 40_200.0
VG_FOLLOWER_DC = 80.0
R_FEEDBACK = 30_000.0
C_FEEDBACK = 22e-6
C_INTERSTAGE = 0.47e-6
C_OUTPUT = 220e-6
R_OUTPUT_STAGE_INPUT = 100_000.0
SAMPLES = 512
TEST_OUTPUT_LEVELS = (1.073, 5.365)

# ECC83 inter-electrode capacitances used for the first-order Miller estimate.
C_GK_PF = 1.6
C_GA_PF = 1.7

# D-025 model results used only for a conservative stage-distortion sum.
D025_THD_1V_PERCENT = 0.00621
D025_THD_5V_PERCENT = 0.03116


def triode_current(vpk, vgk):
    if vpk <= 0.0:
        return 0.0
    x = ECC83["kp"] * (
        1.0 / ECC83["mu"]
        + (vgk + ECC83["vct"])
        / sqrt(ECC83["kvb"] + vpk * vpk)
    )
    softplus = max(x, 0.0) + log1p(exp(-abs(x)))
    e1 = (vpk / ECC83["kp"]) * softplus
    return 2.0 * max(e1, 0.0) ** ECC83["ex"] / ECC83["kg1"]


def gain_stage_q():
    current = brentq(
        lambda i: triode_current(
            BPLUS_GAIN - i * (RA + RK_GAIN), -i * RK_GAIN
        ) - i,
        1e-10, 0.01
    )
    vk = current * RK_GAIN
    vp = BPLUS_GAIN - current * RA
    return dict(i=current, vk=vk, vp=vp, vpk=vp-vk,
                pd=(vp-vk)*current, rplate_pd=current**2*RA)


Q1 = gain_stage_q()
Q2 = gain_stage_q()


def follower_q():
    current = brentq(
        lambda i: triode_current(
            BPLUS_FOLLOWER - i * RK_FOLLOWER,
            VG_FOLLOWER_DC - i * RK_FOLLOWER
        ) - i,
        1e-10, 0.01
    )
    vk = current * RK_FOLLOWER
    return dict(i=current, vk=vk, vpk=BPLUS_FOLLOWER-vk,
                pd=(BPLUS_FOLLOWER-vk)*current,
                rk_pd=vk*vk/RK_FOLLOWER)


Q3 = follower_q()


def current_for_plate(vg, vk):
    def residual(current):
        return triode_current(
            BPLUS_GAIN - current * RA - vk, vg - vk
        ) - current

    upper = min(0.05, (BPLUS_GAIN - vk - 1e-6) / RA)
    return brentq(residual, 1e-12, upper)


def solve_phase(vin, guess=None):
    """Solve both feedback-coupled cathode nodes at one signal phase."""
    if guess is None:
        guess = [Q1["vk"] + 0.9 * vin, Q3["vk"] + 13.5 * vin]

    def residual(nodes):
        vk1, vk3 = nodes
        delta_k1 = vk1 - Q1["vk"]
        output = vk3 - Q3["vk"]

        i1 = current_for_plate(vin, vk1)
        vp1 = BPLUS_GAIN - i1 * RA
        vg2 = vp1 - Q1["vp"]  # AC coupling; second grid has 0 V DC reference.

        vk2 = brentq(
            lambda vk: triode_current(
                BPLUS_GAIN - (vk / RK_GAIN) * RA - vk,
                vg2 - vk
            ) - vk / RK_GAIN,
            0.0, 120.0
        )
        i2 = vk2 / RK_GAIN
        vp2 = BPLUS_GAIN - i2 * RA
        vg3 = VG_FOLLOWER_DC + (vp2 - Q2["vp"])
        i3 = triode_current(
            BPLUS_FOLLOWER - vk3, vg3 - vk3
        )

        # AC feedback capacitor is treated as a short at 1 kHz.
        f1 = ((i1 - Q1["i"]) - delta_k1 / RK_GAIN
              - (delta_k1 - output) / R_FEEDBACK)
        f3 = ((i3 - Q3["i"]) - output / RK_FOLLOWER
              - output / R_OUTPUT_STAGE_INPUT
              - (output - delta_k1) / R_FEEDBACK)
        return [f1, f3]

    solution = least_squares(
        residual, guess,
        bounds=([0.1, 40.0], [10.0, 140.0]),
        xtol=1e-12, ftol=1e-12, gtol=1e-12,
        max_nfev=100, x_scale="jac"
    )
    error = np.linalg.norm(residual(solution.x))
    if error > 1e-8:
        raise RuntimeError(
            f"phase solve failed: {solution.message}; "
            f"nodes={solution.x}; residual={residual(solution.x)}"
        )

    vk1, vk3 = solution.x
    output = vk3 - Q3["vk"]
    i1 = current_for_plate(vin, vk1)
    vp1 = BPLUS_GAIN - i1 * RA
    vg2 = vp1 - Q1["vp"]
    vk2 = brentq(
        lambda vk: triode_current(
            BPLUS_GAIN - (vk / RK_GAIN) * RA - vk,
            vg2 - vk
        ) - vk / RK_GAIN,
        0.0, 120.0
    )
    i2 = vk2 / RK_GAIN
    vp2 = BPLUS_GAIN - i2 * RA
    vg3 = VG_FOLLOWER_DC + (vp2 - Q2["vp"])
    i3 = triode_current(BPLUS_FOLLOWER - vk3, vg3 - vk3)

    return dict(
        output=output, vk1=vk1, vk2=vk2, vk3=vk3,
        i1=i1, i2=i2, i3=i3, vp1=vp1, vp2=vp2, vg3=vg3
    )


def waveform(input_peak, samples):
    phase = 2.0 * pi * np.arange(samples) / samples
    output = np.empty(samples)
    rows = []
    for angle in phase:
        vin = input_peak * np.sin(angle)
        guess = [Q1["vk"] + 0.9 * vin, Q3["vk"] + 13.5 * vin]
        point = solve_phase(vin, guess)
        output[len(rows)] = point["output"]
        rows.append(point)
    return output, rows


def harmonic_rms(signal, maximum=10):
    spectrum = np.fft.rfft(signal) / len(signal)
    return np.array([
        sqrt(2.0) * abs(spectrum[h])
        for h in range(1, maximum + 1)
    ])


def evaluate_output_level(target_rms):
    estimate_peak = target_rms / 13.55 * sqrt(2.0)

    def coarse_error(input_peak):
        signal, _ = waveform(input_peak, 128)
        return np.sqrt(np.mean(signal**2)) - target_rms

    input_peak = brentq(
        coarse_error, estimate_peak * 0.98, estimate_peak * 1.02
    )
    signal, rows = waveform(input_peak, SAMPLES)
    harmonics = harmonic_rms(signal, 10)
    thd = sqrt(float(np.sum(harmonics[1:]**2))) / harmonics[0]

    p1 = np.array([
        (p["vp1"] - p["vk1"]) * p["i1"] for p in rows
    ])
    p2 = np.array([
        (p["vp2"] - p["vk2"]) * p["i2"] for p in rows
    ])
    p3 = np.array([
        (BPLUS_FOLLOWER - p["vk3"]) * p["i3"] for p in rows
    ])
    rk3 = np.array([
        p["vk3"]**2 / RK_FOLLOWER for p in rows
    ])

    return dict(
        target_rms=target_rms,
        input_rms=input_peak / sqrt(2.0),
        output_rms=float(np.sqrt(np.mean(signal**2))),
        thd_percent=100.0 * thd,
        output_peak=float(np.max(np.abs(signal))),
        vp1_range=(min(p["vp1"] for p in rows),
                   max(p["vp1"] for p in rows)),
        vp2_range=(min(p["vp2"] for p in rows),
                   max(p["vp2"] for p in rows)),
        vk3_range=(min(p["vk3"] for p in rows),
                   max(p["vk3"] for p in rows)),
        i1_range_mA=(min(p["i1"] for p in rows)*1e3,
                      max(p["i1"] for p in rows)*1e3),
        i2_range_mA=(min(p["i2"] for p in rows)*1e3,
                      max(p["i2"] for p in rows)*1e3),
        i3_range_mA=(min(p["i3"] for p in rows)*1e3,
                      max(p["i3"] for p in rows)*1e3),
        p1_range_W=(float(p1.min()), float(p1.max())),
        p2_range_W=(float(p2.min()), float(p2.max())),
        p3_range_W=(float(p3.min()), float(p3.max())),
        follower_rk_power_range_W=(float(rk3.min()), float(rk3.max())),
        signal=signal,
    )


def main():
    # Finite-difference small-signal gains at the candidate Q point.
    step = 1e-5
    plus = solve_phase(step)
    minus = solve_phase(-step)
    gain_vv = (plus["output"] - minus["output"]) / (2.0 * step)
    gain_db = 20.0 * np.log10(abs(gain_vv))
    first_plate_gain = (plus["vp1"] - minus["vp1"]) / (2.0 * step)
    cin_pf = C_GK_PF + C_GA_PF * (1.0 - first_plate_gain)

    print("ANALYTICAL QUASI-STATIC KOREN SCREEN — NOT SPICE")
    print(f"Feedback resistor: {R_FEEDBACK/1e3:.3f} kOhm")
    print(f"Output-stage input load: {R_OUTPUT_STAGE_INPUT/1e3:.1f} kOhm")
    print(f"Gain: {gain_vv:.6f} V/V = {gain_db:.4f} dB")
    print(f"First-stage plate gain with feedback: {first_plate_gain:.6f} V/V")
    print(f"First-stage Miller input capacitance estimate: {cin_pf:.3f} pF")
    print("ECC83 gain-stage Q point (each): "
          f"Ia={Q1['i']*1e3:.4f} mA, Vk={Q1['vk']:.4f} V, "
          f"Vp={Q1['vp']:.4f} V, Vpk={Q1['vpk']:.4f} V, "
          f"Pa={Q1['pd']:.4f} W")
    print("ECC83 follower Q point (each): "
          f"Ia={Q3['i']*1e3:.4f} mA, Vk={Q3['vk']:.4f} V, "
          f"Vpk={Q3['vpk']:.4f} V, Pa={Q3['pd']:.4f} W, "
          f"Rk dissipation={Q3['rk_pd']:.4f} W")

    for target in TEST_OUTPUT_LEVELS:
        result = evaluate_output_level(target)
        print(f"At line-stage output {target:.2f} V RMS:")
        print(f"  input={result['input_rms']:.6f} V RMS; "
              f"output={result['output_rms']:.6f} V RMS")
        print(f"  H2-H10 THD={result['thd_percent']:.6f} %")
        print(f"  stage-1 plate range={result['vp1_range'][0]:.3f}.."
              f"{result['vp1_range'][1]:.3f} V")
        print(f"  stage-2 plate range={result['vp2_range'][0]:.3f}.."
              f"{result['vp2_range'][1]:.3f} V")
        print(f"  follower cathode range={result['vk3_range'][0]:.3f}.."
              f"{result['vk3_range'][1]:.3f} V")
        print(f"  follower current range={result['i3_range_mA'][0]:.3f}.."
              f"{result['i3_range_mA'][1]:.3f} mA")
        print(f"  max gain-triode plate dissipation="
              f"{max(result['p1_range_W'][1], result['p2_range_W'][1]):.4f} W")
        print(f"  max follower plate dissipation={result['p3_range_W'][1]:.4f} W")
        print(f"  max follower cathode-resistor dissipation="
              f"{result['follower_rk_power_range_W'][1]:.4f} W")

    # Conservative THD magnitude sums; harmonic phase cancellation is not credited.
    worst_1v = 0.0023900253 + D025_THD_1V_PERCENT
    worst_5v = 0.0120930019 + D025_THD_5V_PERCENT
    print("Conservative line-stage + D-025 RCA-stage THD magnitude sums:")
    print(f"  1 V RMS connector case: {worst_1v:.6f} % (limit 0.010000 %)")
    print(f"  5 V RMS connector case: {worst_5v:.6f} % (limit 0.100000 %)")
    print("These sums combine separate model results; they are not a system simulation.")
    print("No LTspice/SPICE simulation, measurement, stability or safety review is performed.")


if __name__ == "__main__":
    main()
