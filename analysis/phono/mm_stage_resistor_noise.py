#!/usr/bin/env python3
"""Thermal noise of MM phono stage plate/cathode/output-load resistors.

The calculation uses the existing small-signal candidate stage parameters and
propagates resistor Norton noise sources through the full complex chain.
It excludes bias-reference, grid-stopper, capacitor ESR/leakage, supply and
physical pickup noise. It is not a complete phono noise floor.
"""
import math

from mm_full_chain_ac_response import (
    GM1, RP1, GM2, RP2, GM3, RP3, GM4, RP4,
    cc_gain, follower_gain, riaa_zin, riaa_node_to_grid,
)

K_B = 1.380649e-23
TEMPERATURE_K = 293.15
F_MIN, F_MAX, POINTS = 200.0, 20_000.0, 100_001

R1_PLATE = 100e3
R1_CATHODE = 1.5e3
R2_CATHODE = 6.8e3
R3_PLATE = 180e3
R3_CATHODE = 1.5e3
C3_CATHODE_BYPASS = 470e-6
R4_CATHODE = 40.2e3
C4_OUTPUT = 22e-6
R_OUTPUT_LOAD = 100e3


def trapz(x, y):
    return sum((x[i + 1] - x[i]) * (y[i + 1] + y[i]) * 0.5
               for i in range(len(x) - 1))


def cc_noise_to_plate(f, gm, rp, ra, rl, rk, ck, source):
    """Plate-node transfer from plate or cathode Norton current injection."""
    s = 1j * 2.0 * math.pi * f
    zk = 1.0 / (1.0 / rk + s * ck) if ck > 0.0 else complex(rk, 0.0)
    yk = 1.0 / zk
    gp = 1.0 / rp
    a11 = 1.0 / ra + 1.0 / rl + gp
    a12 = -gp - gm
    a21 = -gp
    a22 = yk + gp + gm
    det = a11 * a22 - a12 * a21
    if source == "plate":
        return a22 / det
    if source == "cathode":
        return -a12 / det
    raise ValueError("source must be 'plate' or 'cathode'")


def stage_noise_transfers(f, output_load_ohm=R_OUTPUT_LOAD):
    """Output-voltage transfer per ampere of each resistor Norton source."""
    s = 1j * 2.0 * math.pi * f
    load1 = 1e6 + 1.0 / (s * 22e-6)
    a2 = follower_gain(GM2, RP2, R2_CATHODE, riaa_zin(f))
    hr = riaa_node_to_grid(f)
    load3 = 1e6 + 1.0 / (s * 22e-6)
    a3 = cc_gain(GM3, RP3, R3_PLATE, load3, R3_CATHODE,
                 C3_CATHODE_BYPASS, f)
    load4 = 1.0 / (s * C4_OUTPUT) + output_load_ohm
    a4 = follower_gain(GM4, RP4, R4_CATHODE, load4)
    output_coupling = output_load_ohm / load4

    down1 = a2 * hr * a3 * a4 * output_coupling
    down2 = hr * a3 * a4 * output_coupling
    down3 = a4 * output_coupling

    h_q1_plate = cc_noise_to_plate(
        f, GM1, RP1, R1_PLATE, load1, R1_CATHODE, 0.0, "plate"
    ) * down1
    h_q1_cathode = cc_noise_to_plate(
        f, GM1, RP1, R1_PLATE, load1, R1_CATHODE, 0.0, "cathode"
    ) * down1

    zload_q2 = riaa_zin(f)
    znode_q2 = 1.0 / (
        GM2 + 1.0 / RP2 + 1.0 / R2_CATHODE + 1.0 / zload_q2
    )
    h_q2_cathode = znode_q2 * down2

    h_q3_plate = cc_noise_to_plate(
        f, GM3, RP3, R3_PLATE, load3, R3_CATHODE,
        C3_CATHODE_BYPASS, "plate"
    ) * down3
    h_q3_cathode = cc_noise_to_plate(
        f, GM3, RP3, R3_PLATE, load3, R3_CATHODE,
        C3_CATHODE_BYPASS, "cathode"
    ) * down3

    # Final cathode follower and its AC-coupled 100 kOhm output load.
    y_c = s * C4_OUTPUT
    g_k4 = GM4 + 1.0 / RP4 + 1.0 / R4_CATHODE
    a11 = g_k4 + y_c
    a12 = -y_c
    a21 = -y_c
    a22 = 1.0 / output_load_ohm + y_c
    det = a11 * a22 - a12 * a21
    h_q4_cathode = y_c / det
    h_output_load = a11 / det

    return (
        h_q1_plate, h_q1_cathode, h_q2_cathode,
        h_q3_plate, h_q3_cathode, h_q4_cathode, h_output_load,
    )


def calculate(output_load_ohm=R_OUTPUT_LOAD):
    frequencies = [
        F_MIN * (F_MAX / F_MIN) ** (i / (POINTS - 1))
        for i in range(POINTS)
    ]
    resistances = (
        R1_PLATE, R1_CATHODE, R2_CATHODE,
        R3_PLATE, R3_CATHODE, R4_CATHODE, output_load_ohm,
    )
    spectra = [[] for _ in resistances]
    for f in frequencies:
        transfers = stage_noise_transfers(f, output_load_ohm)
        for i, (h, resistance) in enumerate(zip(transfers, resistances)):
            spectra[i].append(
                abs(h)**2 * 4.0 * K_B * TEMPERATURE_K / resistance
            )
    rms_uV = [
        math.sqrt(trapz(frequencies, psd)) * 1e6
        for psd in spectra
    ]
    total_uV = math.sqrt(sum(x*x for x in rms_uV))
    return rms_uV, total_uV


def main():
    names = (
        "Q1 plate 100 kOhm",
        "Q1 cathode 1.5 kOhm",
        "Q2 cathode 6.8 kOhm",
        "Q3 plate 180 kOhm",
        "Q3 cathode 1.5 kOhm bypassed",
        "Q4 cathode 40.2 kOhm",
        "Output load 100 kOhm",
    )
    for output_load in (100e3, 50e3):
        values, total = calculate(output_load)
        print(f"\\nOutput load: {output_load/1e3:.1f} kOhm")
        print(f"Thermal noise, {F_MIN:.0f} Hz–{F_MAX:.0f} Hz, {POINTS} log points")
        for name, value in zip(names, values):
            label = name.replace("100 kOhm", f"{output_load/1e3:.1f} kOhm")
            print(f"{label}: {value:.6f} uV RMS")
        print(f"Stage-resistor/output-load RSS: {total:.6f} uV RMS")


if __name__ == "__main__":
    main()
