#!/usr/bin/env python3
"""Ortofon 2M Red cartridge R-L-C loading screen.

Analytical small-signal model: cartridge represented by series R and L,
loaded by 47 kOhm in parallel with total input capacitance. This is not a
manufacturer cartridge model, a phono-stage simulation, or a measurement.
"""
from math import pi, sqrt, log10
import cmath

R_COIL = 1_300.0
L_COIL = 0.700
R_LOAD = 47_000.0
CAPACITANCES_PF = (150.0, 200.0, 250.0, 300.0)


def transfer(f_hz, c_f):
    w = 2.0 * pi * f_hz
    z_load = 1.0 / (1.0 / R_LOAD + 1j * w * c_f)
    return z_load / (R_COIL + 1j * w * L_COIL + z_load)


def db(x):
    return 20.0 * log10(abs(x))


def calculate(c_pf):
    c = c_pf * 1e-12
    f0 = 1.0 / (2.0 * pi * sqrt(L_COIL * c))
    h1k = abs(transfer(1_000.0, c))
    # Dense logarithmic sweep; include 20 Hz and 20 kHz endpoints explicitly.
    freqs = [20.0 * (20_000.0 / 20.0) ** (i / 100_000)
             for i in range(100_001)]
    rel = [(f, db(transfer(f, c)) - db(h1k)) for f in freqs]
    peak_f, peak_db = max(rel, key=lambda p: p[1])
    at_20k = db(transfer(20_000.0, c)) - db(h1k)
    return {
        "C_total_pF": c_pf,
        "LC_unloaded_f0_Hz": f0,
        "loaded_peak_frequency_Hz": peak_f,
        "loaded_peak_dB_vs_1k": peak_db,
        "response_20k_dB_vs_1k": at_20k,
        "absolute_1k_transfer": h1k,
    }


def main():
    print("2M Red R-L-C loading screen; 47 kOhm load")
    for c_pf in CAPACITANCES_PF:
        print(calculate(c_pf))


if __name__ == "__main__":
    main()
