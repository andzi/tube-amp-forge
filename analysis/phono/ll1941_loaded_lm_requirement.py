#!/usr/bin/env python3
"""LL1941 loaded magnetizing-inductance requirement using the complete MM interface.

Calculates the primary-referred Lm required for <=1 dB additional loss at
20 Hz relative to the same loaded circuit with Lm absent. The external
secondary resistor arrangements use the 49.3 kOhm connector resistor where
that branch remains connected; the 1 MOhm grid return is also included.
This is a first-order lumped model, not an LL1941 measurement or full model.
"""
from math import log10, pi

F_HZ = 20.0
MAX_LOSS_DB = 1.0
GRID_OHM = 1e6
COUPLING_F = 2.2e-6
FIXED_CAP_F = 50e-12
MILLER_CAP_F = 31.24e-12
SECONDARY_DCR_OHM = 210.0
CARTRIDGES = {"Denon DL-103": 40.0, "Ortofon Quintet Red": 7.0}
RATIOS = {
    16: {
        "primary_dcr_ohm": 1.6,
        "loads": {40: 12.1e3 * 49.3e3 / (12.1e3 + 49.3e3),
                  100: 59e3 * 49.3e3 / (59e3 + 49.3e3),
                  500: 147e3},
    },
    32: {
        "primary_dcr_ohm": 0.4,
        "loads": {40: 287e3 * 49.3e3 / (287e3 + 49.3e3),
                  100: 116e3, 500: 1.24e6},
    },
}
TARGET_MAG = 10.0 ** (-MAX_LOSS_DB / 20.0)


def secondary_load_ohm(frequency_hz, external_load_ohm):
    """Complete MM interface at LL1941 secondary, excluding transformer."""
    w = 2.0 * pi * frequency_hz
    z_grid = 1.0 / (1.0 / GRID_OHM + 1j * w * MILLER_CAP_F)
    z_grid_branch = 1.0 / (1j * w * COUPLING_F) + z_grid
    y_total = (1.0 / external_load_ohm
               + 1j * w * FIXED_CAP_F
               + 1.0 / z_grid_branch)
    return 1.0 / y_total


def relative_transfer(frequency_hz, cartridge_ohm, ratio,
                      external_load_ohm, lm_h):
    """|H(Lm)|/|H(no Lm)| for source -> primary loaded node."""
    w = 2.0 * pi * frequency_hz
    rp = RATIOS[ratio]["primary_dcr_ohm"]
    z_secondary = secondary_load_ohm(frequency_hz, external_load_ohm)
    z_load_primary = (SECONDARY_DCR_OHM + z_secondary) / ratio**2
    z_source = cartridge_ohm + rp
    z_lm = 1j * w * lm_h
    z_parallel = 1.0 / (1.0 / z_load_primary + 1.0 / z_lm)
    h_with_lm = z_parallel / (z_source + z_parallel)
    h_without_lm = z_load_primary / (z_source + z_load_primary)
    return abs(h_with_lm / h_without_lm)


def required_lm_h(cartridge_ohm, ratio, external_load_ohm):
    """Bisection in log10(Lm); monotonic increasing transfer magnitude."""
    lo, hi = -6.0, 3.0
    for _ in range(120):
        mid = 0.5 * (lo + hi)
        lm = 10.0 ** mid
        if relative_transfer(F_HZ, cartridge_ohm, ratio,
                             external_load_ohm, lm) >= TARGET_MAG:
            hi = mid
        else:
            lo = mid
    return 10.0 ** hi


def main():
    print(f"LL1941 complete-interface Lm requirement at {F_HZ:g} Hz")
    print(f"Additional loss limit: {MAX_LOSS_DB:.2f} dB")
    print("ratio, cartridge, target_ohm, external_R_ohm, Zsec_ohm, "
          "Lm_required_H, loss_at_0.363H_dB")
    for ratio, config in RATIOS.items():
        for cartridge, rc in CARTRIDGES.items():
            for target, external in config["loads"].items():
                lm = required_lm_h(rc, ratio, external)
                zsec = secondary_load_ohm(F_HZ, external)
                at_reference = relative_transfer(F_HZ, rc, ratio, external, 0.363)
                loss = 20.0 * log10(at_reference)
                print(f"1:{ratio}, {cartridge}, {target}, {external:.3f}, "
                      f"{zsec.real:.3f}{zsec.imag:+.3f}j, {lm:.6f}, {loss:.4f}")
                if cartridge == "Denon DL-103" and target == 40:
                    print("  NOTE: 40 ohm setting is below DL-103's >=100 ohm "
                          "recommended load; characterization only.")


if __name__ == "__main__":
    main()
