#!/usr/bin/env python3
"""Loaded James passive tone-stack screen for Tube Amp Forge.

Nodal AC model of the complete James network in Vargas Patron (2004),
including finite source resistance, split potentiometer tracks, R5,
D-026 1 MOhm grid return and equivalent input capacitance. Analytical MNA,
not SPICE. Requires Python 3, NumPy and SciPy.
"""
import numpy as np
from scipy.optimize import differential_evolution

R1, R2, R3, R4, R5, R6 = 10e3, 100e3, 1e3, 5e3, 500e3, 500e3
C1, C2, C3, C4 = 47e-9, 470e-9, 820e-12, 8.2e-9
R_SOURCE = 150.0
R_D026 = 1e6
C_D026_STRESS = 18.661e-12
FREQUENCIES = np.logspace(1, np.log10(50e3), 250)


def stamp(y, a, b, value):
    if a is not None:
        y[a, a] += value
    if b is not None:
        y[b, b] += value
    if a is not None and b is not None:
        y[a, b] -= value
        y[b, a] -= value


def transfer(frequency, bass_fraction, treble_fraction, source_r=R_SOURCE,
             d026_c=C_D026_STRESS, d026_r=R_D026):
    """Vout/Videal source. Pot fractions run top-to-bottom, 0..1."""
    w = 2.0 * np.pi * frequency
    y = np.zeros((7, 7), dtype=complex)
    rhs = np.zeros(7, dtype=complex)

    def resistor(a, b, r):
        stamp(y, a, b, 1.0 / r)

    def capacitor(a, b, c):
        stamp(y, a, b, 1j * w * c)

    # Nodes: source node, bass top, bass bottom, bass wiper,
    # treble top, treble bottom, output.
    resistor(None, 0, source_r)
    rhs[0] += 1.0 / source_r
    resistor(0, 1, R1)

    resistor(1, 3, max(R2 * bass_fraction, 1e-9))
    resistor(3, 2, max(R2 * (1.0 - bass_fraction), 1e-9))
    capacitor(1, 3, C1)
    capacitor(2, 3, C2)
    resistor(2, None, R3)

    resistor(3, 6, R4)
    resistor(6, None, R5)
    resistor(6, None, d026_r)
    capacitor(6, None, d026_c)

    capacitor(0, 4, C3)
    resistor(4, 6, max(R6 * treble_fraction, 1e-9))
    resistor(6, 5, max(R6 * (1.0 - treble_fraction), 1e-9))
    capacitor(5, None, C4)

    return np.linalg.solve(y, rhs)[6]


def output_impedance(frequency, bass_fraction, treble_fraction,
                     source_r=R_SOURCE):
    """Output impedance with ideal source set to zero and D-026 load removed."""
    w = 2.0 * np.pi * frequency
    y = np.zeros((7, 7), dtype=complex)
    rhs = np.zeros(7, dtype=complex)

    def resistor(a, b, r):
        stamp(y, a, b, 1.0 / r)

    def capacitor(a, b, c):
        stamp(y, a, b, 1j * w * c)

    resistor(None, 0, source_r)
    resistor(0, 1, R1)
    resistor(1, 3, max(R2 * bass_fraction, 1e-9))
    resistor(3, 2, max(R2 * (1.0 - bass_fraction), 1e-9))
    capacitor(1, 3, C1)
    capacitor(2, 3, C2)
    resistor(2, None, R3)
    resistor(3, 6, R4)
    resistor(6, None, R5)
    capacitor(0, 4, C3)
    resistor(4, 6, max(R6 * treble_fraction, 1e-9))
    resistor(6, 5, max(R6 * (1.0 - treble_fraction), 1e-9))
    capacitor(5, None, C4)
    rhs[6] = 1.0
    return np.linalg.solve(y, rhs)[6]


def db(value):
    return 20.0 * np.log10(abs(value))


def main():
    def flat_objective(x):
        response = [db(transfer(f, x[0], x[1])) for f in FREQUENCIES]
        return float(np.ptp(response))

    result = differential_evolution(
        flat_objective, [(0.0, 1.0), (0.0, 1.0)],
        seed=1, tol=1e-9, polish=True
    )
    bass, treble = result.x
    response = np.array([db(transfer(f, bass, treble)) for f in FREQUENCIES])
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
