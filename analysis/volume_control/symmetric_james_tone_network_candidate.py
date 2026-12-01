#!/usr/bin/env python3
"""Candidate low-loss passive two-band tone network: loaded complex MNA.

Topology is the James-family network published by Vargas Patron (2004),
with a newly synthesized symmetrical/restricted-range component set. This
is not a reproduction of ESP Figure 3 and is not an approved design.
Requires Python 3 and NumPy. Analytical MNA, not SPICE.
"""
import numpy as np

# Candidate values; all are proposals for engineering evaluation.
R1 = 10e3
R2 = 20e3       # linear bass potentiometer
R3 = 10e3
R4 = 680.0
R5 = 1.5e6
R6 = 20e3       # linear treble potentiometer
C1 = C2 = 51e-9
C3 = C4 = 2.0e-9

SOURCE_R = 150.0                 # assumed maximum buffer source resistance
D026_R = 1e6
D026_C_STRESS = 18.661e-12       # equivalent-C stress value at 50 kHz
F_MIN, F_MAX = 10.0, 50e3
RESPONSE_FREQUENCIES = np.geomspace(F_MIN, F_MAX, 301)
MC_FREQUENCIES = np.geomspace(F_MIN, F_MAX, 31)


def stamp(y, a, b, value):
    if a is not None:
        y[a, a] += value
    if b is not None:
        y[b, b] += value
    if a is not None and b is not None:
        y[a, b] -= value
        y[b, a] -= value


def db(value):
    return 20.0 * np.log10(abs(value))


def transfer(frequency, bass_position=0.5, treble_position=0.5,
             source_r=SOURCE_R, d026_r=D026_R, d026_c=D026_C_STRESS,
             values=None):
    """Vout/Videal input. Pot position 0=top/boost end, 1=bottom/cut end."""
    p = values or dict(R1=R1, R2=R2, R3=R3, R4=R4, R5=R5, R6=R6,
                       C1=C1, C2=C2, C3=C3, C4=C4)
    w = 2.0 * np.pi * frequency
    y = np.zeros((7, 7), dtype=complex)
    rhs = np.zeros(7, dtype=complex)

    def resistor(a, b, r):
        stamp(y, a, b, 1.0 / r)

    def capacitor(a, b, c):
        stamp(y, a, b, 1j * w * c)

    # Nodes: source, bass top, bass bottom, bass wiper,
    # treble top, treble bottom, output.
    resistor(None, 0, source_r)
    rhs[0] += 1.0 / source_r
    resistor(0, 1, p["R1"])

    resistor(1, 3, max(p["R2"] * bass_position, 1e-9))
    resistor(3, 2, max(p["R2"] * (1.0 - bass_position), 1e-9))
    capacitor(1, 3, p["C1"])
    capacitor(2, 3, p["C2"])
    resistor(2, None, p["R3"])

    resistor(3, 6, p["R4"])
    resistor(6, None, p["R5"])
    resistor(6, None, d026_r)
    capacitor(6, None, d026_c)

    capacitor(0, 4, p["C3"])
    resistor(4, 6, max(p["R6"] * treble_position, 1e-9))
    resistor(6, 5, max(p["R6"] * (1.0 - treble_position), 1e-9))
    capacitor(5, None, p["C4"])

    return np.linalg.solve(y, rhs)[6]


def output_impedance(frequency, bass_position=0.5, treble_position=0.5,
                     source_r=SOURCE_R, values=None):
    """Zout with input source zeroed, D-026 load removed, R5 retained."""
    p = values or dict(R1=R1, R2=R2, R3=R3, R4=R4, R5=R5, R6=R6,
                       C1=C1, C2=C2, C3=C3, C4=C4)
    w = 2.0 * np.pi * frequency
    y = np.zeros((7, 7), dtype=complex)
    rhs = np.zeros(7, dtype=complex)

    def resistor(a, b, r):
        stamp(y, a, b, 1.0 / r)

    def capacitor(a, b, c):
        stamp(y, a, b, 1j * w * c)

    resistor(None, 0, source_r)
    resistor(0, 1, p["R1"])
    resistor(1, 3, max(p["R2"] * bass_position, 1e-9))
    resistor(3, 2, max(p["R2"] * (1.0 - bass_position), 1e-9))
    capacitor(1, 3, p["C1"])
    capacitor(2, 3, p["C2"])
    resistor(2, None, p["R3"])
    resistor(3, 6, p["R4"])
    resistor(6, None, p["R5"])
    capacitor(0, 4, p["C3"])
    resistor(4, 6, max(p["R6"] * treble_position, 1e-9))
    resistor(6, 5, max(p["R6"] * (1.0 - treble_position), 1e-9))
    capacitor(5, None, p["C4"])
    rhs[6] = 1.0
    return np.linalg.solve(y, rhs)[6]


def monte_carlo(samples=2000, seed=20261201, paired_caps=False):
    rng = np.random.default_rng(seed)
    metrics = np.zeros((samples, 2))
    for i in range(samples):
        p = {}
        for key in ("R1", "R3", "R4", "R5"):
            p[key] = dict(R1=R1, R3=R3, R4=R4, R5=R5)[key] * (
                1.0 + rng.uniform(-0.05, 0.05)
            )
        for key in ("R2", "R6"):
            p[key] = dict(R2=R2, R6=R6)[key] * (
                1.0 + rng.uniform(-0.20, 0.20)
            )
        if paired_caps:
            cb = C1 * (1.0 + rng.uniform(-0.10, 0.10))
            ct = C3 * (1.0 + rng.uniform(-0.10, 0.10))
            p.update(C1=cb, C2=cb, C3=ct, C4=ct)
        else:
            for key, nominal in (("C1", C1), ("C2", C2), ("C3", C3), ("C4", C4)):
                p[key] = nominal * (1.0 + rng.uniform(-0.10, 0.10))
        bass = rng.uniform(0.48, 0.52)
        treble = rng.uniform(0.48, 0.52)
        response = np.array([
            db(transfer(f, bass, treble, values=p)) for f in MC_FREQUENCIES
        ])
        gain_1k = db(transfer(1e3, bass, treble, values=p))
        metrics[i] = np.ptp(response), gain_1k
    return metrics


