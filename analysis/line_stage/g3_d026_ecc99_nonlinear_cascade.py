#!/usr/bin/env python3
"""Quasi-static nonlinear cascade of D-026 ECC83 line stage and RCA ECC99 stage.

The D-026 output load is changed to the proposed 1 MOhm ECC99 grid return.
The line-stage output waveform (including its harmonics) is fed point-by-point
to the parallel-ECC99 output-stage Koren solver. Tone/T-pad/E88CC are linear;
their 1 kHz source-level allocation is obtained from the integrated MNA.
This is a phase-domain calculation, NOT SPICE or physical validation.
"""
from math import sqrt
import sys
from pathlib import Path
import numpy as np
from scipy.optimize import brentq

import ecc83_global_feedback_line_stage_screen as line

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "rca"))
import ecc99_parallel_cathode_follower_screen as ecc
import g3_tone_d026_ecc99_integrated_mna_rev0_2 as ac

# Proposed D-026-to-ECC99 input load; the actual 1 kHz input is approximately
# 998 kOhm, so the 1 MOhm resistive nonlinear load is an adequate 1 kHz screen.
line.R_OUTPUT_STAGE_INPUT = 1.0e6

T_PAD_GAIN = 0.5
E88_BUFFER_GAIN = 0.959813452183423
ECC99_PLATE_DISSIPATION_SCREEN_W = 3.5  # conservative JJ datasheet-copy value
N_ROOT = 1024
N_VERIFY = 2048


def output_stage_from_grid(grid_ac):
    """Solve the two parallel ECC99 sections for each arbitrary grid phase."""
    grid = ecc.VG_REF + grid_ac
    output = np.empty(len(grid))
    current = np.empty(len(grid))
    cathode = np.empty(len(grid))
    conductance = 1.0 / ecc.RK_COMMON + 1.0 / ecc.RLOAD
    for index, vg in enumerate(grid):
        def residual(ia):
            node = (2.0 * ia + ecc.VOUT_Q / ecc.RLOAD) / conductance
            vk = node + ia * ecc.RBALLAST
            return ecc.triode_current(ecc.BPLUS - vk, vg - vk) - ia
        ia = brentq(residual, 1e-10, 0.20)
        node = (2.0 * ia + ecc.VOUT_Q / ecc.RLOAD) / conductance
        vk = node + ia * ecc.RBALLAST
        output[index] = node - ecc.VOUT_Q
        current[index] = ia
        cathode[index] = vk
    return output, grid, cathode, current


def cascade(input_peak, samples):
    line_output, line_rows = line.waveform(input_peak, samples)
    # D-026 220 uF output capacitor blocks any residual DC before ECC99 grid.
    grid_ac = line_output - np.mean(line_output)
    output, grid, cathode, current = output_stage_from_grid(grid_ac)
    return line_output, line_rows, output, grid, cathode, current


def harmonic_rms(signal, maximum=10):
    spectrum = np.fft.rfft(signal) / len(signal)
    return np.array([sqrt(2.0) * abs(spectrum[h])
                     for h in range(1, maximum + 1)])


def thd_percent(signal):
    h = harmonic_rms(signal, 10)
    return 100.0 * sqrt(float(np.sum(h[1:]**2))) / h[0], h


def source_to_line_grid_gain():
    scenario = dict(grid_stopper=1e3, node_stray=5e-12,
                    output_stage_stray=5e-12)
    y, rhs, _, _ = ac.build_matrix(
        1e3, 0.5, 0.5, scenario, True, True, 1.0
    )
    solution = np.linalg.solve(y, rhs)
    return abs(solution[ac.G1])


def solve_level(target_rms):
    estimate_peak = target_rms / (13.55 * 0.932) * sqrt(2.0)

    def error(input_peak):
        output = cascade(input_peak, N_ROOT)[2]
        return np.sqrt(np.mean(output**2)) - target_rms

    input_peak = brentq(
        error, estimate_peak * 0.8, estimate_peak * 1.2, xtol=1e-10
    )
    return input_peak


