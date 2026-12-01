#!/usr/bin/env python3
"""Combined G3 tone + D-026 tube and resistor noise propagation by augmented MNA.

Tube voltage-noise sources are ideal series sources between external and
internal triode-grid nodes. Resistor noise uses Norton current sources;
series-RC branch resistors use 4*k*T*R/|Zbranch|^2. The assumed 150 ohm
buffer output impedance terminates the passive network but is not treated as
a physical thermal-noise resistor.
Analytical MNA, not SPICE. Requires Python 3, NumPy and SciPy.
"""
import numpy as np
from scipy.integrate import simpson

# G3 passive tone candidate.
R1, R2, R3, R4, R5, R6 = 10e3, 20e3, 10e3, 680.0, 1.5e6, 20e3
C1 = C2 = 51e-9
C3 = C4 = 2.0e-9
R_BUFFER_OUT = 150.0  # assumed active-buffer output impedance; no thermal source

# D-026 Q-point linearizations.
GM_GAIN, GP_GAIN, IA_GAIN = 1.40449e-3, 14.7018e-6, 0.77408e-3
GM_FOLLOWER, GP_FOLLOWER, IA_FOLLOWER = 1.99931e-3, 20.3985e-6, 2.00907e-3
RA, RK_GAIN, RK_FOLLOWER = 68e3, 2.260e3, 40.2e3
R_FEEDBACK, C_FEEDBACK = 30e3, 22e-6
C_COMP, C_COUPLING, C_OUTPUT = 22e-12, 0.47e-6, 220e-6
R_GRID, R_OUTPUT = 1e6, 100e3
C_GK, C_GA, C_AK = 1.6e-12, 1.7e-12, 0.5e-12

# Blencowe ECC83 average-triode noise model.
SIGMA_ECC83, K_ECC83, SHOT_COEFF = 1.0, 3.8e-14, 3.5e-20
SINGLE_TRIODE_PSD_FACTOR = 2.0
K_B, TEMPERATURE = 1.380649e-23, 290.0
F_LOW, F_HIGH, N_FREQ = 200.0, 20e3, 10001

# Tone nodes 0..6. D-026 external nodes 7..15, internal grids 16..18,
# auxiliary voltage-source currents 19..21.
T_SOURCE, T_BASS_TOP, T_BASS_BOTTOM, T_BASS_WIPER = 0, 1, 2, 3
T_TREBLE_TOP, T_TREBLE_BOTTOM, T_OUTPUT = 4, 5, 6
G1, P1, K1, G2, P2, K2, G3, K3, OUT = (7 + i for i in range(9))
GI1, GI2, GI3 = 16, 17, 18
N_AUX = 22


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


def build_matrix(frequency, scenario, bass=0.5, treble=0.5):
    s = 1j * 2.0 * np.pi * frequency
    y = np.zeros((N_AUX, N_AUX), dtype=complex)

    def resistor(a, b, r):
        stamp(y, a, b, 1.0 / r)

    def capacitor(a, b, c):
        stamp(y, a, b, s * c)

    # Tone network with the buffer's assumed output impedance terminated.
    resistor(None, T_SOURCE, R_BUFFER_OUT)
    resistor(T_SOURCE, T_BASS_TOP, R1)
    resistor(T_BASS_TOP, T_BASS_WIPER, max(R2 * bass, 1e-9))
    resistor(T_BASS_WIPER, T_BASS_BOTTOM, max(R2 * (1.0 - bass), 1e-9))
    capacitor(T_BASS_TOP, T_BASS_WIPER, C1)
    capacitor(T_BASS_BOTTOM, T_BASS_WIPER, C2)
    resistor(T_BASS_BOTTOM, None, R3)
    resistor(T_BASS_WIPER, T_OUTPUT, R4)
    resistor(T_OUTPUT, None, R5)
    capacitor(T_SOURCE, T_TREBLE_TOP, C3)
    resistor(T_TREBLE_TOP, T_OUTPUT, max(R6 * treble, 1e-9))
    resistor(T_OUTPUT, T_TREBLE_BOTTOM, max(R6 * (1.0 - treble), 1e-9))
    capacitor(T_TREBLE_BOTTOM, None, C4)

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
    z_coupling = 1.0 / (s * C_COUPLING)
    stamp(y, T_OUTPUT, G1, 1.0 / (rstop + z_coupling))
    stamp(y, P1, G2, 1.0 / (rstop + z_coupling))
    stamp(y, P2, G3, 1.0 / (rstop + z_coupling))

    capacitor(K3, OUT, C_OUTPUT)
    capacitor(OUT, None, scenario["output_capacitance"])
    for node in (G1, P1, K1, G2, P2, K2, G3, K3):
        capacitor(node, None, scenario["node_stray"])
    capacitor(G2, P2, C_COMP)

    y_fb = 1.0 / (R_FEEDBACK + 1.0 / (s * C_FEEDBACK))
    a = np.zeros(N_AUX, dtype=complex)
    a[OUT], a[K1] = 1.0, -1.0
    y += y_fb * np.outer(a, a)

    # Ideal series voltage noise sources in each external/internal grid lead.
    for j, (external, internal) in enumerate(((G1, GI1), (G2, GI2), (G3, GI3))):
        aux = 19 + j
        y[external, aux] += 1.0
        y[internal, aux] -= 1.0
        y[aux, external] += 1.0
        y[aux, internal] -= 1.0
    return y


