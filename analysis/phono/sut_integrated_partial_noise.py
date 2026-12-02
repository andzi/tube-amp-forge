#!/usr/bin/env python3
"""Partial integrated noise comparison for LL1941 SUT-fed MC cartridges.

Combines the Blencowe tube-noise and N1 RIAA-resistor noise calculations
with a secondary-side LL1941 Thevenin source model. Supports both the
49.3 kOhm connector resistor (approximately 47 kOhm effective at 1 kHz with the coupled 1 MOhm grid return) and E96 secondary-load options for 40/100/500 ohm
cartridge-referred loads.

This is a partial analytical estimate, not a complete MC noise/SNR model.
Run from the repository root:
    python analysis/phono/sut_integrated_partial_noise.py
"""
from math import log10, sqrt

from mm_full_chain_ac_response import stage_transfer
from mm_blencowe_noise_screen import calculate as calculate_tube_noise
from mm_riaa_network_noise import resistor_noise_output_psd, equilibrium_crosscheck
from mm_stage_resistor_noise import calculate as calculate_stage_resistor_noise
from mm_grid_reference_noise import calculate as calculate_grid_reference_noise

K_B = 1.380649e-23
TEMPERATURE_K = 293.15
LOAD_OHM = 49_300.0
GRID_OHM = 1_000_000.0
COUPLING_F = 2.2e-6
FIXED_CAP_F = 50e-12
MILLER_CAP_F = 31.24e-12
F_MIN, F_MAX, POINTS = 200.0, 20_000.0, 100_001

CARTRIDGES = {
    "Denon DL-103": {"source_ohm": 40.0, "output_v": 0.3e-3},
    "Ortofon MC Quintet Red": {"source_ohm": 7.0, "output_v": 0.5e-3},
}
RATIOS = {
    16: {"primary_dcr_ohm": 1.6, "secondary_dcr_ohm": 210.0},
    32: {"primary_dcr_ohm": 0.4, "secondary_dcr_ohm": 210.0},
}
CASES = (
    ("Denon DL-103", 16),
    ("Denon DL-103", 32),
    ("Ortofon MC Quintet Red", 16),
    ("Ortofon MC Quintet Red", 32),
)


def parallel(a, b):
    return 1.0 / (1.0 / a + 1.0 / b)


# E96 total secondary loads from the PH-003 reflected-load calculation.
LOAD_CASES = {
    # E96 arrangements corrected for the 1 MOhm grid return, 2.2 uF
    # coupling capacitor, 50 pF fixed shunt and 31.24 pF E88CC input.
    # The 49.3 kOhm connector resistor is retained only for the 40/100 ohm
    # settings where it is in parallel with the added resistor. The 1 MOhm
    # grid-return branch is included separately in the complex network.
    16: (
        (40.0, parallel(49.3e3, 12.1e3)),
        (100.0, parallel(49.3e3, 59e3)),
        (500.0, 147e3),
    ),
    32: (
        (40.0, parallel(49.3e3, 287e3)),
        (100.0, 116e3),
        (500.0, 1.24e6),
    ),
}


def trapz(x, y):
    return sum((x[i + 1] - x[i]) * (y[i + 1] + y[i]) * 0.5
               for i in range(len(x) - 1))


def integrate(frequencies, psd):
    return sqrt(trapz(frequencies, psd))


def secondary_load_impedance(frequency_hz, secondary_load_ohm):
    """Complex secondary load including the actual MM grid-return branch."""
    w = 2.0 * 3.141592653589793 * frequency_hz
    y_fixed = 1j * w * FIXED_CAP_F
    y_coupling = 1j * w * COUPLING_F
    z_grid = 1.0 / (1.0 / GRID_OHM + 1j * w * MILLER_CAP_F)
    z_grid_branch = 1.0 / y_coupling + z_grid
    return 1.0 / (1.0 / secondary_load_ohm + y_fixed + 1.0 / z_grid_branch)


