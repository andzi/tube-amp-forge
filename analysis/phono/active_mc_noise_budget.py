#!/usr/bin/env python3
"""Input-referred noise and gain budget for direct active MC pre-gain.

Cartridge impedances are treated as resistive proxies at 293.15 K.
This is a budget screen, not a tube-noise prediction or S/N measurement.
"""
from math import log10, sqrt

K_B = 1.380649e-23
TEMPERATURE_K = 293.15
SYSTEM_REFERENCE_V = 2.0
LINE_GAIN_DB = 10.0
MM_PHONO_GAIN_DB = 41.412147480234786

CARTRIDGES = {
    "Denon DL-103": {"source_ohm": 40.0, "output_v": 0.3e-3},
    "Ortofon MC Quintet Red": {"source_ohm": 7.0, "output_v": 0.5e-3},
}


def calculate(source_ohm, output_v):
    source_noise = sqrt(4.0 * K_B * TEMPERATURE_K * source_ohm)
    # Added uncorrelated amplifier noise causing exactly 1 dB or 3 dB
    # increase in total noise power relative to source noise alone.
    amp_noise_1db = source_noise * sqrt(10.0**(1.0/10.0) - 1.0)
    amp_noise_3db = source_noise * sqrt(10.0**(3.0/10.0) - 1.0)
    phono_target_v = SYSTEM_REFERENCE_V / 10.0**(LINE_GAIN_DB / 20.0)
    required_total_phono_gain_db = 20.0 * log10(phono_target_v / output_v)
    extra_gain_db = required_total_phono_gain_db - MM_PHONO_GAIN_DB
    return {
        "source_noise_nV_sqrt_Hz": source_noise * 1e9,
        "max_active_stage_noise_for_1dB_penalty_nV_sqrt_Hz": amp_noise_1db * 1e9,
        "max_active_stage_noise_for_3dB_penalty_nV_sqrt_Hz": amp_noise_3db * 1e9,
        "required_total_phono_gain_dB": required_total_phono_gain_db,
        "additional_gain_before_MM_chain_dB": extra_gain_db,
        "active_stage_output_at_reference_mV": output_v * 10.0**(extra_gain_db/20.0) * 1e3,
    }


def main():
    print("Direct active MC pre-gain input-noise budget")
    for name, c in CARTRIDGES.items():
        print(f"\n{name}")
        for key, value in calculate(c["source_ohm"], c["output_v"]).items():
            print(f"  {key}: {value:.6f}")
    dl = calculate(40.0, 0.3e-3)
    ort = calculate(7.0, 0.5e-3)
    assert abs(dl["max_active_stage_noise_for_1dB_penalty_nV_sqrt_Hz"] - 0.4094812) < 1e-6
    assert abs(ort["additional_gain_before_MM_chain_dB"] - 20.6291) < 1e-3


if __name__ == "__main__":
    main()
