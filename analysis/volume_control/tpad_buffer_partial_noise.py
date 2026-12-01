#!/usr/bin/env python3
"""Partial G3 maximum-volume T-pad + E88CC buffer noise reassessment.

Blencowe's average ECC88 noise model is integrated only over 200 Hz–20 kHz.
This is not a JJ-specific noise prediction or a complete A-weighted S/N model.
"""
from math import hypot, log, log10, sqrt

K_B = 1.380649e-23
TEMPERATURE_K = 290.0
RTH_OHM = 25.0e3
F_LOW_FULL_HZ = 20.0
F_LOW_BLENCOWE_HZ = 200.0
F_HIGH_HZ = 20_000.0

GM_S = 11.143e-3
IA_A = 12.007e-3
SIGMA = 0.6
K_FLICKER = 6.2e-14
BUFFER_AV = 0.959813452183423

D026_GAIN_DB = 22.586
TONE_FLAT_LOSS_DB = -6.0
RCA_OUTPUT_CORRECTION_DB = -0.62


def resistor_noise_v(resistance_ohm, temperature_k, f1_hz, f2_hz):
    return sqrt(4.0 * K_B * temperature_k * resistance_ohm * (f2_hz - f1_hz))


def blencowe_noise_v(gm_s, ia_a, sigma, k_flicker, f1_hz, f2_hz):
    white_v2 = (3.5e-20 / (sigma * gm_s)) * (f2_hz - f1_hz)
    flicker_v2 = (k_flicker * ia_a**2 / gm_s**2) * log(f2_hz / f1_hz)
    return sqrt(white_v2), sqrt(flicker_v2), sqrt(white_v2 + flicker_v2)


def main():
    gain_vv = (
        BUFFER_AV
        * 10.0 ** (TONE_FLAT_LOSS_DB / 20.0)
        * 10.0 ** (D026_GAIN_DB / 20.0)
        * 10.0 ** (RCA_OUTPUT_CORRECTION_DB / 20.0)
    )
    gain_db = 20.0 * log10(gain_vv)

    pad_20_20k = resistor_noise_v(
        RTH_OHM, TEMPERATURE_K, F_LOW_FULL_HZ, F_HIGH_HZ
    )
    pad_200_20k = resistor_noise_v(
        RTH_OHM, TEMPERATURE_K, F_LOW_BLENCOWE_HZ, F_HIGH_HZ
    )
    white, flicker, tube_grid = blencowe_noise_v(
        GM_S, IA_A, SIGMA, K_FLICKER,
        F_LOW_BLENCOWE_HZ, F_HIGH_HZ
    )
    gain_after_buffer_vv = (
        10.0 ** (TONE_FLAT_LOSS_DB / 20.0)
        * 10.0 ** (D026_GAIN_DB / 20.0)
        * 10.0 ** (RCA_OUTPUT_CORRECTION_DB / 20.0)
    )
    tube_output = tube_grid * BUFFER_AV

    pad_out_200 = pad_200_20k * gain_vv
    tube_out_200 = tube_output * gain_after_buffer_vv
    combined_200 = hypot(pad_out_200, tube_out_200)
    pad_out_20 = pad_20_20k * gain_vv

    print(f"Rth thermal noise density: {sqrt(4*K_B*TEMPERATURE_K*RTH_OHM)*1e9:.6f} nV/sqrt(Hz)")
    print(f"Pad noise 20 Hz-20 kHz: {pad_20_20k*1e6:.6f} uV RMS")
    print(f"Pad noise 200 Hz-20 kHz: {pad_200_20k*1e6:.6f} uV RMS")
    print(f"Blencowe white: {white*1e6:.6f} uV RMS")
    print(f"Blencowe flicker: {flicker*1e6:.6f} uV RMS")
    print(f"Blencowe total at grid: {tube_grid*1e6:.6f} uV RMS")
    print(f"Follower output noise: {tube_output*1e6:.6f} uV RMS")
    print(f"Conditional buffer-grid to RCA gain: {gain_vv:.6f} V/V ({gain_db:.6f} dB)")
    print(f"RCA pad noise 20 Hz-20 kHz: {pad_out_20*1e6:.6f} uV RMS")
    print(f"RCA pad noise 200 Hz-20 kHz: {pad_out_200*1e6:.6f} uV RMS")
    print(f"RCA buffer tube noise 200 Hz-20 kHz: {tube_out_200*1e6:.6f} uV RMS")
    print(f"RCA two-source RSS 200 Hz-20 kHz: {combined_200*1e6:.6f} uV RMS")


if __name__ == "__main__":
    main()
