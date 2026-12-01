#!/usr/bin/env python3
"""A-weighted partial G3 maximum-volume noise calculation.

The passive 25 kOhm Thevenin network is integrated from 20 Hz to 20 kHz.
The Blencowe average-ECC88 model is integrated only from 200 Hz to 20 kHz;
no extrapolation below 200 Hz is made. This is not a complete PERF-006 budget.
"""
from math import log10, sqrt, hypot

KB = 1.380649e-23
T_K = 290.0
RTH_OHM = 25_000.0
GM_S = 11.143e-3
IA_A = 12.007e-3
SIGMA = 0.6
K_FLICKER = 6.2e-14
BUFFER_AV = 0.959813452183423
DOWNSTREAM_GAIN_DB = -6.0 + 22.586 - 0.62
TARGET_DB = 95.0
REFERENCE_V = 2.0


def a_weight_power(f_hz):
    """Squared linear A-weighting magnitude, normalized to 0 dB at 1 kHz."""
    f2 = f_hz * f_hz
    ra = (12194.0**2 * f2**2) / (
        (f2 + 20.6**2)
        * sqrt((f2 + 107.7**2) * (f2 + 737.9**2))
        * (f2 + 12194.0**2)
    )
    adb = 20.0 * log10(ra) + 2.0
    return 10.0 ** (adb / 10.0)


def simpson_uniform(function, f1, f2, step_hz=1.0):
    n = round((f2 - f1) / step_hz)
    if n % 2:
        raise ValueError("Simpson integration requires an even interval count")
    total = function(f1) + function(f2)
    total += 4.0 * sum(function(f1 + i * step_hz) for i in range(1, n, 2))
    total += 2.0 * sum(function(f1 + i * step_hz) for i in range(2, n, 2))
    return total * step_hz / 3.0


def main():
    en2 = 4.0 * KB * T_K * RTH_OHM
    pad_in = sqrt(simpson_uniform(lambda f: en2 * a_weight_power(f), 20.0, 20_000.0))

    def blencowe_psd(f):
        return (3.5e-20 * GM_S / SIGMA + K_FLICKER * IA_A**2 / f) / GM_S**2

    tube_grid = sqrt(simpson_uniform(
        lambda f: blencowe_psd(f) * a_weight_power(f), 200.0, 20_000.0
    ))
    downstream = 10.0 ** (DOWNSTREAM_GAIN_DB / 20.0)
    pad_out = pad_in * BUFFER_AV * downstream
    tube_out = tube_grid * BUFFER_AV * downstream
    partial = hypot(pad_out, tube_out)
    total_limit = REFERENCE_V / 10.0 ** (TARGET_DB / 20.0)
    residual = sqrt(max(0.0, total_limit**2 - partial**2))

    print(f"A-weighting at 1 kHz: {10*log10(a_weight_power(1000.0)):.6f} dB")
    print(f"Pad input A-weighted noise, 20 Hz-20 kHz: {pad_in*1e6:.6f} uV RMS")
    print(f"Tube grid A-weighted noise, 200 Hz-20 kHz: {tube_grid*1e6:.6f} uV RMS")
    print(f"Conditional buffer-grid to RCA gain: {20*log10(BUFFER_AV*downstream):.6f} dB")
    print(f"Pad output A-weighted noise: {pad_out*1e6:.6f} uV RMS")
    print(f"Tube output A-weighted noise: {tube_out*1e6:.6f} uV RMS")
    print(f"Two-source RSS partial: {partial*1e6:.6f} uV RMS")
    print(f"Equivalent partial SNR at 2 V: {20*log10(REFERENCE_V/partial):.6f} dB")
    print(f"PERF-006 total noise limit at 2 V / 95 dB: {total_limit*1e6:.6f} uV RMS")
    print(f"Conditional remaining RSS allocation: {residual*1e6:.6f} uV RMS")


if __name__ == "__main__":
    main()
