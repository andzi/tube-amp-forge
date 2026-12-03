#!/usr/bin/env python3
"""D-026/ECC99 cascade with the existing Koren grid-current branch coupled in.

Analytical quasi-static 1 kHz phase-domain solver; NOT SPICE or hardware validation.
The generic Koren diode is used with the project library's IS=1 nA, RS=1 ohm,
and the JJ-ECC83S instance's RGI=2 kohm. The external 1 kohm follower grid
stopper and 1 Mohm grid return are taken from the integrated AC interface case.
"""
from math import exp, log1p, pi, sqrt
from pathlib import Path
import sys
import numpy as np
from scipy.optimize import least_squares, brentq

HERE = Path(__file__).resolve()
sys.path.insert(0, str(HERE.parents[1] / "line_stage"))
sys.path.insert(0, str(HERE.parents[1] / "rca"))
import ecc83_global_feedback_line_stage_screen as line
import g3_d026_ecc99_nonlinear_cascade as cascade

line.R_OUTPUT_STAGE_INPUT = 1.0e6

CASES = (
    ("DL-103 / 1:16 / 100 ohm", 1.9951),
    ("Quintet Red / 1:16 / 40 ohm", 3.7624),
    ("Quintet Red / 1:16 / 100 ohm", 4.3080),
    ("Quintet Red / 1:32 / 40 ohm", 7.8854),
)
REFERENCE_SOURCE = 1.746541
REFERENCE_D026_INPUT = 0.395661
PHASE_COUNTS = (1024, 2048)

# Existing JJ-ECC83S Koren subcircuit: RGI=2 kohm; DX D(IS=1N RS=1).
# Quasi-static diode law at 27 degC; CJO and TT are dynamic terms and omitted.
RGI = 2_000.0
RD = 1.0
IS = 1.0e-9
VT = 25.85e-3
R_GRID_STOPPER = 1_000.0
R_GRID_RETURN = 1.0e6
D026_VK1_BOUNDS = (-1.0, 10.0)
GRID_NODE_BOUNDS = (-100.0, 250.0)


def grid_current(vgk):
    """Solve the Koren D3 + RGI branch; reverse current is negligible here."""
    if vgk <= 0.0:
        return 0.0
    rseries = RGI + RD
    def residual(current):
        exponent = (vgk - current * rseries) / VT
        if exponent > 700.0:
            return float("inf")
        return IS * exp(exponent) - IS - current
    upper = vgk / rseries + 1e-6
    return brentq(residual, 0.0, upper, xtol=1e-15)


def solve_phase(vin, guess):
    """Solve plate, grid, cathode and feedback KCL simultaneously."""
    q1, q2, q3 = line.Q1, line.Q2, line.Q3
    def residual(x):
        vk1, vk3, i1, i2, vk2, vg3 = x
        delta_k1 = vk1 - q1["vk"]
        output = vk3 - q3["vk"]
        vp1 = line.BPLUS_GAIN - i1 * line.RA
        vg2 = vp1 - q1["vp"]
        vp2 = line.BPLUS_GAIN - i2 * line.RA

        ig = grid_current(vg3 - vk3)
        i_stop = (vp2 - q2["vp"] - (vg3 - line.VG_FOLLOWER_DC)) / R_GRID_STOPPER
        ip1 = line.triode_current(vp1 - vk1, vin - vk1)
        ip2 = line.triode_current(vp2 - vk2, vg2 - vk2)
        i3 = line.triode_current(line.BPLUS_FOLLOWER - vk3, vg3 - vk3)

        # First-stage cathode/feedback KCL and plate-current constitutive law.
        f1 = ((i1 - q1["i"]) - delta_k1 / line.RK_GAIN
              - (delta_k1 - output) / line.R_FEEDBACK)
        f1_plate = i1 - ip1

        # Second-stage plate KCL includes current delivered through the
        # interstage coupling capacitor, external stopper and internal grid diode.
        f2_plate = i2 - ip2 - i_stop
        f2_cathode = vk2 / line.RK_GAIN - ip2 - ig

        # Follower cathode KCL includes both plate and grid current.
        f3 = ((i3 + ig - q3["i"]) - output / line.RK_FOLLOWER
              - output / line.R_OUTPUT_STAGE_INPUT
              - (output - delta_k1) / line.R_FEEDBACK)

        # External grid-node KCL: stopper current = 1 Mohm return + diode current.
        f_grid = i_stop - (vg3 - line.VG_FOLLOWER_DC) / R_GRID_RETURN - ig
        return [f1, f1_plate, f2_plate, f2_cathode, f3, f_grid]

    lower = [D026_VK1_BOUNDS[0], 40.0, 1e-10, 1e-10, 0.0, GRID_NODE_BOUNDS[0]]
    upper = [D026_VK1_BOUNDS[1], 140.0, 0.01, 0.02, 120.0, GRID_NODE_BOUNDS[1]]
    sol = least_squares(
        residual, guess, bounds=(lower, upper),
        xtol=1e-11, ftol=1e-11, gtol=1e-11,
        max_nfev=500, x_scale="jac"
    )
    error = float(np.linalg.norm(residual(sol.x)))
    if error > 1e-8:
        raise RuntimeError(
            f"phase solve failed: x={sol.x}; residual={residual(sol.x)}; "
            f"status={sol.message}"
        )

    vk1, vk3, i1, i2, vk2, vg3 = sol.x
    output = vk3 - q3["vk"]
    vp1 = line.BPLUS_GAIN - i1 * line.RA
    vp2 = line.BPLUS_GAIN - i2 * line.RA
    ig = grid_current(vg3 - vk3)
    ip2 = line.triode_current(vp2 - vk2, vp1 - q1["vp"] - vk2)
    i3 = line.triode_current(line.BPLUS_FOLLOWER - vk3, vg3 - vk3)
    return {
        "output": output, "vk1": vk1, "vk2": vk2, "vk3": vk3,
        "i1": i1, "i2": i2, "i3": i3, "ig": ig,
        "vp1": vp1, "vp2": vp2, "vg3": vg3,
        "vgk1": vin - vk1, "vgk3": vg3 - vk3,
        "residual_norm_A": error,
    }


