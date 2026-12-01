#!/usr/bin/env python3
"""D-026 resistor thermal-noise propagation through augmented closed-loop MNA.

Resistor noise is represented by equivalent Norton current sources. For a
resistor R in a series RC branch with total impedance Z, the terminal current
noise PSD is 4*k*T*R/|Z|^2. The three tube grid-noise voltage-source branches
are retained at 0 V so the augmented MNA topology remains identical.
Analytical MNA, not SPICE. Requires Python 3, NumPy and SciPy.
"""
import numpy as np
from scipy.integrate import simpson

# D-026 Q-point linearizations and circuit values from project MNA rev 0.3.
GM_GAIN, GP_GAIN = 1.40449e-3, 14.7018e-6
GM_FOLLOWER, GP_FOLLOWER = 1.99931e-3, 20.3985e-6
RA, RK_GAIN, RK_FOLLOWER = 68e3, 2.260e3, 40.2e3
R_FEEDBACK, C_FEEDBACK = 30e3, 22e-6
C_COMP, C_COUPLING, C_OUTPUT = 22e-12, 0.47e-6, 220e-6
R_GRID, R_OUTPUT = 1e6, 100e3
C_GK, C_GA, C_AK = 1.6e-12, 1.7e-12, 0.5e-12
K_B = 1.380649e-23
TEMPERATURE = 290.0
G1, P1, K1, G2, P2, K2, G3, K3, OUT = range(9)
GI1, GI2, GI3 = 9, 10, 11
N_NODE, N_AUX = 12, 15
N_FREQ = 10001


def stamp(y, a, b, value):
    if a is not None:
        y[a, a] += value
    if b is not None:
        y[b, b] += value
    if a is not None and b is not None:
        y[a, b] -= value
        y[b, a] -= value


def a_weight_power(f):
    ra = (12194.0**2 * f**4) / (
        (f**2 + 20.6**2)
        * np.sqrt((f**2 + 107.7**2) * (f**2 + 737.9**2))
        * (f**2 + 12194.0**2)
    )
    return 10.0**((20.0 * np.log10(ra) + 2.0) / 10.0)


def build_matrix(frequency, scenario):
    s = 1j * 2.0 * np.pi * frequency
    y = np.zeros((N_AUX, N_AUX), dtype=complex)

    def resistor(a, b, r):
        stamp(y, a, b, 1.0 / r)

    def capacitor(a, b, c):
        stamp(y, a, b, s * c)

    def triode(grid, plate, cathode, gm, gp):
        if plate is not None:
            y[plate, grid] += gm
            y[plate, cathode] -= gm + gp
            y[plate, plate] += gp
        y[cathode, grid] -= gm
        y[cathode, cathode] += gm + gp
        if plate is not None:
            y[cathode, plate] -= gp
        capacitor(grid, cathode, C_GK)
        capacitor(grid, plate, C_GA)
        capacitor(plate, cathode, C_AK)

    triode(GI1, P1, K1, GM_GAIN, GP_GAIN)
    triode(GI2, P2, K2, GM_GAIN, GP_GAIN)
    triode(GI3, None, K3, GM_FOLLOWER, GP_FOLLOWER)

    resistor(P1, None, RA)
    resistor(K1, None, RK_GAIN)
    resistor(P2, None, RA)
    resistor(K2, None, RK_GAIN)
    resistor(K3, None, RK_FOLLOWER)
    for node in (G1, G2, G3):
        resistor(node, None, R_GRID)
    resistor(OUT, None, R_OUTPUT)

    rstop = scenario["grid_stopper"]
    z_interstage = rstop + 1.0 / (s * C_COUPLING)
    stamp(y, P1, G2, 1.0 / z_interstage)
    stamp(y, P2, G3, 1.0 / z_interstage)
    z_input = scenario["source_resistance"] + rstop + 1.0 / (s * C_COUPLING)
    stamp(y, None, G1, 1.0 / z_input)

    capacitor(K3, OUT, C_OUTPUT)
    capacitor(OUT, None, scenario["output_capacitance"])
    for node in (G1, P1, K1, G2, P2, K2, G3, K3):
        capacitor(node, None, scenario["node_stray"])
    capacitor(G2, P2, C_COMP)

    # Close the global feedback branch.
    z_feedback = R_FEEDBACK + 1.0 / (s * C_FEEDBACK)
    y_feedback = 1.0 / z_feedback
    a = np.zeros(N_AUX, dtype=complex)
    a[OUT], a[K1] = 1.0, -1.0
    y += y_feedback * np.outer(a, a)

    # Retain three zero-volt series sources at the tube grid leads.
    for j, (external, internal) in enumerate(((G1, GI1), (G2, GI2), (G3, GI3))):
        aux = N_NODE + j
        y[external, aux] += 1.0
        y[internal, aux] -= 1.0
        y[aux, external] += 1.0
        y[aux, internal] -= 1.0
    return y


