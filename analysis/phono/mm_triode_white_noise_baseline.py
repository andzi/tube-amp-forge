#!/usr/bin/env python3
"""White-noise-only triode baseline for the candidate MM phono chain.

Uses the approximate triode equivalent input-noise resistance Req = 2.5/gm
and the existing nominal small-signal full-chain transfer. This is NOT a
complete audio-band tube-noise model: flicker, gas/grid current, microphonics,
heater hum and tube population spread are omitted.
"""
from math import log10, pi, sqrt

from mm_full_chain_ac_response import (
    GM1, GM2, GM3, GM4, RP1, RP2, RP3, RP4,
    cc_gain, follower_gain, riaa_zin, riaa_node_to_grid,
)

K_B = 1.380649e-23
TEMPERATURE_K = 293.15
F_MIN, F_MAX, POINTS = 20.0, 20_000.0, 100_001
GMS = (GM1, GM2, GM3, GM4)
STAGE_NAMES = (
    "E88CC input gain triode",
    "E88CC RIAA follower",
    "ECC83S post-RIAA gain triode",
    "ECC83S final follower",
)


def trapz(x, y):
    return sum((x[i+1]-x[i])*(y[i+1]+y[i])*0.5
               for i in range(len(x)-1))


def stage_transfers(f):
    """Grid-to-phono-output transfer for each triode's equivalent input noise."""
    s = 1j*2.0*pi*f
    load1 = 1e6 + 1.0/(s*22e-6)
    a1 = cc_gain(GM1, RP1, 100e3, load1, 1.5e3, 0.0, f)
    a2 = follower_gain(GM2, RP2, 6.8e3, riaa_zin(f))
    hr = riaa_node_to_grid(f)
    load3 = 1e6 + 1.0/(s*22e-6)
    a3 = cc_gain(GM3, RP3, 180e3, load3, 1.5e3, 470e-6, f)
    load4 = 1.0/(s*22e-6) + 100e3
    a4 = follower_gain(GM4, RP4, 40.2e3, load4)
    output_coupling = 100e3/load4
    downstream = a2*hr*a3*a4*output_coupling
    return (
        a1*downstream,
        downstream,
        a3*a4*output_coupling,
        a4*output_coupling,
    )


def calculate():
    frequencies = [
        F_MIN*(F_MAX/F_MIN)**(i/(POINTS-1))
        for i in range(POINTS)
    ]
    # Equivalent series input-noise voltage densities, V/sqrt(Hz).
    en = [sqrt(4.0*K_B*TEMPERATURE_K*(2.5/gm)) for gm in GMS]
    spectra = [[] for _ in GMS]
    for f in frequencies:
        transfers = stage_transfers(f)
        for i, h in enumerate(transfers):
            spectra[i].append(en[i]**2*abs(h)**2)

    output = [sqrt(trapz(frequencies, psd)) for psd in spectra]
    total = sqrt(sum(x*x for x in output))
    gain_1k = abs(sum(stage_transfers(1_000.0)[0:1]))
                 if False else abs(__import__(
                     "mm_full_chain_ac_response"
                 ).stage_transfer(1_000.0)))
    return {
        "equivalent_input_noise_nV_rtHz": [x*1e9 for x in en],
        "gm_mS": [x*1e3 for x in GMS],
        "stage_output_noise_uV": [x*1e6 for x in output],
        "total_tube_white_noise_uV": total*1e6,
        "equivalent_input_noise_uV_at_1k_gain": total/gain_1k*1e6,
        "gain_1k_dB": 20.0*log10(gain_1k),
        "alternative_3_over_gm_total_uV": total*sqrt(3.0/2.5)*1e6,
        "temperature_K": TEMPERATURE_K,
        "bandwidth_Hz": [F_MIN, F_MAX],
        "points": POINTS,
    }


def main():
    result = calculate()
    print("MM triode white-noise-only baseline; NOT complete tube noise")
    for key, value in result.items():
        print(f"{key}: {value}")


if __name__ == "__main__":
    main()
