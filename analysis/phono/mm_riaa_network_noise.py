#!/usr/bin/env python3
"""RIAA-network resistor thermal-noise screen.

Uses a 4-node nodal model of the passive N1 network and propagates R1, R2
and the 1 Megohm ECC83S grid-return resistor noise through the post-RIAA
ECC83S gain stage and final follower. The 90 ohm follower output resistance
is included as a noiseless source termination; its actual tube noise is
excluded and must be modeled separately.
"""
from math import pi, sqrt, log10

from mm_full_chain_ac_response import (
    GM3, RP3, GM4, RP4, cc_gain, follower_gain, stage_transfer
)

K_B = 1.380649e-23
TEMPERATURE_K = 293.15
R_SOURCE = 90.0
R1, R2, R_GRID = 10.2e3, 806.0, 1e6
C_INPUT, C1, C2, C_OUTPUT, C_GRID = 22e-6, 293e-9, 100e-9, 2.2e-6, 170e-12
R_POST_PLATE, R_POST_CATHODE, C_POST_BYPASS = 180e3, 1.5e3, 470e-6
R_FINAL_CATHODE, R_OUTPUT = 40.2e3, 100e3
F_MIN, F_MAX, POINTS = 20.0, 20_000.0, 300_001


def solve_linear(matrix, rhs):
    a = [list(map(complex, row)) for row in matrix]
    b = list(map(complex, rhs))
    n = len(b)
    for col in range(n):
        pivot = max(range(col, n), key=lambda row: abs(a[row][col]))
        if abs(a[pivot][col]) < 1e-30:
            raise ValueError("Singular RIAA noise matrix")
        a[col], a[pivot] = a[pivot], a[col]
        b[col], b[pivot] = b[pivot], b[col]
        p = a[col][col]
        for j in range(col, n):
            a[col][j] /= p
        b[col] /= p
        for row in range(n):
            if row == col:
                continue
            factor = a[row][col]
            for j in range(col, n):
                a[row][j] -= factor*a[col][j]
            b[row] -= factor*b[col]
    return b


def nodal_matrix(f):
    s = 1j*2.0*pi*f
    z_input_cap = 1.0/(s*C_INPUT)
    y_source = 1.0/(R_SOURCE+z_input_cap)
    g1 = 1.0/R1
    y_c1 = s*C1
    y_cout = s*C_OUTPUT
    y_d = 1.0/R2+s*C2
    y_grid = 1.0/R_GRID+s*C_GRID
    # Node order: A (after input cap), B (R1/C1/Cout junction),
    # D (C1/R2/C2 junction), C (ECC83S grid/output node).
    return [
        [y_source+g1, -g1, 0j, 0j],
        [-g1, g1+y_c1+y_cout, -y_c1, -y_cout],
        [0j, -y_c1, y_c1+y_d, 0j],
        [0j, -y_cout, 0j, y_cout+y_grid],
    ]


def post_riaa_transfer(f, output_load_ohm=R_OUTPUT):
    s = 1j*2.0*pi*f
    load_grid = R_GRID+1.0/(s*22e-6)
    a3 = cc_gain(GM3, RP3, R_POST_PLATE, load_grid,
                 R_POST_CATHODE, C_POST_BYPASS, f)
    load_output = 1.0/(s*22e-6)+output_load_ohm
    a4 = follower_gain(GM4, RP4, R_FINAL_CATHODE, load_output)
    output_coupling = output_load_ohm/load_output
    return a3*a4*output_coupling


def resistor_noise_output_psd(f, output_load_ohm=R_OUTPUT):
    y = nodal_matrix(f)
    sources = (
        ([1.0, -1.0, 0.0, 0.0], 4.0*K_B*TEMPERATURE_K/R1),
        ([0.0, 0.0, 1.0, 0.0], 4.0*K_B*TEMPERATURE_K/R2),
        ([0.0, 0.0, 0.0, 1.0], 4.0*K_B*TEMPERATURE_K/R_GRID),
    )
    downstream = abs(post_riaa_transfer(f, output_load_ohm))**2
    result = []
    for vector, current_psd in sources:
        voltage = solve_linear(y, vector)[3]
        result.append(abs(voltage)**2*current_psd*downstream)
    return result


def equilibrium_crosscheck(f, output_load_ohm=R_OUTPUT):
    """4kT Re{Zth} minus the modeled 90 ohm source resistor's own noise."""
    y = nodal_matrix(f)
    z_th = solve_linear(y, [0.0, 0.0, 0.0, 1.0])[3]
    total_psd = 4.0*K_B*TEMPERATURE_K*z_th.real

    s = 1j*2.0*pi*f
    z_input_cap = 1.0/(s*C_INPUT)
    source_norton_psd = (
        4.0*K_B*TEMPERATURE_K*R_SOURCE
        / abs(R_SOURCE+z_input_cap)**2
    )
    h_source_to_output_grid = solve_linear(
        y, [1.0, 0.0, 0.0, 0.0]
    )[3]
    source_psd = abs(h_source_to_output_grid)**2*source_norton_psd
    return (total_psd-source_psd)*abs(post_riaa_transfer(f, output_load_ohm))**2


def trapz(x, y):
    return sum((x[i+1]-x[i])*(y[i+1]+y[i])*0.5
               for i in range(len(x)-1))


def calculate(output_load_ohm=R_OUTPUT):
    frequencies = [
        F_MIN*(F_MAX/F_MIN)**(i/(POINTS-1))
        for i in range(POINTS)
    ]
    spectra = [[], [], []]
    check_spectrum = []
    max_crosscheck_error = 0.0
    for f in frequencies:
        parts = resistor_noise_output_psd(f, output_load_ohm)
        for i in range(3):
            spectra[i].append(parts[i])
        check = equilibrium_crosscheck(f, output_load_ohm)
        check_spectrum.append(check)
        total = sum(parts)
        if check > 0.0:
            max_crosscheck_error = max(
                max_crosscheck_error, abs(total-check)/check
            )

    noises = [sqrt(trapz(frequencies, values)) for values in spectra]
    total_noise = sqrt(sum(x*x for x in noises))
    check_noise = sqrt(trapz(frequencies, check_spectrum))
    gain_1k = abs(stage_transfer(1_000.0, output_load_ohm))
    return {
        "R1_10k2_output_noise_uV": noises[0]*1e6,
        "R2_806_output_noise_uV": noises[1]*1e6,
        "Rgrid_1M_output_noise_uV": noises[2]*1e6,
        "total_RIAA_resistor_noise_uV": total_noise*1e6,
        "equivalent_G1_noise_uV": total_noise/gain_1k*1e6,
        "equilibrium_crosscheck_uV": check_noise*1e6,
        "max_relative_crosscheck_error": max_crosscheck_error,
        "small_signal_gain_1k_dB": 20.0*log10(gain_1k),
    }


def main():
    for output_load in (100e3, 50e3):
        print(f"\\nQ4 output load: {output_load/1e3:.1f} kOhm")
        print("RIAA N1 resistor thermal noise, 293.15 K, 20 Hz-20 kHz")
        print("90 ohm E88CC follower output resistance used as noiseless source termination")
        print(calculate(output_load))


if __name__ == "__main__":
    main()
