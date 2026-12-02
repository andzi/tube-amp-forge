#!/usr/bin/env python3
"""LL1941 loaded-Lm threshold margin sensitivity.

Run from repository root:
    python analysis/phono/ll1941_lm_margin_sensitivity.py

Imports the current complete-MM-interface model. This script adds no new
transformer data and does not turn the 0.5 dB sensitivity case into a
requirement. It checks the existing 1.0 dB roots and calculates the Lm
needed for a tighter 0.5 dB incremental-loss allowance.
"""
from math import log10

from analysis.phono import ll1941_loaded_lm_requirement as model

LOSS_LIMITS_DB = (1.0, 0.5)
REFERENCE_LM_H = 0.363


def required_lm_for_loss(cartridge_ohm, ratio, external_load_ohm, loss_db):
    """Solve |H(Lm)|/|H(no Lm)| >= 10^(-loss_db/20)."""
    target = 10.0 ** (-loss_db / 20.0)
    lo, hi = -6.0, 3.0
    for _ in range(160):
        mid = 0.5 * (lo + hi)
        lm = 10.0 ** mid
        relative = model.relative_transfer(
            model.F_HZ, cartridge_ohm, ratio, external_load_ohm, lm
        )
        if relative >= target:
            hi = mid
        else:
            lo = mid
    return 10.0 ** hi


def main():
    print("LL1941 loaded-Lm incremental-loss margin sensitivity")
    print(f"Frequency: {model.F_HZ:g} Hz")
    print("Reference: complete MM interface and corrected E96 networks")
    print("Loss is relative to the same loaded circuit with Lm -> infinity.")
    print("0.5 dB is a sensitivity case, NOT an approved requirement.")
    print(f"Hypothetical Lm reference: {REFERENCE_LM_H:.6f} H (inferred, not measured)")
    print("cartridge,ratio,load_ohm,Lm_1dB_H,Lm_0p5dB_H,loss_at_0p363H_dB")

    for ratio, config in model.RATIOS.items():
        for cartridge, rc in model.CARTRIDGES.items():
            for load, external in config["loads"].items():
                lm_1db = required_lm_for_loss(rc, ratio, external, 1.0)
                lm_05db = required_lm_for_loss(rc, ratio, external, 0.5)
                loss = 20.0 * log10(model.relative_transfer(
                    model.F_HZ, rc, ratio, external, REFERENCE_LM_H
                ))
                # Regression check against the current 1 dB calculation.
                existing = model.required_lm_h(rc, ratio, external)
                if abs(lm_1db / existing - 1.0) > 1e-10:
                    raise RuntimeError(
                        f"1 dB regression mismatch: ratio={ratio}, "
                        f"cartridge={cartridge}, load={load}"
                    )
                print(
                    f"{cartridge},1:{ratio},{load},"
                    f"{lm_1db:.6f},{lm_05db:.6f},{loss:.4f}"
                )


if __name__ == "__main__":
    main()