def noise_branches(frequency, scenario):
    s = 1j * 2.0 * np.pi * frequency
    rstop = scenario["grid_stopper"]
    z_interstage = rstop + 1.0 / (s * C_COUPLING)
    z_input = scenario["source_resistance"] + rstop + 1.0 / (s * C_COUPLING)
    z_feedback = R_FEEDBACK + 1.0 / (s * C_FEEDBACK)
    # label, endpoint a, endpoint b, resistor value, total branch impedance
    return (
        ("P1 plate 68k", P1, None, RA, complex(RA)),
        ("K1 cathode 2.26k", K1, None, RK_GAIN, complex(RK_GAIN)),
        ("P2 plate 68k", P2, None, RA, complex(RA)),
        ("K2 cathode 2.26k", K2, None, RK_GAIN, complex(RK_GAIN)),
        ("K3 cathode 40.2k", K3, None, RK_FOLLOWER, complex(RK_FOLLOWER)),
        ("G1 grid return 1M", G1, None, R_GRID, complex(R_GRID)),
        ("G2 grid return 1M", G2, None, R_GRID, complex(R_GRID)),
        ("G3 grid return 1M", G3, None, R_GRID, complex(R_GRID)),
        ("100k output load", OUT, None, R_OUTPUT, complex(R_OUTPUT)),
        ("30k feedback resistor", OUT, K1, R_FEEDBACK, z_feedback),
        ("G2 grid stopper", P1, G2, rstop, z_interstage),
        ("G3 grid stopper", P2, G3, rstop, z_interstage),
        ("input source resistance", None, G1, scenario["source_resistance"], z_input),
        ("G1 grid stopper", None, G1, rstop, z_input),
    )


def run_scenario(name, scenario):
    frequencies = np.geomspace(20.0, 20e3, N_FREQ)
    branches = noise_branches(frequencies[0], scenario)
    labels = [branch[0] for branch in branches]
    psd_out = np.zeros((len(branches), N_FREQ))
    for i, f in enumerate(frequencies):
        y = build_matrix(f, scenario)
        specs = noise_branches(f, scenario)
        rhs = np.zeros((N_AUX, len(specs)), dtype=complex)
        source_psd = np.zeros(len(specs))
        for j, (_, a, b, r, z_total) in enumerate(specs):
            if a is not None:
                rhs[a, j] += 1.0
            if b is not None:
                rhs[b, j] -= 1.0
            source_psd[j] = 4.0 * K_B * TEMPERATURE * r / abs(z_total)**2
        # The three grid-source constraints are 0 V: their RHS entries remain zero.
        solution = np.linalg.solve(y, rhs)
        psd_out[:, i] = np.abs(solution[OUT, :])**2 * source_psd

    weighted_power = psd_out * a_weight_power(frequencies)
    unweighted_20_20k = np.sqrt(np.array([
        simpson(psd_out[j], x=frequencies) for j in range(len(labels))
    ]))
    weighted_20_20k = np.sqrt(np.array([
        simpson(weighted_power[j], x=frequencies) for j in range(len(labels))
    ]))
    mask = frequencies >= 200.0
    unweighted_200_20k = np.sqrt(np.array([
        simpson(psd_out[j, mask], x=frequencies[mask]) for j in range(len(labels))
    ]))
    weighted_200_20k = np.sqrt(np.array([
        simpson(weighted_power[j, mask], x=frequencies[mask]) for j in range(len(labels))
    ]))

    print(f"\n{name.upper()} — input shorted, T={TEMPERATURE:.1f} K, {scenario}")
    print("Source contributions at internal D-026 output:")
    for j, label in enumerate(labels):
        print(f"  {label:24s} 20-20k A={weighted_20_20k[j]*1e6:9.5f} uV"
              f" | 200-20k A={weighted_200_20k[j]*1e6:9.5f} uV"
              f" | 200-20k unweighted={unweighted_200_20k[j]*1e6:9.5f} uV")
    print(f"  RSS resistor noise 20-20k A: {np.linalg.norm(weighted_20_20k)*1e6:.6f} uV")
    print(f"  RSS resistor noise 200-20k A: {np.linalg.norm(weighted_200_20k)*1e6:.6f} uV")
    print(f"  RSS resistor noise 200-20k unweighted: {np.linalg.norm(unweighted_200_20k)*1e6:.6f} uV")
    return labels, unweighted_20_20k, weighted_20_20k, unweighted_200_20k, weighted_200_20k


def main():
    scenarios = {
        "nominal": dict(source_resistance=0.0, grid_stopper=1e3,
                        node_stray=5e-12, output_capacitance=10e-12),
        "stress": dict(source_resistance=0.0, grid_stopper=4.7e3,
                       node_stray=15e-12, output_capacitance=50e-12),
    }
    for name, scenario in scenarios.items():
        run_scenario(name, scenario)
    print("\nNo tube noise, SPICE simulation, physical measurement or safety review.")


if __name__ == "__main__":
    main()