def main():
    flat = np.array([db(transfer(f)) for f in RESPONSE_FREQUENCIES])
    i_min, i_max = int(np.argmin(flat)), int(np.argmax(flat))
    print("Symmetric James-family passive tone candidate — loaded MNA (not SPICE)")
    print("Candidate values:")
    for key, value in (("R1", R1), ("R2 bass pot", R2), ("R3", R3), ("R4", R4),
                       ("R5", R5), ("R6 treble pot", R6), ("C1", C1), ("C2", C2),
                       ("C3", C3), ("C4", C4)):
        print(f"  {key:14s}: {value:g}")
    print(f"Source resistance={SOURCE_R:g} ohm; D-026 load={D026_R:g} ohm || "
          f"{D026_C_STRESS*1e12:.3f} pF")
    print(f"Flat at 50%/50%: 1 kHz={db(transfer(1e3)):+.6f} dB")
    print(f"Flat response 10 Hz-50 kHz: {flat.min():+.6f} to {flat.max():+.6f} dB")
    print(f"Peak-to-peak ripple={np.ptp(flat):.6f} dB; extrema at "
          f"{RESPONSE_FREQUENCIES[i_min]:.2f} / {RESPONSE_FREQUENCIES[i_max]:.2f} Hz")
    print("Flat response samples:")
    for f in (10, 20, 50, 100, 200, 500, 1e3, 10e3, 20e3, 50e3):
        print(f"  {f:9.1f} Hz: {db(transfer(f)):+.6f} dB")

    print("Control-corner responses (10 / 100 / 1k / 10k / 20k / 50k Hz):")
    for label, b, t in (
        ("both boost", 0.0, 0.0),
        ("bass boost / treble cut", 0.0, 1.0),
        ("bass cut / treble boost", 1.0, 0.0),
        ("both cut", 1.0, 1.0),
    ):
        vals = [db(transfer(f, b, t)) for f in (10, 100, 1e3, 10e3, 20e3, 50e3)]
        print(f"  {label:27s}: " + ", ".join(f"{x:+.3f}" for x in vals))

    boost = np.array([
        db(transfer(f, 0.0, 0.0)) - db(transfer(f, 0.5, 0.5))
        for f in RESPONSE_FREQUENCIES
    ])
    cut = np.array([
        db(transfer(f, 1.0, 1.0)) - db(transfer(f, 0.5, 0.5))
        for f in RESPONSE_FREQUENCIES
    ])
    print(f"Maximum both-controls boost relative to flat: {boost.max():.6f} dB")
    print(f"Maximum both-controls cut relative to flat: {cut.min():.6f} dB")

    print("Flat-position unloaded output impedance:")
    for f in (20, 1e3, 20e3, 50e3):
        z = output_impedance(f)
        print(f"  {f:9.1f} Hz: {abs(z):.3f} ohm, {np.angle(z, deg=True):+.3f} deg")

    print("50 kHz D-026 capacitive-load increment, all five settings:")
    penalties = []
    for label, b, t in (
        ("flat", 0.5, 0.5), ("both boost", 0.0, 0.0),
        ("bass boost / treble cut", 0.0, 1.0),
        ("bass cut / treble boost", 1.0, 0.0), ("both cut", 1.0, 1.0),
    ):
        loaded = db(transfer(50e3, b, t))
        no_c = db(transfer(50e3, b, t, d026_c=0.0))
        penalty = loaded - no_c
        penalties.append(penalty)
        print(f"  {label:27s}: {penalty:+.6f} dB")
    print(f"Worst capacitive-load increment: {min(penalties):+.6f} dB")

    print("Source-resistance sensitivity at flat controls:")
    for rs in (89.7, 150.0, 500.0, 1e3):
        curve = np.array([db(transfer(f, source_r=rs)) for f in RESPONSE_FREQUENCIES])
        print(f"  Rs={rs:7.1f} ohm: 1 kHz={db(transfer(1e3, source_r=rs)):+.4f} dB, "
              f"ripple={np.ptp(curve):.4f} dB")

    buffer_gain_db = 20.0 * np.log10(0.959813452183423)
    connector_gain = -6.0206 + buffer_gain_db + db(transfer(1e3)) + 22.586 - 0.620
    print(f"Conditional connector gain allocation: {connector_gain:+.4f} dB")

    print("Monte Carlo, 2,000 samples, seed=20261201:")
    for paired in (False, True):
        m = monte_carlo(paired_caps=paired)
        label = "matched capacitor pairs" if paired else "independent capacitor tolerances"
        print(f"  {label}: ripple percentiles 50/90/95/99/max = "
              + ", ".join(f"{x:.4f}" for x in np.percentile(m[:, 0], [50, 90, 95, 99, 100]))
              + f" dB; fraction >0.5 dB={np.mean(m[:, 0] > 0.5):.4%}")
    print("No SPICE simulation, nonlinear analysis, physical measurement or safety review.")


if __name__ == "__main__":
    main()
