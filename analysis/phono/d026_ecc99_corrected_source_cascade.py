#!/usr/bin/env python3
"""Corrected-source D-026/ECC99 quasi-static phase-domain cascade.

The original D-026 solver bounded its first cathode node at +0.1 V. That
artificial numerical bound prevents the C4 negative-swing solution. This
script repeats the existing Koren equations with a -1.0 V lower bound and
phase-to-phase continuation. It also checks every modeled grid/cathode
trajectory for positive-grid operation, which the Koren model does not
represent as grid current.

This is analytical quasi-static calculation, NOT SPICE or hardware validation.
"""
from math import sqrt, pi
import sys
from pathlib import Path
import numpy as np
from scipy.optimize import brentq, least_squares

HERE = Path(__file__).resolve()
sys.path.insert(0, str(HERE.parents[1] / "line_stage"))
sys.path.insert(0, str(HERE.parents[1] / "rca"))
import ecc83_global_feedback_line_stage_screen as line
import ecc99_parallel_cathode_follower_screen as ecc
import g3_d026_ecc99_nonlinear_cascade as cascade

# Match the existing integrated D-026/ECC99 cascade configuration.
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
D026_VK1_LOWER_BOUND = -1.0


def solve_d026_phase(vin, guess):
    """Same D-026 equations as line.solve_phase, with expanded Vk1 domain."""
    q1, q2, q3 = line.Q1, line.Q2, line.Q3

    def residual(nodes):
        vk1, vk3 = nodes
        delta_k1 = vk1 - q1["vk"]
        output = vk3 - q3["vk"]
        i1 = line.current_for_plate(vin, vk1)
        vp1 = line.BPLUS_GAIN - i1 * line.RA
        vg2 = vp1 - q1["vp"]
        vk2 = brentq(
            lambda vk: line.triode_current(
                line.BPLUS_GAIN - (vk / line.RK_GAIN) * line.RA - vk,
                vg2 - vk
            ) - vk / line.RK_GAIN,
            0.0, 120.0
        )
        i2 = vk2 / line.RK_GAIN
        vp2 = line.BPLUS_GAIN - i2 * line.RA
        vg3 = line.VG_FOLLOWER_DC + (vp2 - q2["vp"])
        i3 = line.triode_current(line.BPLUS_FOLLOWER - vk3, vg3 - vk3)
        f1 = ((i1 - q1["i"]) - delta_k1 / line.RK_GAIN
              - (delta_k1 - output) / line.R_FEEDBACK)
        f3 = ((i3 - q3["i"]) - output / line.RK_FOLLOWER
              - output / line.R_OUTPUT_STAGE_INPUT
              - (output - delta_k1) / line.R_FEEDBACK)
        return [f1, f3]

    guess = [
        max(D026_VK1_LOWER_BOUND + 1e-8, min(10.0 - 1e-8, guess[0])),
        max(40.0 + 1e-8, min(140.0 - 1e-8, guess[1])),
    ]
    solution = least_squares(
        residual, guess,
        bounds=([D026_VK1_LOWER_BOUND, 40.0], [10.0, 140.0]),
        xtol=1e-12, ftol=1e-12, gtol=1e-12,
        max_nfev=200, x_scale="jac"
    )
    error = float(np.linalg.norm(residual(solution.x)))
    if error > 1e-8:
        raise RuntimeError(
            f"D-026 phase solve failed: nodes={solution.x}; "
            f"residual={residual(solution.x)}"
        )

    vk1, vk3 = solution.x
    output = vk3 - q3["vk"]
    i1 = line.current_for_plate(vin, vk1)
    vp1 = line.BPLUS_GAIN - i1 * line.RA
    vg2 = vp1 - q1["vp"]
    vk2 = brentq(
        lambda vk: line.triode_current(
            line.BPLUS_GAIN - (vk / line.RK_GAIN) * line.RA - vk,
            vg2 - vk
        ) - vk / line.RK_GAIN,
        0.0, 120.0
    )
    i2 = vk2 / line.RK_GAIN
    vp2 = line.BPLUS_GAIN - i2 * line.RA
    vg3 = line.VG_FOLLOWER_DC + (vp2 - q2["vp"])
    i3 = line.triode_current(line.BPLUS_FOLLOWER - vk3, vg3 - vk3)
    return {
        "output": output, "vk1": vk1, "vk2": vk2, "vk3": vk3,
        "i1": i1, "i2": i2, "i3": i3,
        "vp1": vp1, "vp2": vp2, "vg3": vg3,
        "vgk1": vin - vk1,
        "vgk2": vg2 - vk2,
        "vgk3": vg3 - vk3,
    }


