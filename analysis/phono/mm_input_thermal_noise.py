#!/usr/bin/env python3
"""MM input passive-network thermal-noise screen.

Models the cartridge R-L source, 49.3 kOhm input load, 2.2 uF grid
coupling capacitor, 1 Megohm grid leak, and estimated total shunt input
capacitance. All resistors are at 293.15 K.

This calculates input-node noise over a flat 20 Hz-20 kHz bandwidth only.
It is not an RIAA-weighted noise result, tube-noise model, SPICE simulation,
or complete phono-stage S/N prediction.
"""
from math import pi, sqrt
import cmath

K_B = 1.380649e-23
TEMPERATURE_K = 293.15
R_CARTRIDGE = 1_300.0
L_CARTRIDGE = 0.700
R_LOAD = 49_300.0
R_GRID = 1_000_000.0
C_COUPLING = 2.2e-6
C_TOTAL_PF = (81.24, 99.93)
F_MIN = 20.0
F_MAX = 20_000.0
POINTS = 300_001


def trapz(x, y):
    return sum((x[i + 1] - x[i]) * (y[i + 1] + y[i]) * 0.5
               for i in range(len(x) - 1))


def calculate(c_total_pf):
    frequencies = [F_MIN * (F_MAX / F_MIN) ** (i / (POINTS - 1))
                   for i in range(POINTS)]
    spectra = {"cartridge": [], "47k_load": [], "1M_grid": [], "total": []}
    density_1k = None

    for f in frequencies:
        w = 2.0 * pi * f
        z_cartridge = complex(R_CARTRIDGE, w * L_CARTRIDGE)
        z_coupling = 1.0 / (1j * w * C_COUPLING)
        y_total = (1.0 / z_cartridge + 1.0 / R_LOAD
                   + 1j * w * c_total_pf * 1e-12
                   + 1.0 / (z_coupling + R_GRID))
        y2 = abs(y_total) ** 2

        s_cartridge = (4.0 * K_B * TEMPERATURE_K * R_CARTRIDGE
                       / abs(z_cartridge) ** 2 / y2)
        s_load = 4.0 * K_B * TEMPERATURE_K / R_LOAD / y2
        s_grid = (4.0 * K_B * TEMPERATURE_K * R_GRID
                  / abs(z_coupling + R_GRID) ** 2 / y2)
        s_total = s_cartridge + s_load + s_grid

        spectra["cartridge"].append(s_cartridge)
        spectra["47k_load"].append(s_load)
        spectra["1M_grid"].append(s_grid)
        spectra["total"].append(s_total)

        if density_1k is None and f >= 1_000.0:
            density_1k = sqrt(s_total)

    results = {
        name: sqrt(trapz(frequencies, values))
        for name, values in spectra.items()
    }
    # Independent equilibrium cross-check: S_v = 4 k T Re{Z_th}.
    check_spectrum = []
    for f in frequencies:
        w = 2.0 * pi * f
        z_cartridge = complex(R_CARTRIDGE, w * L_CARTRIDGE)
        z_coupling = 1.0 / (1j * w * C_COUPLING)
        y_total = (1.0 / z_cartridge + 1.0 / R_LOAD
                   + 1j * w * c_total_pf * 1e-12
                   + 1.0 / (z_coupling + R_GRID))
        z_th = 1.0 / y_total
        check_spectrum.append(4.0 * K_B * TEMPERATURE_K * z_th.real)
    check_noise = sqrt(trapz(frequencies, check_spectrum))

    return {
        "C_total_pF": c_total_pf,
        "cartridge_noise_uV": results["cartridge"] * 1e6,
        "47k_load_noise_uV": results["47k_load"] * 1e6,
        "1M_grid_noise_uV": results["1M_grid"] * 1e6,
        "total_input_node_noise_uV": results["total"] * 1e6,
        "noise_density_at_1k_nV_sqrt_Hz": density_1k * 1e9,
        "equilibrium_crosscheck_uV": check_noise * 1e6,
    }


def main():
    print("MM passive input-network noise; 293.15 K; flat 20 Hz-20 kHz")
    for capacitance in C_TOTAL_PF:
        print(calculate(capacitance))


if __name__ == "__main__":
    main()