def sut_equivalent(cartridge, ratio, secondary_load_ohm=LOAD_OHM):
    c = CARTRIDGES[cartridge]
    t = RATIOS[ratio]
    rth = ratio**2 * (c["source_ohm"] + t["primary_dcr_ohm"]) + t["secondary_dcr_ohm"]
    voc = ratio * c["output_v"]
    z_secondary = secondary_load_impedance(1000.0, secondary_load_ohm)
    reflected_load = t["primary_dcr_ohm"] + (
        t["secondary_dcr_ohm"] + z_secondary
    ) / ratio**2
    return rth, voc, reflected_load


def input_network(f, rth, secondary_load_ohm=LOAD_OHM):
    """Return three uncorrelated Norton-noise PSDs at the E88CC grid."""
    w = 2.0 * 3.141592653589793 * f
    y_c = 1j * w * COUPLING_F
    y_aa = 1.0 / rth + 1.0 / secondary_load_ohm + 1j * w * FIXED_CAP_F + y_c
    y_gg = y_c + 1.0 / GRID_OHM + 1j * w * MILLER_CAP_F
    det = y_aa * y_gg - y_c * y_c

    h_a_to_g = y_c / det
    h_g_to_g = y_aa / det
    s_source = 4.0 * K_B * TEMPERATURE_K / rth
    s_load = 4.0 * K_B * TEMPERATURE_K / secondary_load_ohm
    s_grid = 4.0 * K_B * TEMPERATURE_K / GRID_OHM
    return (
        abs(h_a_to_g)**2 * s_source,
        abs(h_a_to_g)**2 * s_load,
        abs(h_g_to_g)**2 * s_grid,
    )


def signal_transfer_to_grid(f, rth, secondary_load_ohm=LOAD_OHM):
    """Transfer from open-circuit secondary Thevenin voltage to tube grid."""
    w = 2.0 * 3.141592653589793 * f
    y_c = 1j * w * COUPLING_F
    y_aa = 1.0 / rth + 1.0 / secondary_load_ohm + 1j * w * FIXED_CAP_F + y_c
    y_gg = y_c + 1.0 / GRID_OHM + 1j * w * MILLER_CAP_F
    det = y_aa * y_gg - y_c * y_c
    return y_c / (det * rth)


def equilibrium_input_psd(f, rth, secondary_load_ohm=LOAD_OHM):
    """4kT Re{Zth} at the grid node, for source/load/grid resistors at T."""
    w = 2.0 * 3.141592653589793 * f
    y_c = 1j * w * COUPLING_F
    y_aa = 1.0 / rth + 1.0 / secondary_load_ohm + 1j * w * FIXED_CAP_F + y_c
    y_gg = y_c + 1.0 / GRID_OHM + 1j * w * MILLER_CAP_F
    det = y_aa * y_gg - y_c * y_c
    z_th = y_aa / det
    return 4.0 * K_B * TEMPERATURE_K * z_th.real


def calculate_input_noise(rth, frequencies, output_load_ohm,
                          secondary_load_ohm=LOAD_OHM):
    spectra = [[], [], []]
    max_error = 0.0
    for f in frequencies:
        parts = input_network(f, rth, secondary_load_ohm)
        eq = equilibrium_input_psd(f, rth, secondary_load_ohm)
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


def common_noise_groups(frequencies, output_load_ohm):
    tube_stage_uV, tube_total_uV = calculate_tube_noise(output_load_ohm)
    stage_resistor_uV, stage_resistor_total_uV = calculate_stage_resistor_noise(output_load_ohm)
    grid_reference_uV, grid_reference_total_uV = calculate_grid_reference_noise(output_load_ohm)
    riaa_noise, riaa_error = calculate_riaa_noise(frequencies, output_load_ohm)
    riaa_total_uV = sqrt(sum(x*x for x in riaa_noise)) * 1e6
    return tube_total_uV, stage_resistor_total_uV, grid_reference_total_uV * 1e6, riaa_total_uV, riaa_error