def analyse(target_rms):
    input_peak = solve_level(target_rms)
    line_out, line_rows, output, grid, cathode, current = cascade(
        input_peak, N_ROOT
    )
    line_thd, line_h = thd_percent(line_out)
    cascade_thd, cascade_h = thd_percent(output)

    line_in_rms = input_peak / sqrt(2.0)
    line_out_rms = float(np.sqrt(np.mean(line_out**2)))
    output_rms = float(np.sqrt(np.mean(output**2)))
    h_grid = source_to_line_grid_gain()
    source_input_rms = line_in_rms / (T_PAD_GAIN * E88_BUFFER_GAIN * h_grid)

    p1 = np.array([(p["vp1"]-p["vk1"])*p["i1"] for p in line_rows])
    p2 = np.array([(p["vp2"]-p["vk2"])*p["i2"] for p in line_rows])
    p3 = np.array([(line.BPLUS_FOLLOWER-p["vk3"])*p["i3"] for p in line_rows])
    rk3 = np.array([p["vk3"]**2/line.RK_FOLLOWER for p in line_rows])

    common_cathode = cathode - current * ecc.RBALLAST
    p_common = common_cathode**2 / ecc.RK_COMMON
    p_ballast = current**2 * ecc.RBALLAST
    p_plate = (ecc.BPLUS - cathode) * current

    # 2048-point repeat at the same input peak: numerical sampling cross-check.
    _, _, output_hi, _, _, _ = cascade(input_peak, N_VERIFY)
    hi_rms = float(np.sqrt(np.mean(output_hi**2)))
    hi_thd, hi_h = thd_percent(output_hi)

    return {
        "target": target_rms, "input_peak": input_peak,
        "line_in_rms": line_in_rms, "line_out_rms": line_out_rms,
        "output_rms": output_rms, "source_input_rms": source_input_rms,
        "line_thd": line_thd, "cascade_thd": cascade_thd,
        "line_harmonics": line_h, "cascade_harmonics": cascade_h,
        "line_rows": line_rows, "grid": grid, "cathode": cathode,
        "current": current, "common_cathode": common_cathode,
        "line_p1_avg": float(p1.mean()), "line_p1_max": float(p1.max()),
        "line_p2_avg": float(p2.mean()), "line_p2_max": float(p2.max()),
        "line_p3_avg": float(p3.mean()), "line_p3_max": float(p3.max()),
        "line_rk3_avg": float(rk3.mean()), "line_rk3_max": float(rk3.max()),
        "ecc99_vgk_range": (float((grid-cathode).min()), float((grid-cathode).max())),
        "ecc99_vpk_range": (float((ecc.BPLUS-cathode).min()), float((ecc.BPLUS-cathode).max())),
        "ecc99_current_range_mA": (float(current.min()*1e3), float(current.max()*1e3)),
        "ecc99_plate_power_avg": float(p_plate.mean()),
        "ecc99_plate_power_max": float(p_plate.max()),
        "ecc99_common_node_range": (float(common_cathode.min()), float(common_cathode.max())),
        "ecc99_common_resistor_power_avg": float(p_common.mean()),
        "ecc99_common_resistor_power_max": float(p_common.max()),
        "ecc99_ballast_power_avg": float(p_ballast.mean()),
        "ecc99_ballast_power_max": float(p_ballast.max()),
        "verify_rms": hi_rms, "verify_thd": hi_thd,
    }


def main():
    print("D-026 ECC83 + parallel ECC99 RCA nonlinear cascade — NOT SPICE")
    print(f"D-026 output load in nonlinear solver: {line.R_OUTPUT_STAGE_INPUT/1e3:.1f} kOhm")
    print(f"ECC99 Q: Ia/section={ecc.IQ*1e3:.4f} mA, "
          f"Vpk={ecc.VPKQ:.3f} V, Vgk={ecc.VGKQ:.3f} V")
    for target in (1.0, 5.0):
        r = analyse(target)
        print(f"\nRCA output target {target:.1f} V RMS into 10 kOhm")
        print(f"  D-026 input: {r['line_in_rms']:.6f} V RMS")
        print(f"  D-026 output / ECC99 grid drive: {r['line_out_rms']:.6f} V RMS")
        print(f"  required source input at max volume, flat tone: {r['source_input_rms']:.6f} V RMS")
        print(f"  D-026-only H2-H10 THD: {r['line_thd']:.6f} %")
        print(f"  cascaded RCA H2-H10 THD: {r['cascade_thd']:.6f} %")
        print(f"  2048-point repeat: output={r['verify_rms']:.9f} V RMS, "
              f"THD={r['verify_thd']:.9f} %")
        print(f"  D-026 stage-1 plate range: "
              f"{min(p['vp1'] for p in r['line_rows']):.3f}.."
              f"{max(p['vp1'] for p in r['line_rows']):.3f} V")
        print(f"  D-026 stage-2 plate range: "
              f"{min(p['vp2'] for p in r['line_rows']):.3f}.."
              f"{max(p['vp2'] for p in r['line_rows']):.3f} V")
        print(f"  D-026 follower cathode range: "
              f"{min(p['vk3'] for p in r['line_rows']):.3f}.."
              f"{max(p['vk3'] for p in r['line_rows']):.3f} V")
        print(f"  D-026 average/peak plate dissipation: "
              f"Q1={r['line_p1_avg']:.4f}/{r['line_p1_max']:.4f} W, "
              f"Q2={r['line_p2_avg']:.4f}/{r['line_p2_max']:.4f} W, "
              f"follower={r['line_p3_avg']:.4f}/{r['line_p3_max']:.4f} W")
        print(f"  D-026 follower cathode resistor average/peak power: "
              f"{r['line_rk3_avg']:.4f}/{r['line_rk3_max']:.4f} W")
        print(f"  ECC99 Vgk range: {r['ecc99_vgk_range'][0]:.3f}.."
              f"{r['ecc99_vgk_range'][1]:.3f} V")
        print(f"  ECC99 Vpk range: {r['ecc99_vpk_range'][0]:.3f}.."
              f"{r['ecc99_vpk_range'][1]:.3f} V")
        print(f"  ECC99 current/section: {r['ecc99_current_range_mA'][0]:.3f}.."
              f"{r['ecc99_current_range_mA'][1]:.3f} mA")
        print(f"  ECC99 average/peak plate dissipation/section: "
              f"{r['ecc99_plate_power_avg']:.4f}/{r['ecc99_plate_power_max']:.4f} W "
              f"(average screen limit {ECC99_PLATE_DISSIPATION_SCREEN_W:.1f} W)")
        print(f"  ECC99 common 2.8 kOhm resistor average/peak power: "
              f"{r['ecc99_common_resistor_power_avg']:.4f}/"
              f"{r['ecc99_common_resistor_power_max']:.4f} W "
              f"(10 W rating class proposed)")
        print(f"  ECC99 22 ohm ballast average/peak power/section: "
              f"{r['ecc99_ballast_power_avg']:.5f}/"
              f"{r['ecc99_ballast_power_max']:.5f} W")

    print("\nNo grid current, tube spread, ageing, parasitics, noise, PSU/heater coupling, "
          "SPICE simulation, physical measurement or safety review is included.")


if __name__ == "__main__":
    main()