def harmonic_thd(signal):
    spectrum = np.fft.rfft(signal) / len(signal)
    harmonics = np.array([sqrt(2.0) * abs(spectrum[h]) for h in range(1, 11)])
    return 100.0 * sqrt(float(np.sum(harmonics[1:] ** 2))) / harmonics[0]


def run_case(source_vrms, samples):
    source_to_d026 = REFERENCE_D026_INPUT / REFERENCE_SOURCE
    input_rms = source_vrms * source_to_d026
    input_peak = input_rms * sqrt(2.0)
    phase = 2.0 * pi * np.arange(samples) / samples
    line_output = np.empty(samples)
    rows = []
    guess = [line.Q1["vk"], line.Q3["vk"], line.Q1["i"],
             line.Q2["i"], line.Q2["vk"], line.VG_FOLLOWER_DC]
    for index, angle in enumerate(phase):
        point = solve_phase(input_peak * np.sin(angle), guess)
        guess = [point["vk1"], point["vk3"], point["i1"],
                 point["i2"], point["vk2"], point["vg3"]]
        line_output[index] = point["output"]
        rows.append(point)

    # Existing D-026 output coupling capacitor blocks DC before parallel ECC99.
    grid_ac = line_output - np.mean(line_output)
    rca_output, ecc_grid, ecc_cathode, ecc_current = cascade.output_stage_from_grid(grid_ac)
    ecc_vgk = ecc_grid - ecc_cathode
    ecc_vpk = cascade.ecc.BPLUS - ecc_cathode
    ecc_pd = ecc_vpk * ecc_current

    return {
        "source_vrms": source_vrms,
        "d026_input_vrms": input_rms,
        "d026_output_vrms": float(np.sqrt(np.mean(line_output ** 2))),
        "d026_thd_percent": harmonic_thd(line_output),
        "rca_output_vrms": float(np.sqrt(np.mean(rca_output ** 2))),
        "rca_thd_percent": harmonic_thd(rca_output),
        "d026_vgk3_min_V": min(p["vgk3"] for p in rows),
        "d026_vgk3_max_V": max(p["vgk3"] for p in rows),
        "grid_current_positive_fraction": float(np.mean([p["ig"] > 1e-12 for p in rows])),
        "grid_current_peak_A": max(p["ig"] for p in rows),
        "grid_current_average_A": float(np.mean([p["ig"] for p in rows])),
        "grid_node_min_V": min(p["vg3"] for p in rows),
        "grid_node_max_V": max(p["vg3"] for p in rows),
        "ecc99_vgk_min_V": float(ecc_vgk.min()),
        "ecc99_vgk_max_V": float(ecc_vgk.max()),
        "ecc99_plate_power_avg_W_per_section": float(ecc_pd.mean()),
        "ecc99_plate_power_max_W_per_section": float(ecc_pd.max()),
        "max_kcl_residual_A": max(p["residual_norm_A"] for p in rows),
    }


def main():
    print("D-026/ECC99 COUPLED KOREN GRID-CURRENT CASCADE — ANALYTICAL, NOT SPICE")
    print(f"External grid stopper={R_GRID_STOPPER:.0f} ohm; grid return={R_GRID_RETURN:.0f} ohm")
    print(f"Internal RGI={RGI:.0f} ohm; diode IS={IS:g} A; VT={VT:.5f} V")
    for label, source in CASES:
        print(f"\n{label}: source={source:.4f} V RMS")
        previous = None
        for samples in PHASE_COUNTS:
            result = run_case(source, samples)
            print(
                f" {samples} phases: D026={result['d026_output_vrms']:.9f} V RMS, "
                f"H2-H10={result['d026_thd_percent']:.9f}%; "
                f"RCA={result['rca_output_vrms']:.9f} V RMS, "
                f"H2-H10={result['rca_thd_percent']:.9f}%"
            )
            print(
                f"  D026 follower Vgk={result['d026_vgk3_min_V']:.6f}.."
                f"{result['d026_vgk3_max_V']:.6f} V; "
                f"Ig peak={result['grid_current_peak_A']*1e6:.6f} uA; "
                f"positive-grid phase fraction={100*result['grid_current_positive_fraction']:.4f}%"
            )
            print(
                f"  ECC99 Vgk={result['ecc99_vgk_min_V']:.6f}.."
                f"{result['ecc99_vgk_max_V']:.6f} V; "
                f"Pa avg/max={result['ecc99_plate_power_avg_W_per_section']:.6f}/"
                f"{result['ecc99_plate_power_max_W_per_section']:.6f} W/section; "
                f"max KCL residual={result['max_kcl_residual_A']:.3e} A"
            )
            if previous is not None:
                print(
                    f"  2048-1024 deltas: RCA RMS="
                    f"{result['rca_output_vrms']-previous['rca_output_vrms']:+.3e} V; "
                    f"THD={result['rca_thd_percent']-previous['rca_thd_percent']:+.3e} percentage points"
                )
            previous = result
    print("\nGrid-current branch is a generic third-party Koren diode approximation.")
    print("No SPICE/transient simulation, tube-spread validation, physical measurement or safety validation.")


if __name__ == "__main__":
    main()
