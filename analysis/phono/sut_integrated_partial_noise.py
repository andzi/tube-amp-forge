#!/usr/bin/env python3
"""Partial integrated noise comparison for LL1941 SUT-fed MC cartridges.

Combines the existing Blencowe tube-noise and N1 RIAA-resistor noise
calculations with a secondary-side LL1941 Thevenin source model. The input
network includes source/winding DCR, 47 kOhm secondary load, 1 Megohm grid
return, 2.2 uF coupling and 50 pF fixed + JJ-typical Miller capacitance.

This is a partial analytical estimate, not a complete MC noise/SNR model.
"""
from math import log10, sqrt

from mm_full_chain_ac_response import stage_transfer
from mm_blencowe_noise_screen import calculate as calculate_tube_noise
from mm_riaa_network_noise import resistor_noise_output_psd, equilibrium_crosscheck
from mm_stage_resistor_noise import calculate as calculate_stage_resistor_noise
from mm_grid_reference_noise import calculate as calculate_grid_reference_noise

K_B = 1.380649e-23
TEMPERATURE_K = 293.15
LOAD_OHM = 47_000.0
GRID_OHM = 1_000_000.0
COUPLING_F = 2.2e-6
FIXED_CAP_F = 50e-12
MILLER_CAP_F = 31.24e-12
F_MIN, F_MAX, POINTS = 200.0, 20_000.0, 100_001

# Manufacturer cartridge reference cases; resistive proxy at 1 kHz.
CARTRIDGES = {
    "Denon DL-103": {"source_ohm": 40.0, "output_v": 0.3e-3},
    "Ortofon MC Quintet Red": {"source_ohm": 7.0, "output_v": 0.5e-3},
}

# LL1941 winding DCR: each primary 0.8 ohm, each secondary 105 ohm.
# 1:16 uses two primary windings in series; 1:32 uses them in parallel.
RATIOS = {
    16: {"primary_dcr_ohm": 1.6, "secondary_dcr_ohm": 210.0},
    32: {"primary_dcr_ohm": 0.4, "secondary_dcr_ohm": 210.0},
}

CASES = (
    ("Denon DL-103", 16),
    ("Ortofon MC Quintet Red", 16),
    ("Ortofon MC Quintet Red", 32),
)


def trapz(x, y):
    return sum((x[i + 1] - x[i]) * (y[i + 1] + y[i]) * 0.5
               for i in range(len(x) - 1))


def integrate(frequencies, psd):
    return sqrt(trapz(frequencies, psd))


def sut_equivalent(cartridge, ratio):
    c = CARTRIDGES[cartridge]
    t = RATIOS[ratio]
    rth = ratio**2 * (c["source_ohm"] + t["primary_dcr_ohm"]) + t["secondary_dcr_ohm"]
    voc = ratio * c["output_v"]
    reflected_load = t["primary_dcr_ohm"] + (
        LOAD_OHM + t["secondary_dcr_ohm"]
    ) / ratio**2
    return rth, voc, reflected_load


def input_network(f, rth):
    """Return three uncorrelated Norton-noise PSDs at the E88CC grid."""
    w = 2.0 * 3.141592653589793 * f
    y_c = 1j * w * COUPLING_F
    y_aa = 1.0 / rth + 1.0 / LOAD_OHM + 1j * w * FIXED_CAP_F + y_c
    y_gg = y_c + 1.0 / GRID_OHM + 1j * w * MILLER_CAP_F
    det = y_aa * y_gg - y_c * y_c

    h_a_to_g = y_c / det
    h_g_to_g = y_aa / det
    s_source = 4.0 * K_B * TEMPERATURE_K / rth
    s_load = 4.0 * K_B * TEMPERATURE_K / LOAD_OHM
    s_grid = 4.0 * K_B * TEMPERATURE_K / GRID_OHM
    return (
        abs(h_a_to_g)**2 * s_source,
        abs(h_a_to_g)**2 * s_load,
        abs(h_g_to_g)**2 * s_grid,
    )


def signal_transfer_to_grid(f, rth):
    """Transfer from open-circuit secondary Thevenin voltage to tube grid."""
    w = 2.0 * 3.141592653589793 * f
    y_c = 1j * w * COUPLING_F
    y_aa = 1.0 / rth + 1.0 / LOAD_OHM + 1j * w * FIXED_CAP_F + y_c
    y_gg = y_c + 1.0 / GRID_OHM + 1j * w * MILLER_CAP_F
    det = y_aa * y_gg - y_c * y_c
    return y_c / (det * rth)


