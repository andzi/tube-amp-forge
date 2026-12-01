#!/usr/bin/env python3
"""D-026 input-level feasibility screen driven by corrected MC phono outputs.

Uses the project's D-026 quasi-static Koren phase solver and its integrated
source-to-grid gain. The source is the corrected 5x phono output at 1 kHz.
A solver failure is reported as a model-domain/solution failure, not as a
measured or validated hardware clipping threshold.
"""
from math import sqrt
import numpy as np

import g3_d026_ecc99_independent_branch_nonlinear_cascade as cascade
import mm_full_chain_selectable_load_1khz_screen as phono

SAMPLES = 512
line = cascade.line
H_SOURCE_TO_D026_GRID = cascade.source_to_line_grid_gain()


def main():
    print("D-026 quasi-static feasibility screen; 1 kHz, phono 5x stress")
    print(f"Source-to-D026-grid gain: {H_SOURCE_TO_D026_GRID:.9f} V/V")
    print("Cartridge, ratio, load, phono_source_Vrms, D026_grid_Vrms, "
          "D026_output_Vrms, D026_H2-H10_THD_percent, solver_status")
    for cartridge in phono.CARTRIDGES:
        for ratio, rows in phono.LOADS.items():
            for target, added, mm in rows:
                if cartridge == "DL-103" and target == 40:
                    continue
                rext = phono.external_load(added, mm)
                grid_v, _ = phono.sut_grid_signal(cartridge, ratio, rext)
                q = line_input = None
                phono_result = cascade.line  # keep imported line module explicit
                full = __import__("mm_full_chain_1khz_screen").evaluate(
                    phono.STRESS * grid_v,
                    __import__("mm_full_chain_1khz_screen").PHASE_COUNTS[1]
                )
                source_rms = full["phono_output_V_RMS"]
                d026_grid_rms = source_rms * H_SOURCE_TO_D026_GRID
                try:
                    waveform, rows_line = line.waveform(
                        d026_grid_rms * sqrt(2.0), SAMPLES
                    )
                    harmonics = line.harmonic_rms(waveform, 10)
                    thd = line.thd_percent(harmonics)
                    output_rms = float(np.sqrt(np.mean(waveform**2)))
                    status = "SOLVED"
                    print(f"{cartridge}, 1:{ratio}, {target}, "
                          f"{source_rms:.6f}, {d026_grid_rms:.6f}, "
                          f"{output_rms:.6f}, {thd:.6f}, {status}")
                except Exception as exc:
                    print(f"{cartridge}, 1:{ratio}, {target}, "
                          f"{source_rms:.6f}, {d026_grid_rms:.6f}, "
                          f"NA, NA, NO_SOLUTION: {str(exc)}")


if __name__ == "__main__":
    main()
