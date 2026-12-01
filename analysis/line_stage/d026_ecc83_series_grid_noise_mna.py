#!/usr/bin/env python3
"""D-026 ECC83S line-stage tube-noise propagation with series grid sources.

The three Blencowe equivalent grid-voltage noise sources are inserted in
series in the respective grid leads using augmented MNA voltage-source
unknowns. This is analytical linearized MNA, not SPICE or measurement.
Requires Python 3, NumPy and SciPy.
"""
import numpy as np
from scipy.integrate import simpson

# Q-point derivatives and currents from the D-026 project MNA report rev 0.3.
GM_GAIN = 1.40449e-3
GP_GAIN = 14.7018e-6
IA_GAIN = 0.77408e-3
GM_FOLLOWER = 1.99931e-3
GP_FOLLOWER = 20.3985e-6
IA_FOLLOWER = 2.00907e-3

# D-026 small-signal circuit.
RA = 68e3
RK_GAIN = 2.260e3
RK_FOLLOWER = 40.2e3
R_FEEDBACK = 30e3
C_FEEDBACK = 22e-6
C_COMP = 22e-12
C_COUPLING = 0.47e-6
C_OUTPUT = 220e-6
R_GRID = 1e6
R_OUTPUT = 100e3
C_GK = 1.6e-12
C_GA = 1.7e-12
C_AK = 0.5e-12

# External grid, plate, cathode, output nodes.
G1, P1, K1, G2, P2, K2, G3, K3, OUT = range(9)
# Internal tube-grid nodes, behind the series noise sources.
GI1, GI2, GI3 = 9, 10, 11
N_NODE = 12
N_AUX = 15

# Blencowe ECC83 single-section correction: 2x PSD (+3.0103 dB).
SIGMA_ECC83 = 1.0
K_ECC83 = 3.8e-14
SHOT_COEFF = 3.5e-20
F_LOW = 200.0
F_HIGH = 20e3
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
    a_db = 20.0 * np.log10(ra) + 2.0
    return 10.0**(a_db / 10.0)


def build_augmented_matrix(frequency, scenario):
    w = 2.0 * np.pi * frequency
    s = 1j * w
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
    stamp(y, P1, G2, 1.0 / (rstop + 1.0 / (s * C_COUPLING)))
    stamp(y, P2, G3, 1.0 / (rstop + 1.0 / (s * C_COUPLING)))
    stamp(y, None, G1, 1.0 / (
        scenario["source_resistance"] + rstop + 1.0 / (s * C_COUPLING)
    ))
    capacitor(K3, OUT, C_OUTPUT)
    capacitor(OUT, None, scenario["output_capacitance"])
    for node in (G1, P1, K1, G2, P2, K2, G3, K3):
        capacitor(node, None, scenario["node_stray"])

    # External compensation capacitor is connected to the external G2 lead.
    capacitor(G2, P2, C_COMP)

    # Close the global feedback branch, exactly as the D-026 AC MNA.
    y_fb = 1.0 / (R_FEEDBACK + 1.0 / (s * C_FEEDBACK))
    a = np.zeros(N_AUX, dtype=complex)
    a[OUT] = 1.0
    a[K1] = -1.0
    y += y_fb * np.outer(a, a)

    # Ideal series voltage noise sources: Vexternal_grid - Vinternal_grid = en.
    # MNA auxiliary currents enforce each source voltage; no grid is clamped.
    for j, (external, internal) in enumerate(
        ((G1, GI1), (G2, GI2), (G3, GI3))
    ):
        aux = N_NODE + j
        y[external, aux] += 1.0
        y[internal, aux] -= 1.0
        y[aux, external] += 1.0
        y[aux, internal] -= 1.0
    return y


def noise_psd_grid(frequency, gm, ia):
    # ECC83 average-triode empirical PSD; factor 2 for one triode section.
    return 2.0 * (
        SHOT_COEFF * gm / SIGMA_ECC83 + K_ECC83 * ia**2 / frequency
    ) / gm**2


def run_scenario(name, scenario):
    frequencies = np.geomspace(F_LOW, F_HIGH, N_FREQ)
    transfers = np.zeros((3, N_FREQ), dtype=complex)
    for i, frequency in enumerate(frequencies):
        y = build_augmented_matrix(frequency, scenario)
        rhs = np.zeros((N_AUX, 3), dtype=complex)
        for j in range(3):
            rhs[N_NODE + j, j] = 1.0  # 1 V series source, one at a time
        solution = np.linalg.solve(y, rhs)
        transfers[:, i] = solution[OUT, :]

    gms = (GM_GAIN, GM_GAIN, GM_FOLLOWER)
    currents = (IA_GAIN, IA_GAIN, IA_FOLLOWER)
    output_psd = np.array([
        np.abs(transfers[j])**2 * noise_psd_grid(frequencies, gms[j], currents[j])
        for j in range(3)
    ])
    unweighted = np.sqrt(np.array([
        simpson(output_psd[j], x=frequencies) for j in range(3)
    ]))
    weighted = np.sqrt(np.array([
        simpson(output_psd[j] * a_weight_power(frequencies), x=frequencies)
        for j in range(3)
    ]))
    print(f"\n{name.upper()} scenario: {scenario}")
    print("Tube noise at D-026 output, 200 Hz-20 kHz:")
    for label, u, a in zip(("Q1 gain triode", "Q2 gain triode", "Q3 follower"),
                           unweighted, weighted):
        print(f"  {label}: {u*1e6:.6f} uV RMS unweighted, {a*1e6:.6f} uV RMS A-weighted")
    print(f"  RSS: {np.linalg.norm(unweighted)*1e6:.6f} uV RMS unweighted")
    print(f"  RSS: {np.linalg.norm(weighted)*1e6:.6f} uV RMS A-weighted")
    idx = np.argmin(np.abs(frequencies - 1e3))
    print("1 kHz magnitude transfer from each series grid-noise source:")
    for label, h in zip(("Q1", "Q2", "Q3"), transfers[:, idx]):
        print(f"  {label}: {abs(h):.6f} V/V ({20*np.log10(abs(h)):+.4f} dB)")
    return frequencies, transfers, unweighted, weighted


def main():
    # Analytic Blencowe Eq. (6) input-noise cross-check.
    for label, gm, ia in (
        ("gain triode", GM_GAIN, IA_GAIN),
        ("follower", GM_FOLLOWER, IA_FOLLOWER),
    ):
        v2 = 2.0 * (
            SHOT_COEFF * gm / SIGMA_ECC83 * (F_HIGH - F_LOW)
            + K_ECC83 * ia**2 * np.log(F_HIGH / F_LOW)
        ) / gm**2
        print(f"{label} analytic grid EIN, 200 Hz-20 kHz: {np.sqrt(v2)*1e6:.6f} uV RMS")

    scenarios = {
        "nominal": dict(source_resistance=1e3, grid_stopper=1e3,
                        node_stray=5e-12, output_capacitance=10e-12),
        "stress": dict(source_resistance=5e3, grid_stopper=4.7e3,
                       node_stray=15e-12, output_capacitance=50e-12),
    }
    for name, scenario in scenarios.items():
        run_scenario(name, scenario)
    print("\nNo resistor noise, noise below 200 Hz, SPICE simulation, physical measurement or safety review.")


if __name__ == "__main__":
    main()
