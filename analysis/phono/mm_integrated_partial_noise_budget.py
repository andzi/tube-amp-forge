#!/usr/bin/env python3
"""Consistent-bandwidth partial MM phono noise budget.

Combines the existing Blencowe empirical tube-noise screen with the
cartridge/input passive-network thermal-noise model and N1 RIAA resistor
thermal-noise model. All terms are integrated over 200 Hz–20 kHz so the
paper-derived tube-noise term is not extrapolated below its stated test band.

This is a partial analytical estimate, not a complete noise floor or S/N
prediction. See the companion report for exclusions and model limitations.
"""
from math import sqrt

from mm_full_chain_ac_response import stage_transfer
from mm_blencowe_noise_screen import calculate as calculate_tube_noise
from mm_input_riaa_weighted_noise import (
    TEMPERATURE_K, noise_components, equilibrium_noise_psd,
)
from mm_riaa_network_noise import (
    resistor_noise_output_psd, equilibrium_crosscheck,
)
from mm_stage_resistor_noise import calculate as calculate_stage_resistor_noise
from mm_grid_reference_noise import calculate as calculate_grid_reference_noise

F_MIN, F_MAX, POINTS = 200.0, 20_000.0, 100_001
TOTAL_CAP_PF = (150.0, 200.0, 250.0, 300.0)
MILLER_CASES = (
    ("JJ datasheet-typical estimate", 31.24),
    ("Koren-model estimate (unvalidated)", 49.93),
)


def trapz(x, y):
    return sum((x[i + 1] - x[i]) * (y[i + 1] + y[i]) * 0.5
               for i in range(len(x) - 1))


def integrate_output_psd(frequencies, psd_values):
    return sqrt(trapz(frequencies, psd_values))


def calculate_input_noise(cmiller_pf, total_cap_pf, frequencies, output_load_ohm):
    cable_pf = total_cap_pf - 50.0 - cmiller_pf
    if cable_pf < 0.0:
        raise ValueError("Total capacitance is below fixed plus Miller capacitance")
    spectra = [[], [], []]
    check_error = 0.0
    for f in frequencies:
        parts = noise_components(f, cmiller_pf, cable_pf)
        equilibrium = equilibrium_noise_psd(f, cmiller_pf, cable_pf)
        total = sum(parts)
        if equilibrium > 0.0:
            check_error = max(check_error, abs(total - equilibrium) / equilibrium)
        h2 = abs(stage_transfer(f, output_load_ohm)) ** 2
        for i in range(3):
            spectra[i].append(parts[i] * h2)
    rms = [integrate_output_psd(frequencies, s) for s in spectra]
    return cable_pf, rms, check_error


def calculate_riaa_resistor_noise(frequencies, output_load_ohm):
    spectra = [[], [], []]
    check_error = 0.0
    for f in frequencies:
        parts = resistor_noise_output_psd(f, output_load_ohm)
        equilibrium = equilibrium_crosscheck(f, output_load_ohm)
        total = sum(parts)
        if equilibrium > 0.0:
            check_error = max(check_error, abs(total - equilibrium) / equilibrium)
        for i in range(3):
            spectra[i].append(parts[i])
    return [integrate_output_psd(frequencies, s) for s in spectra], check_error


def main():
    frequencies = [
        F_MIN * (F_MAX / F_MIN) ** (i / (POINTS - 1))
        for i in range(POINTS)
    ]

    for output_load in (100e3, 50e3):
        tube_stage_uV, tube_total_uV = calculate_tube_noise(output_load)
        stage_resistor_uV, stage_resistor_total_uV = calculate_stage_resistor_noise(output_load)
        grid_reference_uV, grid_reference_total_uV = calculate_grid_reference_noise(output_load)
        riaa_rms, riaa_error = calculate_riaa_resistor_noise(frequencies, output_load)

        print(f"\\nPartial MM phono noise budget; Q4 load={output_load/1e3:.1f} kOhm")
        print(f"Bandwidth: {F_MIN:.0f} Hz–{F_MAX:.0f} Hz; points: {POINTS}")
        print(f"Temperature for resistor noise: {TEMPERATURE_K:.2f} K")
        print("Blencowe tube terms (uV RMS): " +
              ", ".join(f"{x:.6f}" for x in tube_stage_uV))
        print(f"Blencowe tube RSS: {tube_total_uV:.6f} uV RMS")
        print("Stage plate/cathode/output-load resistor terms (uV RMS): " +
              ", ".join(f"{x:.6f}" for x in stage_resistor_uV))
        print(f"Stage resistor/output-load RSS: {stage_resistor_total_uV:.6f} uV RMS")
        print("Q2/Q4 1 MOhm grid-reference resistor terms (uV RMS): " +
              ", ".join(f"{x * 1e6:.6f}" for x in grid_reference_uV))
        print(f"Q2/Q4 grid-reference resistor RSS: {grid_reference_total_uV * 1e6:.6f} uV RMS")
        print("N1 RIAA resistor terms (R1, R2, 1M grid), uV RMS: " +
              ", ".join(f"{x * 1e6:.6f}" for x in riaa_rms))
        print(f"N1 RIAA resistor RSS: {sqrt(sum(x*x for x in riaa_rms))*1e6:.6f} uV RMS")
        print(f"RIAA resistor equilibrium cross-check max relative error: {riaa_error:.3e}")

        for label, cmiller_pf in MILLER_CASES:
            print(f"\\nInput capacitance case: {label}; Miller={cmiller_pf:.2f} pF")
            for total_cap_pf in TOTAL_CAP_PF:
                cable_pf, input_rms, input_error = calculate_input_noise(
                    cmiller_pf, total_cap_pf, frequencies, output_load
                )
                input_uV = [x * 1e6 for x in input_rms]
                input_total = sqrt(sum(x*x for x in input_rms))
                subtotal = sqrt(
                    tube_total_uV**2
                    + stage_resistor_total_uV**2
                    + (grid_reference_total_uV * 1e6)**2
                    + input_total**2 * 1e12
                    + sum(x*x for x in riaa_rms) * 1e12
                )
                print(
                    f"total C={total_cap_pf:.0f} pF; cable={cable_pf:.2f} pF; "
                    f"cartridge/load/grid={input_uV[0]:.4f}/"
                    f"{input_uV[1]:.4f}/{input_uV[2]:.4f} uV; "
                    f"input RSS={input_total*1e6:.4f} uV; "
                    f"partial all-source RSS={subtotal:.4f} uV; "
                    f"input equilibrium error={input_error:.3e}"
                )


if __name__ == "__main__":
    main()
