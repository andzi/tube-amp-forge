#!/usr/bin/env python3
"""Rerun the four corrected D-026/ECC99 source-level cases.

Quasi-static Koren phase-domain calculation; NOT SPICE or physical validation.
Uses the existing project D-026 and parallel-ECC99 calculation modules.
"""
from math import sqrt
import sys
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve()
sys.path.insert(0, str(HERE.parents[1] / "line_stage"))
sys.path.insert(0, str(HERE.parents[1] / "rca"))
import ecc83_global_feedback_line_stage_screen as line
import ecc99_parallel_cathode_follower_screen as ecc
import g3_d026_ecc99_nonlinear_cascade as cascade

# Corrected complete-MM-interface 5x phono outputs, V RMS at 1 kHz.
CASES = (
    ("DL-103 / 1:16 / 100 ohm", 1.9951),
    ("Quintet Red / 1:16 / 40 ohm", 3.7624),
    ("Quintet Red / 1:16 / 100 ohm", 4.3080),
    ("Quintet Red / 1:32 / 40 ohm", 7.8854),
)
REFERENCE_SOURCE = 1.746541
REFERENCE_RCA = 5.0
PHASE_COUNTS = (1024, 2048)


def run_case(source_vrms, samples):
    # The existing combined tone/D-026 MNA gain is independently fixed by
    # the project's reference source and D-026 input: 0.395661/1.746541.
    source_to_d026 = 0.395661 / REFERENCE_SOURCE
    d026_input_rms = source_vrms * source_to_d026
    input_peak = d026_input_rms * sqrt(2.0)
    line_output, line_rows, rca_output, grid, cathode, current = (
        cascade.cascade(input_peak, samples)
    )
    h_line = cascade.harmonic_rms(line_output, 10)
    h_rca = cascade.harmonic_rms(rca_output, 10)
    line_thd = 100.0 * sqrt(float(np.sum(h_line[1:]**2))) / h_line[0]
    rca_thd = 100.0 * sqrt(float(np.sum(h_rca[1:]**2))) / h_rca[0]
    plate_p = (ecc.BPLUS - cathode) * current
    return {
        "d026_input": float(np.sqrt(np.mean(np.full(samples, d026_input_rms**2)))),
        "d026_output": float(np.sqrt(np.mean(line_output**2))),
        "rca_output": float(np.sqrt(np.mean(rca_output**2))),
        "line_thd": line_thd,
        "rca_thd": rca_thd,
        "vgk_min": float((grid-cathode).min()),
        "vgk_max": float((grid-cathode).max()),
        "vpk_min": float((ecc.BPLUS-cathode).min()),
        "vpk_max": float((ecc.BPLUS-cathode).max()),
        "ia_min_mA": float(current.min()*1e3),
        "ia_max_mA": float(current.max()*1e3),
        "plate_power_avg_W": float(plate_p.mean()),
        "plate_power_peak_W": float(plate_p.max()),
    }


def main():
    print("CORRECTED D-026/ECC99 CASCADE — ANALYTICAL, NOT SPICE")
    print("Source-to-D-026 gain:", 0.395661 / REFERENCE_SOURCE)
    print("Reference source:", REFERENCE_SOURCE, "V RMS")
    for label, source in CASES:
        print(f"\\n{label}: source={source:.4f} V RMS")
        previous = None
        for samples in PHASE_COUNTS:
            try:
                result = run_case(source, samples)
            except Exception as exc:
                print(f"  {samples} phases: NO SOLUTION ({type(exc).__name__}: {exc})")
                previous = None
                break
            print(f"  {samples} phases: D026 in={result['d026_input']:.6f} V RMS; "
                  f"D026 out={result['d026_output']:.6f} V RMS; "
                  f"RCA={result['rca_output']:.6f} V RMS; "
                  f"THD={result['rca_thd']:.8f}%")
            if previous is not None:
                print("    delta from prior sample count:",
                      f"RCA={result['rca_output']-previous['rca_output']:.3g} V,",
                      f"THD={result['rca_thd']-previous['rca_thd']:.3g} percentage points")
            previous = result
        if previous is not None:
            print("  ECC99 Vgk:", previous["vgk_min"], "..", previous["vgk_max"], "V")
            print("  ECC99 Vpk:", previous["vpk_min"], "..", previous["vpk_max"], "V")
            print("  ECC99 current:", previous["ia_min_mA"], "..",
                  previous["ia_max_mA"], "mA/section")
            print("  ECC99 plate dissipation avg/peak:",
                  previous["plate_power_avg_W"], "/", previous["plate_power_peak_W"], "W/section")

    # Baseline regression against the already documented 5 V RCA reference.
    baseline = run_case(REFERENCE_SOURCE, 2048)
    print("\\nREFERENCE REGRESSION:", baseline["rca_output"], "V RMS RCA;",
          baseline["rca_thd"], "% H2-H10 THD")
    print("No SPICE, physical measurement, transformer characterization, or safety validation.")


if __name__ == "__main__":
    main()
