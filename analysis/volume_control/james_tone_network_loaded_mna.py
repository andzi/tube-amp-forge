#!/usr/bin/env python3
"""Loaded James passive tone-stack screen for Tube Amp Forge.

Nodal AC model of the complete James network in Vargas Patron (2004),
including source resistance, split potentiometer tracks, R5, D-026 1 MOhm
grid return and equivalent input capacitance. This is analytical MNA, not
SPICE. Requires Python 3, NumPy and SciPy.
"""
import numpy as np
from scipy.optimize import differential_evolution

# Vargas Patron's published standard-value design example.
R1, R2, R3, R4, R5, R6 = 10e3, 100e3, 1e3, 5e3, 500e3, 500e3
C1, C2, C3, C4 = 47e-9, 470e-9, 820e-12, 8.2e-9
R_SOURCE = 150.0                 # candidate maximum source resistance
R_D026 = 1e6                     # D-026 grid return
C_D026_STRESS = 18.661e-12       # D-026 50 kHz equivalent-C stress case
FREQUENCIES = np.logspace(1, np.log10(50e3), 250)


def solve_linear(y, rhs):
    return np.linalg.solve(y, rhs)


def stamp_branch(y, a, b, admittance):
    if a is not None:
        y[a, a] += admittance
    if b is not None:
        y[b, b] += admittance
    if a is not None and b is not None:
        y[a, b] -= admittance
        y[b, a] -= admittance


def transfer(frequency, bass_fraction, treble_fraction, source_r=R_SOURCE,
             d026_c=C_D026_STRESS, d026_r=R_D026):
    """Vout/Videal-source. Pot fractions run top-to-bottom, 0..1."""
    w = 2.0 * np.pi * frequency
    y = np.zeros((6, 6), dtype=complex)
    rhs = np.zeros(6, dtype=complex)

    def resistor(a, b, r):
        stamp_branch(y, a, b, 1.0 / r)

    def capacitor(a, b, c):
        stamp_branch(y, a, b, 1j * w * c)

    # Nodes: bass top, bass bottom, bass wiper, treble top, treble bottom,
    # output. Ideal 1 V source is represented by its Norton equivalent.
    source_series = source_r + R1
    resistor(None, 0, source_series)
    rhs[0] += 1.0 / source_series

    # Bass pot; C1 and C2 connect the respective ends to the wiper.
    resistor(0, 2, max(R2 * bass_fraction, 1e-9))
    resistor(2, 1, max(R2 * (1.0 - bass_fraction), 1e-9))
    capacitor(0, 2, C1)
    capacitor(1, 2, C2)
    resistor(1, None, R3)

    # Link from bass wiper to output and output shunt/load.
    resistor(2, 5, R4)
    resistor(5, None, R5)
    resistor(5, None, d026_r)
    capacitor(5, None, d026_c)

    # Treble branch: C3 from ideal source to top of pot; C4 from bottom
    # of pot to ground. Pot wiper is the output node.
    y_c3 = 1j * w * C3
    y[3, 3] += y_c3
    rhs[3] += y_c3
    resistor(3, 5, max(R6 * treble_fraction, 1e-9))
    resistor(5, 4, max(R6 * (1.0 - treble_fraction), 1e-9))
    capacitor(4, None, C4)

    return solve_linear(y, rhs)[5]


def output_impedance(frequency, bass_fraction, treble_fraction,
                     source_r=R_SOURCE):
    """Output impedance with source shorted and D-026 load removed."""
    w = 2.0 * np.pi * frequency
    y = np.zeros((6, 6), dtype=complex)
    rhs = np.zeros(6, dtype=complex)

    def resistor(a, b, r):
        stamp_branch(y, a, b, 1.0 / r)

    def capacitor(a, b, c):
        stamp_branch(y, a, b, 1j * w * c)

    resistor(None, 0, source_r + R1)
    resistor(0, 2, max(R2 * bass_fraction, 1e-9))
    resistor(2, 1, max(R2 * (1.0 - bass_fraction), 1e-9))
    capacitor(0, 2, C1)
    capacitor(1, 2, C2)
    resistor(1, None, R3)
    resistor(2, 5, R4)
    resistor(5, None, R5)
    y_c3 = 1j * w * C3
    y[3, 3] += y_c3
    resistor(3, 5, max(R6 * treble_fraction, 1e-9))
    resistor(5, 4, max(R6 * (1.0 - treble_fraction), 1e-9))
    capacitor(4, None, C4)
    rhs[5] = 1.0
    return solve_linear(y, rhs)[5]


def db(value):
    return 20.0 * np.log10(abs(value))


def main():
    def flat_objective(x):
        response = np.array([
            db(transfer(f, x[0], x[1])) for f in FREQUENCIES
        ])
        return float(np.ptp(response))

    result = differential_evolution(
        flat_objective, [(0.0, 1.0), (0.0, 1.0)],
        seed=1, tol=1e-9, polish=True
    )
    bass, treble = result.x
    response = np.array([
        db(transfer(f, bass, treble)) for f in FREQUENCIES
    ])
    print("James passive tone-stack loaded MNA screen (not SPICE)")
    print(f"Source resistance: {R_SOURCE:.3f} ohm")
    print(f"D-026 load: {R_D026/1e6:.3f} Mohm || {C_D026_STRESS*1e12:.3f} pF")
    print(f"Flat-minimax pot fractions, top-to-bottom: bass={bass:.8f}, treble={treble:.8f}")
    print(f"Flat-position mean gain: {np.mean(response):.6f} dB")
    print(f"Flat-position peak-to-peak 10 Hz-50 kHz: {np.ptp(response):.6f} dB")
    print("Flat-position response:")
    for f in (10, 20, 100, 1e3, 10e3, 20e3, 50e3):
        print(f"  {f:9.1f} Hz: {db(transfer(f, bass, treble)):+.6f} dB")
    print("Control-corner responses at 10 Hz / 100 Hz / 1 kHz / 10 kHz / 50 kHz:")
    for name, b, t in (
        ("bass boost + treble boost", 0.0, 0.0),
        ("bass cut + treble cut", 1.0, 1.0),
        ("bass boost + treble cut", 0.0, 1.0),
        ("bass cut + treble boost", 1.0, 0.0),
    ):
        vals = [db(transfer(f, b, t)) for f in (10, 100, 1e3, 10e3, 50e3)]
        print(f"  {name}: " + ", ".join(f"{v:+.4f}" for v in vals))
    print("Flat-position unloaded output impedance:")
    for f in (20, 1e3, 20e3, 50e3):
        z = output_impedance(f, bass, treble)
        print(f"  {f:9.1f} Hz: {abs(z):.3f} ohm, {np.angle(z, deg=True):+.4f} deg")
    print("D-026 capacitive-load increment at 50 kHz:")
    for c in (0.0, 8.323e-12, 18.661e-12):
        print(f"  C={c*1e12:7.3f} pF: {db(transfer(50e3, bass, treble, d026_c=c)):+.6f} dB")
    print("No SPICE simulation, nonlinear analysis, physical measurement or safety review.")


if __name__ == "__main__":
    main()