def run_case(source_vrms, samples):
    source_to_d026 = REFERENCE_D026_INPUT / REFERENCE_SOURCE
    d026_input_rms = source_vrms * source_to_d026
    input_peak = d026_input_rms * sqrt(2.0)
    phase = 2.0 * pi * np.arange(samples) / samples
    line_output = np.empty(samples)
    line_rows = []
    guess = [line.Q1["vk"], line.Q3["vk"]]

    # Continuation in phase order avoids repeatedly starting at the Q point.
    for index, angle in enumerate(phase):
        vin = input_peak * np.sin(angle)
        point = solve_d026_phase(vin, guess)
        guess = [point["vk1"], point["vk3"]]
        line_output[index] = point["output"]
        line_rows.append(point)

    # Existing D-026 output coupling capacitor removes the waveform DC term.
    grid_ac = line_output - np.mean(line_output)
    rca_output, ecc_grid, ecc_cathode, ecc_current = (
        cascade.output_stage_from_grid(grid_ac)
    )
    h_line = cascade.harmonic_rms(line_output, 10)
    h_rca = cascade.harmonic_rms(rca_output, 10)
    line_thd = 100.0 * sqrt(float(np.sum(h_line[1:]**2))) / h_line[0]
    rca_thd = 100.0 * sqrt(float(np.sum(h_rca[1:]**2))) / h_rca[0]
    ecc_vgk = ecc_grid - ecc_cathode
    ecc_vpk = ecc.BPLUS - ecc_cathode
    ecc_plate_power = ecc_vpk * ecc_current
    d026_vgk3 = np.array([p["vgk3"] for p in line_rows])

    return {
        "d026_input_rms": d026_input_rms,
        "d026_output_rms": float(np.sqrt(np.mean(line_output**2))),
        "rca_output_rms": float(np.sqrt(np.mean(rca_output**2))),
        "line_thd_percent": line_thd,
        "rca_thd_percent": rca_thd,
        "d026_vk1_range": (
            min(p["vk1"] for p in line_rows),
            max(p["vk1"] for p in line_rows)),
        "d026_vgk1_range": (
            min(p["vgk1"] for p in line_rows),
            max(p["vgk1"] for p in line_rows)),
        "d026_vgk2_range": (
            min(p["vgk2"] for p in line_rows),
            max(p["vgk2"] for p in line_rows)),
        "d026_vgk3_range": (
            float(d026_vgk3.min()), float(d026_vgk3.max())),
        "d026_vgk3_positive_fraction": float(np.mean(d026_vgk3 > 0.0)),
        "d026_vp1_range": (
            min(p["vp1"] for p in line_rows),
            max(p["vp1"] for p in line_rows)),
        "d026_vp2_range": (
            min(p["vp2"] for p in line_rows),
            max(p["vp2"] for p in line_rows)),
        "d026_vk3_range": (
            min(p["vk3"] for p in line_rows),
            max(p["vk3"] for p in line_rows)),
        "ecc99_vgk_range": (
            float(ecc_vgk.min()), float(ecc_vgk.max())),
        "ecc99_vpk_range": (
            float(ecc_vpk.min()), float(ecc_vpk.max())),
        "ecc99_current_range_mA": (
            float(ecc_current.min() * 1e3),
            float(ecc_current.max() * 1e3)),
        "ecc99_plate_power_avg_W": float(ecc_plate_power.mean()),
        "ecc99_plate_power_max_W": float(ecc_plate_power.max()),
        "d026_output": line_output,
        "rca_output": rca_output,
    }


def main():
    print("CORRECTED D-026/ECC99 CASCADE — ANALYTICAL, NOT SPICE")
    print("Source-to-D-026 gain:", REFERENCE_D026_INPUT / REFERENCE_SOURCE)
    print("D-026 output-stage input load:", line.R_OUTPUT_STAGE_INPUT, "ohm")
    print("Expanded first cathode lower bound:", D026_VK1_LOWER_BOUND, "V")
    for label, source in CASES:
        print(f"\\n{label}: source={source:.4f} V RMS")
        previous = None
        for samples in PHASE_COUNTS:
            result = run_case(source, samples)
            positive_grid = result["d026_vgk3_range"][1] > 0.0
            print(
                f"  {samples} phases: D026 in={result['d026_input_rms']:.6f} V RMS; "
                f"D026 out={result['d026_output_rms']:.6f} V RMS; "
                f"RCA model={result['rca_output_rms']:.6f} V RMS; "
                f"RCA H2-H10={result['rca_thd_percent']:.8f}%"
            )
            print("    D-026 follower Vgk range:",
                  result["d026_vgk3_range"], "V; positive-grid fraction:",
                  result["d026_vgk3_positive_fraction"])
            print("    ECC99 Vgk/Vpk:",
                  result["ecc99_vgk_range"], result["ecc99_vpk_range"], "V")
            print("    ECC99 Ia range:",
                  result["ecc99_current_range_mA"], "mA/section; plate Pd avg/max:",
                  result["ecc99_plate_power_avg_W"],
                  result["ecc99_plate_power_max_W"], "W/section")
            print("    DISPOSITION:",
                  "MODEL EXTRAPOLATION — positive grid voltage; grid current omitted"
                  if positive_grid else "within negative-grid Koren model domain")
            if previous is not None:
                print("    delta vs prior phase count:",
                      result["rca_output_rms"] - previous["rca_output_rms"], "V RMS;",
                      result["rca_thd_percent"] - previous["rca_thd_percent"],
                      "percentage points THD")
            previous = result

    baseline = run_case(REFERENCE_SOURCE, 2048)
    print("\\nReference regression:",
          baseline["rca_output_rms"], "V RMS RCA;",
          baseline["rca_thd_percent"], "% H2-H10")
    print("No SPICE, transformer measurement, hardware test or safety validation.")


if __name__ == "__main__":
    main()
