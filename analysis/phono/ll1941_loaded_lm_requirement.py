#!/usr/bin/env python3
"""LL1941 loaded magnetizing-inductance requirement screen.

Calculates the primary-referred magnetizing inductance required to keep the
first-order loaded low-frequency response within 1 dB at 20 Hz. This is a
feasibility requirement, NOT a measurement or prediction of LL1941 Lm.

Model: cartridge resistance + primary DCR in parallel with the reflected
(series secondary DCR + external secondary load), with Lm shunting the
primary. Leakage inductance, winding capacitance, core loss/nonlinearity,
frequency-dependent DCR and cartridge reactance are omitted.
"""
from math import log10, pi, sqrt

F_MIN_HZ = 20.0
MAX_LOSS_DB = 1.0
SECONDARY_DCR_OHM = 210.0
TARGET_LOADS = (40.0, 100.0, 500.0)
CARTRIDGES = {"Denon DL-103": 40.0, "Ortofon Quintet Red": 7.0}
RATIOS = {
    16: {"primary_dcr_ohm": 1.6,
         "secondary_load_ohm": {40: 12.1e3 * 47e3 / (12.1e3 + 47e3),
                               100: 53.6e3 * 47e3 / (53.6e3 + 47e3),
                               500: 127e3}},
    32: {"primary_dcr_ohm": 0.4,
         "secondary_load_ohm": {40: 287e3 * 47e3 / (287e3 + 47e3),
                               100: 102e3, 500: 511e3}},
}
LM_16_SCENARIO_H = 0.363


def parallel(a, b):
    return 1.0 / (1.0 / a + 1.0 / b)


def reflected_load_ohm(ratio, secondary_load_ohm):
    return (secondary_load_ohm + SECONDARY_DCR_OHM) / ratio**2


def primary_resistance_ohm(cartridge_ohm, ratio, secondary_load_ohm):
    rp = RATIOS[ratio]["primary_dcr_ohm"]
    return parallel(cartridge_ohm + rp,
                    reflected_load_ohm(ratio, secondary_load_ohm))


def required_lm_h(req_ohm):
    # |H| = f / sqrt(f^2 + fc^2); solve |H| >= 10^(-loss/20).
    h_min = 10.0 ** (-MAX_LOSS_DB / 20.0)
    fc_max_hz = F_MIN_HZ * sqrt(1.0 / h_min**2 - 1.0)
    return req_ohm / (2.0 * pi * fc_max_hz)


def attenuation_db(f_hz, req_ohm, lm_h):
    fc_hz = req_ohm / (2.0 * pi * lm_h)
    return 20.0 * log10(f_hz / sqrt(f_hz**2 + fc_hz**2))


def main():
    print("LL1941 loaded Lm requirement: <=1.00 dB loss at 20.0 Hz")
    print("First-order resistive source/load + primary shunt Lm model only")
    print("ratio, cartridge, target_ohm, actual_load_ohm, R_eq_ohm, "
          "Lm_required_H, loss_if_1_32_scaled_from_0.363H_dB")
    for ratio, config in RATIOS.items():
        for cartridge, rc in CARTRIDGES.items():
            for target in TARGET_LOADS:
                rs = config["secondary_load_ohm"][target]
                actual = (config["primary_dcr_ohm"]
                          + (rs + SECONDARY_DCR_OHM) / ratio**2)
                req = primary_resistance_ohm(rc, ratio, rs)
                lm_req = required_lm_h(req)
                # Explicit hypothetical ideal series/parallel scaling only.
                lm_scaled = LM_16_SCENARIO_H if ratio == 16 else LM_16_SCENARIO_H / 4.0
                loss_scaled = attenuation_db(F_MIN_HZ, req, lm_scaled)
                print(f"1:{ratio}, {cartridge}, {target}, {actual:.3f}, "
                      f"{req:.4f}, {lm_req:.5f}, {loss_scaled:.3f}")


if __name__ == "__main__":
    main()
