#!/usr/bin/env python3
"""RIAA-weighted thermal noise from the MM cartridge/input passive network.

Imports the nominal full-chain small-signal transfer from the sibling
mm_full_chain_ac_response.py calculation. Includes cartridge winding R,
49.3 kOhm input load, 1 Megohm grid resistor, 2.2 uF input coupling,
connector/cable capacitance and first-order E88CC Miller capacitance.

It excludes tube noise, RIAA-network resistor noise, line-stage noise and hum.
"""
from math import log10, pi, sqrt

from mm_full_chain_ac_response import (
    CM_JJ_PF, CM_KOREN_PF, stage_transfer
)

K_B = 1.380649e-23
TEMPERATURE_K = 293.15
R_CARTRIDGE = 1_300.0
L_CARTRIDGE = 0.700
R_LOAD = 49_300.0
R_GRID = 1_000_000.0
C_COUPLING = 2.2e-6
C_FIXED_PF = 50.0
F_MIN, F_MAX = 20.0, 20_000.0
POINTS = 300_001


def trapz(x, y):
    return sum((x[i+1]-x[i])*(y[i+1]+y[i])*0.5
               for i in range(len(x)-1))


def noise_components(f, cmiller_pf, cable_pf):
    w = 2.0*pi*f
    z_source = complex(R_CARTRIDGE, w*L_CARTRIDGE)
    y_couple = 1j*w*C_COUPLING
    y_aa = (1.0/z_source + 1.0/R_LOAD
            + 1j*w*(C_FIXED_PF+cable_pf)*1e-12 + y_couple)
    y_gg = y_couple + 1.0/R_GRID + 1j*w*cmiller_pf*1e-12
    determinant = y_aa*y_gg - y_couple*y_couple

    # Norton current-noise PSDs of the three resistors, A^2/Hz.
    s_cartridge_i = 4.0*K_B*TEMPERATURE_K*R_CARTRIDGE/abs(z_source)**2
    s_load_i = 4.0*K_B*TEMPERATURE_K/R_LOAD
    s_grid_i = 4.0*K_B*TEMPERATURE_K/R_GRID

    # Transfer from each Norton source to the E88CC grid node.
    h_a_to_g = y_couple/determinant
    h_g_to_g = y_aa/determinant
    s_cartridge_v = abs(h_a_to_g)**2*s_cartridge_i
    s_load_v = abs(h_a_to_g)**2*s_load_i
    s_grid_v = abs(h_g_to_g)**2*s_grid_i
    return s_cartridge_v, s_load_v, s_grid_v


def equilibrium_noise_psd(f, cmiller_pf, cable_pf):
    """Independent check using Sv=4kT Re{Zth} for passive equal-temperature network."""
    w = 2.0*pi*f
    z_source = complex(R_CARTRIDGE, w*L_CARTRIDGE)
    z_couple = 1.0/(1j*w*C_COUPLING)
    z_connector = 1.0/(1.0/z_source + 1.0/R_LOAD
                       + 1j*w*(C_FIXED_PF+cable_pf)*1e-12)
    z_grid = 1.0/(1.0/R_GRID + 1j*w*cmiller_pf*1e-12)
    z_th = 1.0/(1.0/z_grid + 1.0/(z_couple+z_connector))
    return 4.0*K_B*TEMPERATURE_K*z_th.real


def calculate(cmiller_pf, total_cap_pf, output_load_ohm=100e3):
    cable_pf = total_cap_pf - C_FIXED_PF - cmiller_pf
    frequencies = [
        F_MIN*(F_MAX/F_MIN)**(i/(POINTS-1))
        for i in range(POINTS)
    ]
    spectra = {
        "cartridge": [], "49k_load": [], "1M_grid": [],
        "total": [], "equilibrium": []
    }
    max_relative_crosscheck_error = 0.0

    for f in frequencies:
        parts = noise_components(f, cmiller_pf, cable_pf)
        total = sum(parts)
        equilibrium = equilibrium_noise_psd(f, cmiller_pf, cable_pf)
        if equilibrium > 0.0:
            max_relative_crosscheck_error = max(
                max_relative_crosscheck_error,
                abs(total-equilibrium)/equilibrium
            )
        h2 = abs(stage_transfer(f, output_load_ohm))**2
        spectra["cartridge"].append(parts[0]*h2)
        spectra["49k_load"].append(parts[1]*h2)
        spectra["1M_grid"].append(parts[2]*h2)
        spectra["total"].append(total*h2)
        spectra["equilibrium"].append(equilibrium*h2)

    output_noise = {
        key: sqrt(trapz(frequencies, values))
        for key, values in spectra.items()
    }
    gain_1k = abs(stage_transfer(1_000.0, output_load_ohm))
    return {
        "Miller_pF": cmiller_pf,
        "total_capacitance_pF": total_cap_pf,
        "external_cable_pF": cable_pf,
        "cartridge_output_noise_uV": output_noise["cartridge"]*1e6,
        "49k_load_output_noise_uV": output_noise["49k_load"]*1e6,
        "1M_grid_output_noise_uV": output_noise["1M_grid"]*1e6,
        "total_output_noise_uV": output_noise["total"]*1e6,
        "equivalent_grid_noise_uV": output_noise["total"]/gain_1k*1e6,
        "equilibrium_crosscheck_uV": output_noise["equilibrium"]*1e6,
        "max_relative_crosscheck_error": max_relative_crosscheck_error,
    }


def main():
    print("RIAA-weighted MM input passive-network noise")
    print("T=293.15 K; bandwidth=20 Hz-20 kHz; 300001 log points")
    for output_load in (100e3, 50e3):
        print(f"\\nQ4 output load: {output_load/1e3:.1f} kOhm")
        print(f"Small-signal phono gain at 1 kHz: "
              f"{20.0*log10(abs(stage_transfer(1000.0, output_load))):.6f} dB")
        for cm, label in ((CM_JJ_PF, "JJ typical Miller"),
                          (CM_KOREN_PF, "Koren Miller")):
            print(label)
            for total in (150.0, 200.0, 250.0, 300.0):
                print(calculate(cm, total, output_load))


if __name__ == "__main__":
    main()
