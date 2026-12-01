#!/usr/bin/env python3
"""Thermal noise of the two 1 MOhm follower grid-reference resistors.

The 80 V VREF is treated as an ideal, noiseless AC ground to isolate the
Johnson noise of the two 1 MOhm grid-return resistors. JJ datasheet-typical
grid capacitances provide first-order RC loading estimates. Reference-source
noise/output impedance, parasitics and channel coupling are separate omissions.
"""
from math import pi, sqrt

from mm_full_chain_ac_response import (
    GM2, RP2, GM3, RP3, GM4, RP4,
    cc_gain, follower_gain, riaa_zin, riaa_node_to_grid,
)

K_B = 1.380649e-23
TEMPERATURE_K = 293.15
R_GRID = 1e6
C_GRID_Q2 = 3.1e-12  # JJ E88CC Cgk + first-order Miller residual, typical
C_GRID_Q4 = 1.6e-12  # JJ ECC83S Cgk + first-order Miller residual, typical
R_Q2_CATHODE = 6.8e3
R_Q3_PLATE = 180e3
R_Q3_CATHODE = 1.5e3
C_Q3_CATHODE = 470e-6
R_Q4_CATHODE = 40.2e3
C_OUTPUT = 22e-6
R_OUTPUT = 100e3
F_MIN, F_MAX, POINTS = 200.0, 20_000.0, 100_001


def trapz(x, y):
    return sum((x[i + 1] - x[i]) * (y[i + 1] + y[i]) * 0.5
               for i in range(len(x) - 1))


def transfer_from_grid_resistor_noise(f, output_load_ohm=R_OUTPUT):
    """Output voltage per open-circuit noise voltage of each 1 MOhm resistor."""
    s = 1j * 2.0 * pi * f
    z_out = 1.0 / (s * C_OUTPUT) + output_load_ohm
    a4 = follower_gain(GM4, RP4, R_Q4_CATHODE, z_out)
    h_output = output_load_ohm / z_out

    load3 = 1e6 + 1.0 / (s * 22e-6)
    a3 = cc_gain(
        GM3, RP3, R_Q3_PLATE, load3,
        R_Q3_CATHODE, C_Q3_CATHODE, f
    )
    h_riaa = riaa_node_to_grid(f)
    a2 = follower_gain(GM2, RP2, R_Q2_CATHODE, riaa_zin(f))

    # First-order attenuation by JJ typical follower grid capacitance.
    h_grid2 = 1.0 / (1.0 + s * R_GRID * C_GRID_Q2)
    h_grid4 = 1.0 / (1.0 + s * R_GRID * C_GRID_Q4)

    h_q2 = h_grid2 * a2 * h_riaa * a3 * a4 * h_output
    h_q4 = h_grid4 * a4 * h_output
    return h_q2, h_q4


def calculate(output_load_ohm=R_OUTPUT):
    frequencies = [
        F_MIN * (F_MAX / F_MIN) ** (i / (POINTS - 1))
        for i in range(POINTS)
    ]
    s_v = 4.0 * K_B * TEMPERATURE_K * R_GRID
    spectra = [[], []]
    for f in frequencies:
        h2, h4 = transfer_from_grid_resistor_noise(f, output_load_ohm)
        spectra[0].append(abs(h2)**2 * s_v)
        spectra[1].append(abs(h4)**2 * s_v)
    rms = [sqrt(trapz(frequencies, psd)) for psd in spectra]
    total = sqrt(sum(x*x for x in rms))
    return rms, total


def main():
    for output_load in (100e3, 50e3):
        rms, total = calculate(output_load)
        print(f"\\nOutput load: {output_load/1e3:.1f} kOhm")
        print(f"Bandwidth: {F_MIN:.0f} Hz–{F_MAX:.0f} Hz; {POINTS} log points")
        print(f"Temperature: {TEMPERATURE_K:.2f} K")
        print(f"Each 1 MOhm resistor open-circuit density: "
              f"{sqrt(4*K_B*TEMPERATURE_K*R_GRID)*1e9:.4f} nV/√Hz")
        print(f"Q2 E88CC 1 MOhm grid-reference resistor: {rms[0]*1e6:.6f} uV RMS")
        print(f"Q4 ECC83S 1 MOhm grid-reference resistor: {rms[1]*1e6:.6f} uV RMS")
        print(f"Q2/Q4 grid-reference resistor RSS: {total*1e6:.6f} uV RMS")


if __name__ == "__main__":
    main()
