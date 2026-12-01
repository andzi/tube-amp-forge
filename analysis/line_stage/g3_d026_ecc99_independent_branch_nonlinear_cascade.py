#!/usr/bin/env python3
"""Nonlinear D-026 + independent-cathode ECC99 RCA cascade at 1 kHz.

The passive tone network, T-pad and E88CC buffer are linear and their input
allocation is taken from the integrated independent-branch MNA. D-026 uses
the project's quasi-static Koren phase solver with 975 kohm ECC99 grid load.
The two ECC99 sections are solved independently with 5.6 kohm cathode
resistors and 22 ohm / 470 uF output branches. This is NOT SPICE.
"""
from math import sqrt
import sys
from pathlib import Path
import numpy as np
from scipy.optimize import brentq

import ecc83_global_feedback_line_stage_screen as line
import g3_tone_d026_ecc99_independent_branch_mna as ac

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "rca"))
import ecc99_independent_cathode_branch_proposal as ecc

# The two 1.95 Mohm grid returns in parallel form 975 kohm per channel.
line.R_OUTPUT_STAGE_INPUT = 975e3

T_PAD_GAIN = 0.5
E88_BUFFER_GAIN = 0.959813452183423
RCA_LOAD = 10e3
BRANCH_COUNT = 2
BRANCH_LOAD = RCA_LOAD * BRANCH_COUNT
N_ROOT = 1024
N_VERIFY = 2048
ECC99_PLATE_DISSIPATION_SCREEN_W = 3.5


def output_stage_from_grid(grid_ac, qp):
    """Solve both identical independent cathode branches at every phase."""
    grid = ecc.VREF + grid_ac
    output = np.empty(len(grid))
    cathode = np.empty(len(grid))
    current = np.empty(len(grid))
    vkq = qp["vk"]
    for index, vg in enumerate(grid):
        def residual(vk):
            ia = ecc.triode_current(ecc.BPLUS - vk, vg - vk)
            return (ia - vk / ecc.RK_SECTION
                    - (vk - vkq) / (BRANCH_LOAD + ecc.RISO))
        vk = brentq(
            residual,
            max(1.0, vkq - 40.0),
            min(ecc.BPLUS - 1.0, vkq + 40.0)
        )
        ia = ecc.triode_current(ecc.BPLUS - vk, vg - vk)
        output[index] = (vk - vkq) * BRANCH_LOAD / (BRANCH_LOAD + ecc.RISO)
        cathode[index] = vk
        current[index] = ia
    return output, grid, cathode, current


def cascade(input_peak, samples, qp):
    line_output, line_rows = line.waveform(input_peak, samples)
    # D-026 220 uF output coupling capacitor removes the nonlinear DC component.
    grid_ac = line_output - np.mean(line_output)
    output, grid, cathode, current = output_stage_from_grid(grid_ac, qp)
    return line_output, line_rows, output, grid, cathode, current, grid_ac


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
    return abs(np.linalg.solve(y, rhs)[ac.G1])


def solve_level(target_rms, qp):
    estimate_peak = target_rms / (13.55 * 0.95) * sqrt(2.0)

    def error(input_peak):
        output = cascade(input_peak, N_ROOT, qp)[2]
        return np.sqrt(np.mean(output**2)) - target_rms

    input_peak = brentq(
        error, estimate_peak * 0.7, estimate_peak * 1.3, xtol=1e-10
    )
    return input_peak