def tube_grid_psd(f, gm, ia):
    return SINGLE_TRIODE_PSD_FACTOR * (
        SHOT_COEFF * gm / SIGMA_ECC83 + K_ECC83 * ia**2 / f
    ) / gm**2


def tube_noise(scenario):
    frequencies = np.geomspace(F_LOW, F_HIGH, N_FREQ)
    transfers = np.zeros((3, N_FREQ), dtype=complex)
    for i, f in enumerate(frequencies):
        y = build_matrix(f, scenario)
        rhs = np.zeros((N_AUX, 3), dtype=complex)
        for j in range(3):
            rhs[19 + j, j] = 1.0
        solution = np.linalg.solve(y, rhs)
        transfers[:, i] = solution[OUT, :]
    gms = (GM_GAIN, GM_GAIN, GM_FOLLOWER)
    currents = (IA_GAIN, IA_GAIN, IA_FOLLOWER)
    output_psd = np.array([
        np.abs(transfers[j])**2 * tube_grid_psd(frequencies, gms[j], currents[j])
        for j in range(3)
    ])
    unweighted = np.sqrt(np.array([
        simpson(output_psd[j], x=frequencies) for j in range(3)
    ]))
    weighted = np.sqrt(np.array([
        simpson(output_psd[j] * a_weight_power(frequencies), x=frequencies)
        for j in range(3)
    ]))
    return unweighted, weighted


def resistor_specs(frequency, scenario, bass=0.5, treble=0.5):
    s = 1j * 2.0 * np.pi * frequency
    rstop = scenario["grid_stopper"]
    z_c = 1.0 / (s * C_COUPLING)
    z_input = rstop + z_c
    z_feedback = R_FEEDBACK + 1.0 / (s * C_FEEDBACK)
    return (
        ("tone R1", T_SOURCE, T_BASS_TOP, R1, complex(R1)),
        ("bass pot upper", T_BASS_TOP, T_BASS_WIPER, R2*bass, complex(R2*bass)),
        ("bass pot lower", T_BASS_WIPER, T_BASS_BOTTOM, R2*(1-bass), complex(R2*(1-bass))),
        ("tone R3", T_BASS_BOTTOM, None, R3, complex(R3)),
        ("tone R4", T_BASS_WIPER, T_OUTPUT, R4, complex(R4)),
        ("tone R5", T_OUTPUT, None, R5, complex(R5)),
        ("treble pot upper", T_TREBLE_TOP, T_OUTPUT, R6*treble, complex(R6*treble)),
        ("treble pot lower", T_OUTPUT, T_TREBLE_BOTTOM, R6*(1-treble), complex(R6*(1-treble))),
        ("D026 P1 plate", P1, None, RA, complex(RA)),
        ("D026 K1 cathode", K1, None, RK_GAIN, complex(RK_GAIN)),
        ("D026 P2 plate", P2, None, RA, complex(RA)),
        ("D026 K2 cathode", K2, None, RK_GAIN, complex(RK_GAIN)),
        ("D026 K3 cathode", K3, None, RK_FOLLOWER, complex(RK_FOLLOWER)),
        ("D026 G1 return", G1, None, R_GRID, complex(R_GRID)),
        ("D026 G2 return", G2, None, R_GRID, complex(R_GRID)),
        ("D026 G3 return", G3, None, R_GRID, complex(R_GRID)),
        ("D026 output load", OUT, None, R_OUTPUT, complex(R_OUTPUT)),
        ("D026 feedback", OUT, K1, R_FEEDBACK, z_feedback),
        ("D026 input stopper", T_OUTPUT, G1, rstop, z_input),
        ("D026 G2 stopper", P1, G2, rstop, rstop + z_c),
        ("D026 G3 stopper", P2, G3, rstop, rstop + z_c),
    )


