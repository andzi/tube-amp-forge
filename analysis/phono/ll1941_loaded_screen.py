#!/usr/bin/env python3
"""First-order LL1941 loaded MC SUT screen.

Uses Lundahl catalogue 2020.05 winding DCR and ideal turns ratios, with
secondary load and cartridge source resistance. This is an analytical
resistive model, NOT a transformer frequency-response model or measurement.
"""
from math import log10, sqrt

K_B = 1.380649e-23
TEMPERATURE_K = 293.15
LOAD_OHM = 47_000.0
RIAA_PHONO_GAIN_DB = 41.412147480234786
LINE_GAIN_DB = 10.0
NOISE_BW_HZ = 20_000.0

CARTRIDGES = {
    "Denon DL-103": {"source_ohm": 40.0, "output_v": 0.3e-3,
                     "min_load_ohm": 100.0},
    "Ortofon MC Quintet Red": {"source_ohm": 7.0, "output_v": 0.5e-3,
                               "min_load_ohm": 20.0},
}
RATIOS = {
    16: {"primary_dcr_ohm": 1.6, "secondary_dcr_ohm": 210.0},
    32: {"primary_dcr_ohm": 0.4, "secondary_dcr_ohm": 210.0},
}


def parallel(a, b):
    return 1.0 / (1.0 / a + 1.0 / b)


def calculate(cartridge, ratio):
    c = CARTRIDGES[cartridge]
    t = RATIOS[ratio]
    rp = t["primary_dcr_ohm"]
    rs = t["secondary_dcr_ohm"]
    rc = c["source_ohm"]
    rl = LOAD_OHM

    # Load reflected through ideal turns ratio, with secondary DCR included.
    cartridge_load = rp + (rl + rs) / ratio**2

    # Secondary Thevenin resistance and loaded voltage transfer.
    r_th_secondary = ratio**2 * (rc + rp) + rs
    voltage_gain = ratio * rl / (rl + r_th_secondary)
    secondary_v = c["output_v"] * voltage_gain

    phono_v = secondary_v * 10.0**(RIAA_PHONO_GAIN_DB / 20.0)
    system_v = phono_v * 10.0**(LINE_GAIN_DB / 20.0)

    # All resistors assumed at the same temperature; flat rectangular
    # bandwidth is only a comparison screen, not RIAA-weighted phono noise.
    r_noise = parallel(r_th_secondary, rl)
    noise_density = sqrt(4.0 * K_B * TEMPERATURE_K * r_noise)
    noise_rms = noise_density * sqrt(NOISE_BW_HZ)
    snr_db = 20.0 * log10(secondary_v / noise_rms)

    return {
        "cartridge_load_ohm": cartridge_load,
        "secondary_thevenin_ohm": r_th_secondary,
        "loaded_voltage_gain": voltage_gain,
        "loaded_gain_db": 20.0 * log10(voltage_gain),
        "secondary_signal_v": secondary_v,
        "phono_output_v": phono_v,
        "system_output_v": system_v,
        "noise_density_v_sqrt_hz": noise_density,
        "noise_20khz_v_rms": noise_rms,
        "source_plus_transformer_snr_db": snr_db,
        "meets_cartridge_min_load": cartridge_load >= c["min_load_ohm"],
    }


def main():
    print("LL1941 first-order loaded SUT screen")
    print(f"Secondary load: {LOAD_OHM:.0f} ohm")
    print(f"Shared MM/RIAA gain: {RIAA_PHONO_GAIN_DB:.2f} dB")
    print(f"Following line gain: {LINE_GAIN_DB:.2f} dB")
    for cartridge in CARTRIDGES:
        for ratio in RATIOS:
            r = calculate(cartridge, ratio)
            print(f"\n{cartridge}, 1:{ratio}")
            for key, value in r.items():
                print(f"  {key}: {value}")
    # Reproducibility checks against independently calculated nominal values.
    assert abs(calculate("Denon DL-103", 16)["cartridge_load_ohm"] - 186.0140625) < 1e-9
    assert abs(calculate("Denon DL-103", 16)["secondary_signal_v"] - 3.899093668e-3) < 1e-10
    assert abs(calculate("Ortofon MC Quintet Red", 32)["system_output_v"] - 5.1068296189) < 1e-8
    assert not calculate("Denon DL-103", 32)["meets_cartridge_min_load"]
    assert calculate("Ortofon MC Quintet Red", 32)["meets_cartridge_min_load"]


if __name__ == "__main__":
    main()