def analyse(target_rms, qp, h_grid):
    input_peak = solve_level(target_rms, qp)
    line_out, line_rows, output, grid, cathode, current, grid_ac = cascade(
        input_peak, N_ROOT, qp
    )
    line_thd, line_h = thd_percent(line_out)
    cascade_thd, cascade_h = thd_percent(output)

    line_in_rms = input_peak / sqrt(2.0)
    line_out_rms = float(np.sqrt(np.mean(line_out**2)))
    output_rms = float(np.sqrt(np.mean(output**2)))
    source_input_rms = line_in_rms / (T_PAD_GAIN * E88_BUFFER_GAIN * h_grid)

    p1 = np.array([(p["vp1"]-p["vk1"])*p["i1"] for p in line_rows])
    p2 = np.array([(p["vp2"]-p["vk2"])*p["i2"] for p in line_rows])
    p3 = np.array([(line.BPLUS_FOLLOWER-p["vk3"])*p["i3"] for p in line_rows])
    rk3 = np.array([p["vk3"]**2/line.RK_FOLLOWER for p in line_rows])
    p_ecc99 = (ecc.BPLUS - cathode) * current
    p_rk_ecc99 = cathode**2 / ecc.RK_SECTION

    _, _, output_hi, _, _, _, _ = cascade(input_peak, N_VERIFY, qp)
    hi_rms = float(np.sqrt(np.mean(output_hi**2)))
    hi_thd, hi_h = thd_percent(output_hi)

    return {
        "target": target_rms, "input_peak": input_peak,
        "line_in_rms": line_in_rms, "line_out_rms": line_out_rms,
        "output_rms": output_rms, "source_input_rms": source_input_rms,
        "line_thd": line_thd, "cascade_thd": cascade_thd,
        "line_harmonics": line_h, "cascade_harmonics": cascade_h,
        "line_rows": line_rows, "grid": grid, "grid_ac": grid_ac,
        "cathode": cathode, "current": current,
        "line_p1_avg": float(p1.mean()), "line_p1_max": float(p1.max()),
        "line_p2_avg": float(p2.mean()), "line_p2_max": float(p2.max()),
        "line_p3_avg": float(p3.mean()), "line_p3_max": float(p3.max()),
        "line_rk3_avg": float(rk3.mean()), "line_rk3_max": float(rk3.max()),
        "ecc99_vgk_range": (float((grid-cathode).min()), float((grid-cathode).max())),
        "ecc99_vpk_range": (float((ecc.BPLUS-cathode).min()), float((ecc.BPLUS-cathode).max())),
        "ecc99_current_range_mA": (float(current.min()*1e3), float(current.max()*1e3)),
        "ecc99_plate_power_avg": float(p_ecc99.mean()),
        "ecc99_plate_power_max": float(p_ecc99.max()),
        "ecc99_rk_power_avg": float(p_rk_ecc99.mean()),
        "ecc99_rk_power_max": float(p_rk_ecc99.max()),
        "verify_rms": hi_rms, "verify_thd": hi_thd,
    }


def main():
    qp = ecc.q_point()
    h_grid = source_to_line_grid_gain()
    print("D-026 ECC83 + independent-cathode ECC99 nonlinear cascade — NOT SPICE")
    print(f"D-026 ECC99 input load: {line.R_OUTPUT_STAGE_INPUT/1e3:.1f} kOhm")
    print(f"ECC99 Q/section: Ia={qp['ia']*1e3:.4f} mA, "
          f"Vk={qp['vk']:.3f} V, Vpk={qp['vpk']:.3f} V, Vgk={qp['vgk']:.3f} V")
    print(f"Source-to-D-026-grid gain at 1 kHz: {h_grid:.6f} V/V")
    print(f"ECC99 equivalent branch load per section: {BRANCH_LOAD/1e3:.1f} kOhm")
    for target in (1.0, 5.0):
        r = analyse(target, qp, h_grid)
        print(f"\\nRCA output target {target:.1f} V RMS into 10 kOhm")
        print(f"  D-026 grid input: {r['line_in_rms']:.6f} V RMS")
        print(f"  D-026 output / ECC99 grid drive: {r['line_out_rms']:.6f} V RMS")
        print(f"  required preamp source input, max volume / flat tone: {r['source_input_rms']:.6f} V RMS")
        print(f"  D-026-only H2-H10 THD: {r['line_thd']:.6f} %")
        print(f"  cascaded RCA H2-H10 THD: {r['cascade_thd']:.6f} %")
        print(f"  2048-point repeat: output={r['verify_rms']:.9f} V RMS, "
              f"THD={r['verify_thd']:.9f} %")
        print(f"  D-026 stage-1/2/follower max plate dissipation: "
              f"{r['line_p1_max']:.4f}/{r['line_p2_max']:.4f}/{r['line_p3_max']:.4f} W")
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
              f"(screen limit {ECC99_PLATE_DISSIPATION_SCREEN_W:.1f} W)")
        print(f"  ECC99 cathode resistor average/peak power: "
              f"{r['ecc99_rk_power_avg']:.4f}/{r['ecc99_rk_power_max']:.4f} W")
    print("\\nNo tube spread, grid current, ageing, parasitics, noise, PSU/heater coupling, "
          "SPICE simulation, physical measurement or safety review is included.")


if __name__ == "__main__":
    main()