def report_case(cartridge, ratio, secondary_load_ohm, target_load,
                frequencies, output_load_ohm, common):
    rth, voc, cartridge_load = sut_equivalent(cartridge, ratio, secondary_load_ohm)
    input_parts, input_error = calculate_input_noise(
        rth, frequencies, output_load_ohm, secondary_load_ohm
    )
    input_uV = [x * 1e6 for x in input_parts]
    input_total_uV = sqrt(sum(x*x for x in input_parts)) * 1e6
    tube_uV, stage_uV, gridref_uV, riaa_uV, _ = common
    total_uV = sqrt(
        tube_uV**2 + stage_uV**2 + gridref_uV**2
        + riaa_uV**2 + input_total_uV**2
    )
    hgrid = signal_transfer_to_grid(1000.0, rth, secondary_load_ohm)
    output_signal = abs(voc * hgrid * stage_transfer(1000.0, output_load_ohm))
    partial_snr = 20.0 * log10(output_signal / (total_uV * 1e-6))
    target_label = "49.3 kOhm connector termination (47 kOhm effective at 1 kHz)" if target_load is None else f"{target_load:.0f} ohm"
    secondary_label = (
        f"{secondary_load_ohm/1e3:.3f} kOhm"
        if secondary_load_ohm >= 1e3 else f"{secondary_load_ohm:.1f} ohm"
    )
    print(
        f"{cartridge}, 1:{ratio}, target={target_label}, "
        f"actual Z={cartridge_load.real:.3f}{cartridge_load.imag:+.3f}j ohm "
        f"(|Z|={abs(cartridge_load):.3f} ohm), secondary={secondary_label}"
    )
    if cartridge == "Denon DL-103" and cartridge_load.real < 100.0:
        print("  WARNING: reflected load real part is below the manufacturer's >=100 ohm minimum; sensitivity only")
    print(f"  Q1 grid signal after coupling: {abs(voc*hgrid)*1e3:.4f} mV RMS")
    print(f"  phono output: {output_signal:.6f} V RMS")
    print("  source / secondary-load / 1M grid noise: " +
          " / ".join(f"{x:.4f}" for x in input_uV) + " uV RMS")
    print(f"  input-network RSS: {input_total_uV:.4f} uV RMS")
    print(f"  partial all-source RSS: {total_uV:.4f} uV RMS")
    print(f"  partial S/N: {partial_snr:.2f} dB (not a compliance result)")
    print(f"  input equilibrium cross-check max relative error: {input_error:.3e}")


def main():
    frequencies = [
        F_MIN * (F_MAX / F_MIN) ** (i / (POINTS - 1))
        for i in range(POINTS)
    ]

    for output_load in (100e3, 50e3):
        common = common_noise_groups(frequencies, output_load)
        print(f"\nMC partial noise budget; Q4 output load={output_load/1e3:.1f} kOhm")
        print(f"Bandwidth: {F_MIN:.0f} Hz–{F_MAX:.0f} Hz; {POINTS} log points")
        print(f"Common noise RSS terms: tube={common[0]:.4f}, stage={common[1]:.4f}, "
              f"gridref={common[2]:.4f}, N1={common[3]:.4f} uV RMS")
        for cartridge, ratio in CASES:
            report_case(cartridge, ratio, LOAD_OHM, None, frequencies, output_load, common)

    output_load = 50e3
    common = common_noise_groups(frequencies, output_load)
    print(f"\nSelectable secondary-load sweep; Q4 output load={output_load/1e3:.1f} kOhm")
    for cartridge, ratio in CASES:
        for target_load, secondary_load in LOAD_CASES[ratio]:
            report_case(cartridge, ratio, secondary_load, target_load,
                        frequencies, output_load, common)

    output_load = 100e3
    common = common_noise_groups(frequencies, output_load)
    print(f"\nSelectable secondary-load sweep; Q4 output load={output_load/1e3:.1f} kOhm")
    for cartridge, ratio in CASES:
        for target_load, secondary_load in LOAD_CASES[ratio]:
            report_case(cartridge, ratio, secondary_load, target_load,
                        frequencies, output_load, common)


if __name__ == "__main__":
    main()