def resistor_noise(scenario):
    frequencies = np.geomspace(F_LOW, F_HIGH, N_FREQ)
    labels = [x[0] for x in resistor_specs(frequencies[0], scenario)]
    output_psd = np.zeros((len(labels), N_FREQ))
    for i, f in enumerate(frequencies):
        y = build_matrix(f, scenario)
        specs = resistor_specs(f, scenario)
        rhs = np.zeros((N_AUX, len(specs)), dtype=complex)
        source_psd = np.zeros(len(specs))
        for j, (_, a, b, resistance, z_total) in enumerate(specs):
            if a is not None:
                rhs[a, j] += 1.0
            if b is not None:
                rhs[b, j] -= 1.0
            source_psd[j] = 4.0 * K_B * TEMPERATURE * resistance / abs(z_total)**2
        solution = np.linalg.solve(y, rhs)
        output_psd[:, i] = np.abs(solution[OUT, :])**2 * source_psd

    weighted_psd = output_psd * a_weight_power(frequencies)
    unweighted = np.sqrt(np.array([
        simpson(output_psd[j], x=frequencies) for j in range(len(labels))
    ]))
    weighted = np.sqrt(np.array([
        simpson(weighted_psd[j], x=frequencies) for j in range(len(labels))
    ]))
    return labels, unweighted, weighted


def main():
    scenarios = {
        "nominal": dict(grid_stopper=1e3, node_stray=5e-12,
                        output_capacitance=10e-12),
        "stress": dict(grid_stopper=4.7e3, node_stray=15e-12,
                       output_capacitance=50e-12),
    }
    for name, scenario in scenarios.items():
        tube_u, tube_a = tube_noise(scenario)
        labels, res_u, res_a = resistor_noise(scenario)
        tone_a = np.linalg.norm(res_a[:8])
        d026_a = np.linalg.norm(res_a[8:])
        total_res_a = np.linalg.norm(res_a)
        total_res_u = np.linalg.norm(res_u)
        total_a = np.sqrt(np.linalg.norm(tube_a)**2 + total_res_a**2)
        total_u = np.sqrt(np.linalg.norm(tube_u)**2 + total_res_u**2)
        print(f"\n{name.upper()} — 290 K, 200 Hz–20 kHz, internal D-026 output")
        print("  Tube Q1/Q2/Q3 A-weighted: " + ", ".join(f"{x*1e6:.5f}" for x in tube_a) + " uV")
        print(f"  Tube RSS: {np.linalg.norm(tube_a)*1e6:.5f} uV A-weighted; "
              f"{np.linalg.norm(tube_u)*1e6:.5f} uV unweighted")
        print(f"  Tone-network resistor RSS: {tone_a*1e6:.5f} uV A-weighted")
        print(f"  D-026 resistor RSS: {d026_a*1e6:.5f} uV A-weighted")
        print(f"  All resistor RSS: {total_res_a*1e6:.5f} uV A-weighted; "
              f"{total_res_u*1e6:.5f} uV unweighted")
        print(f"  Tube + resistor partial RSS: {total_a*1e6:.5f} uV A-weighted; "
              f"{total_u*1e6:.5f} uV unweighted")
        for label, value in zip(labels, res_a):
            print(f"    {label:22s}: {value*1e6:.5f} uV A-weighted")
    print("\nExcluded: E88CC buffer noise, T-pad noise, wiper/contact noise, "
          "output-stage noise, PSU/heater/layout noise and noise below 200 Hz.")
    print("No SPICE noise simulation, physical measurement or safety review.")


if __name__ == "__main__":
    main()
