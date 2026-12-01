#!/usr/bin/env python3
"""Phono-to-line maximum-volume source-level interface screen at 1 kHz.

Compares corrected E96-load 5x phono outputs against the existing D-026 +
ECC99 RCA cascade's 1.746541 Vrms maximum-volume source level for its 5 Vrms
RCA output case. The result is attenuation needed to return to that previously
characterized source level; it is not a new line-stage overload limit.
"""
from math import log10
from mm_full_chain_1khz_screen import evaluate, PHASE_COUNTS
from mm_full_chain_selectable_load_1khz import (
    CARTRIDGES, LOADS, STRESS, external_load, sut_grid_signal,
)

RCA_5V_SOURCE_REFERENCE_V = 1.746541


def main():
    print("1 kHz phono-to-line source level; 5x cartridge stress")
    print("Reference source level for existing 5 Vrms RCA cascade:",
          RCA_5V_SOURCE_REFERENCE_V, "Vrms")
    print("Cartridge, ratio, load, phono_output_Vrms, required_attenuation_dB")
    for cartridge in CARTRIDGES:
        for ratio, rows in LOADS.items():
            for target, added, mm in rows:
                if cartridge == "DL-103" and target == 40:
                    continue
                rext = external_load(added, mm)
                grid_v, _ = sut_grid_signal(cartridge, ratio, rext)
                q = evaluate(STRESS * grid_v, PHASE_COUNTS[1])
                output = q["phono_output_V_RMS"]
                attenuation = 20.0 * log10(output / RCA_5V_SOURCE_REFERENCE_V)
                print(f"{cartridge}, 1:{ratio}, {target}, "
                      f"{output:.6f}, {attenuation:.3f}")


if __name__ == "__main__":
    main()