def equilibrium_input_psd(f, rth):
    """4kT Re{Zth} at the grid node, for source/load/grid resistors at T."""
    w = 2.0 * 3.141592653589793 * f
    y_c = 1j * w * COUPLING_F
    y_aa = 1.0 / rth + 1.0 / LOAD_OHM + 1j * w * FIXED_CAP_F + y_c
    y_gg = y_c + 1.0 / GRID_OHM + 1j * w * MILLER_CAP_F
    det = y_aa * y_gg - y_c * y_c
    z_th = y_aa / det
    return 4.0 * K_B * TEMPERATURE_K * z_th.real


def calculate_input_noise(rth, frequencies, output_load_ohm):
    spectra = [[], [], []]
    max_error = 0.0
    for f in frequencies:
        parts = input_network(f, rth)
        eq = equilibrium_input_psd(f, rth)
        if eq > 0.0:
            max_error = max(max_error, abs(sum(parts) - eq) / eq)
        h2 = abs(stage_transfer(f, output_load_ohm))**2
        for i in range(3):
            spectra[i].append(parts[i] * h2)
    return [integrate(frequencies, s) for s in spectra], max_error


def calculate_riaa_noise(frequencies, output_load_ohm):
    spectra = [[], [], []]
    max_error = 0.0
    for f in frequencies:
        parts = resistor_noise_output_psd(f, output_load_ohm)
        eq = equilibrium_crosscheck(f, output_load_ohm)
        if eq > 0.0:
            max_error = max(max_error, abs(sum(parts) - eq) / eq)
        for i in range(3):
            spectra[i].append(parts[i])
    return [integrate(frequencies, s) for s in spectra], max_error


def main():
    frequencies = [
        F_MIN * (F_MAX / F_MIN) ** (i / (POINTS - 1))
        for i in range(POINTS)
    ]

    for output_load in (100e3, 50e3):
        tube_stage_uV, tube_total_uV = calculate_tube_noise(output_load)
        stage_resistor_uV, stage_resistor_total_uV = calculate_stage_resistor_noise(output_load)
        grid_reference_uV, grid_reference_total_uV = calculate_grid_reference_noise(output_load)
        riaa_noise, riaa_error = calculate_riaa_noise(frequencies, output_load)
        riaa_total_uV = sqrt(sum(x*x for x in riaa_noise)) * 1e6

        print(f"\\nMC partial noise budget; Q4 load={output_load/1e3:.1f} kOhm")
        print(f"Bandwidth: {F_MIN:.0f} Hz–{F_MAX:.0f} Hz; {POINTS} log points")
        print(f"Temperature: {TEMPERATURE_K:.2f} K")
        print(f"Blencowe tube-noise RSS: {tube_total_uV:.6f} uV RMS")
        print("Stage plate/cathode/output-load resistor terms (uV RMS): " +
              " / ".join(f"{x:.6f}" for x in stage_resistor_uV))
        print(f"Stage resistor/output-load RSS: {stage_resistor_total_uV:.6f} uV RMS")
        print("Q2/Q4 1 MOhm grid-reference resistor terms (uV RMS): " +
              " / ".join(f"{x * 1e6:.6f}" for x in grid_reference_uV))
        print(f"Q2/Q4 grid-reference resistor RSS: {grid_reference_total_uV * 1e6:.6f} uV RMS")
        print(f"N1 RIAA resistor RSS: {riaa_total_uV:.6f} uV RMS")
        print(f"N1 equilibrium cross-check max relative error: {riaa_error:.3e}")

        for cartridge, ratio in CASES:
            rth, voc, cartridge_load = sut_equivalent(cartridge, ratio)
            input_parts, input_error = calculate_input_noise(rth, frequencies, output_load)
            input_uV = [x * 1e6 for x in input_parts]
            input_total_uV = sqrt(sum(x*x for x in input_parts)) * 1e6
            total_uV = sqrt(
                tube_total_uV**2 + stage_resistor_total_uV**2
                + (grid_reference_total_uV * 1e6)**2
                + riaa_total_uV**2 + input_total_uV**2
            )
            hgrid = signal_transfer_to_grid(1000.0, rth)
            output_signal = abs(voc * hgrid * stage_transfer(1000.0, output_load))
            partial_snr = 20.0 * log10(output_signal / (total_uV * 1e-6))
            print(f"\\n{cartridge}, LL1941 1:{ratio}")
            print(f"  effective cartridge load: {cartridge_load:.3f} ohm")
            print(f"  secondary Thevenin resistance: {rth:.3f} ohm")
            print(f"  output at 1 kHz: {output_signal:.6f} V RMS")
            print("  source / 47k load / 1M grid noise: " +
                  " / ".join(f"{x:.4f}" for x in input_uV) + " uV RMS")
            print(f"  input-network RSS: {input_total_uV:.4f} uV RMS")
            print(f"  partial all-source RSS: {total_uV:.4f} uV RMS")
            print(f"  partial signal/noise ratio: {partial_snr:.2f} dB (not a compliance result)")
            print(f"  input equilibrium cross-check max relative error: {input_error:.3e}")


if __name__ == "__main__":
    main()
