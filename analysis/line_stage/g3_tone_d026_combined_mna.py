#!/usr/bin/env python3
"""Combined loaded MNA of the G3 passive tone candidate and D-026 ECC83S stage.

The passive tone network drives the actual D-026 input coupling/grid network;
the previous constant equivalent-C approximation is not used here.
Analytical linearized MNA, not SPICE. Requires Python 3 and NumPy.
"""
import numpy as np

# G3 symmetric James-family passive candidate.
R1, R2, R3, R4, R5, R6 = 10e3, 20e3, 10e3, 680.0, 1.5e6, 20e3
C1 = C2 = 51e-9
C3 = C4 = 2.0e-9
R_SOURCE = 150.0

# D-026 Q-point linearizations and topology from project MNA rev 0.3.
GM_GAIN, GP_GAIN = 1.40449e-3, 14.7018e-6
GM_FOLLOWER, GP_FOLLOWER = 1.99931e-3, 20.3985e-6
RA, RK_GAIN, RK_FOLLOWER = 68e3, 2.260e3, 40.2e3
R_FEEDBACK, C_FEEDBACK = 30e3, 22e-6
C_COMP, C_COUPLING, C_OUTPUT = 22e-12, 0.47e-6, 220e-6
R_GRID, R_OUTPUT = 1e6, 100e3
C_GK, C_GA, C_AK = 1.6e-12, 1.7e-12, 0.5e-12

# Tone network nodes 0..6. D-026 nodes are offset by 7.
T_SOURCE, T_BASS_TOP, T_BASS_BOTTOM, T_BASS_WIPER = 0, 1, 2, 3
T_TREBLE_TOP, T_TREBLE_BOTTOM, T_OUTPUT = 4, 5, 6
G1, P1, K1, G2, P2, K2, G3, K3, OUT = (7 + i for i in range(9))
N = 16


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


def build_matrix(frequency, bass=0.5, treble=0.5, scenario=None,
                 feedback_closed=True):
    if scenario is None:
        scenario = dict(grid_stopper=1e3, node_stray=5e-12,
                        output_capacitance=10e-12)
    s = 1j * 2.0 * np.pi * frequency
    y = np.zeros((N, N), dtype=complex)
    rhs = np.zeros(N, dtype=complex)

    def resistor(a, b, r):
        stamp(y, a, b, 1.0 / r)

    def capacitor(a, b, c):
        stamp(y, a, b, s * c)

    # Passive tone network, including its finite source impedance.
    resistor(None, T_SOURCE, R_SOURCE)
    rhs[T_SOURCE] += 1.0 / R_SOURCE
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

    # D-026 three-triode small-signal model.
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

    triode(G1, P1, K1, GM_GAIN, GP_GAIN)
    triode(G2, P2, K2, GM_GAIN, GP_GAIN)
    triode(G3, None, K3, GM_FOLLOWER, GP_FOLLOWER)

    resistor(P1, None, RA)
    resistor(K1, None, RK_GAIN)
    resistor(P2, None, RA)
    resistor(K2, None, RK_GAIN)
    resistor(K3, None, RK_FOLLOWER)
    for node in (G1, G2, G3):
        resistor(node, None, R_GRID)
    resistor(OUT, None, R_OUTPUT)

    # Tone network output drives the real D-026 input coupling capacitor
    # and grid stopper. No separate 1 MOhm // equivalent-C load is added.
    rstop = scenario["grid_stopper"]
    z_input_branch = rstop + 1.0 / (s * C_COUPLING)
    stamp(y, T_OUTPUT, G1, 1.0 / z_input_branch)

    z_interstage = rstop + 1.0 / (s * C_COUPLING)
    stamp(y, P1, G2, 1.0 / z_interstage)
    stamp(y, P2, G3, 1.0 / z_interstage)

    capacitor(K3, OUT, C_OUTPUT)
    capacitor(OUT, None, scenario["output_capacitance"])
    for node in (G1, P1, K1, G2, P2, K2, G3, K3):
        capacitor(node, None, scenario["node_stray"])
    capacitor(G2, P2, C_COMP)

    # Global feedback branch is either included or opened for return ratio.
    z_feedback = R_FEEDBACK + 1.0 / (s * C_FEEDBACK)
    y_feedback = 1.0 / z_feedback
    a = np.zeros(N, dtype=complex)
    a[OUT], a[K1] = 1.0, -1.0
    if feedback_closed:
        y += y_feedback * np.outer(a, a)
    return y, rhs, a, y_feedback


def closed_gain(frequency, bass=0.5, treble=0.5, scenario=None):
    y, rhs, _, _ = build_matrix(frequency, bass, treble, scenario, True)
    return np.linalg.solve(y, rhs)[OUT]


def return_ratio(frequency, bass=0.5, treble=0.5, scenario=None):
    y, _, a, y_feedback = build_matrix(frequency, bass, treble, scenario, False)
    return y_feedback * np.dot(a, np.linalg.solve(y, a))


def margins(bass=0.5, treble=0.5, scenario=None):
    frequencies = np.logspace(0, 8, 5000)
    loop = np.array([return_ratio(f, bass, treble, scenario) for f in frequencies])
    mag_db = 20.0 * np.log10(np.abs(loop))
    phase_deg = np.unwrap(np.angle(loop)) * 180.0 / np.pi

    gain_crossings = []
    for i in np.where(np.diff(np.sign(mag_db)) != 0)[0]:
        x0, x1 = np.log10(frequencies[i:i+2])
        y0, y1 = mag_db[i:i+2]
        x = x0 + (0.0 - y0) * (x1 - x0) / (y1 - y0)
        f_cross = 10.0**x
        phase = np.interp(x, np.log10(frequencies), phase_deg)
        gain_crossings.append((f_cross, phase, 180.0 + phase))

    phase_crossings = []
    indices = np.where((phase_deg[:-1] > -180.0)
                       & (phase_deg[1:] <= -180.0))[0]
    for i in indices:
        x0, x1 = np.log10(frequencies[i:i+2])
        y0, y1 = phase_deg[i:i+2]
        x = x0 + (-180.0 - y0) * (x1 - x0) / (y1 - y0)
        f_cross = 10.0**x
        t_cross = return_ratio(f_cross, bass, treble, scenario)
        phase_crossings.append((f_cross, -20.0 * np.log10(abs(t_cross))))
    return gain_crossings, phase_crossings


def determinant_residual(frequency, bass, treble, scenario):
    y_open, _, a, y_feedback = build_matrix(
        frequency, bass, treble, scenario, False
    )
    y_closed = y_open + y_feedback * np.outer(a, a)
    t = y_feedback * np.dot(a, np.linalg.solve(y_open, a))
    ratio = np.linalg.det(y_closed) / np.linalg.det(y_open)
    return abs(ratio - (1.0 + t))


def main():
    scenarios = {
        "nominal": dict(grid_stopper=1e3, node_stray=5e-12,
                        output_capacitance=10e-12),
        "stress": dict(grid_stopper=4.7e3, node_stray=15e-12,
                       output_capacitance=50e-12),
    }
    settings = (
        ("flat", 0.5, 0.5),
        ("both boost", 0.0, 0.0),
        ("both cut", 1.0, 1.0),
        ("bass boost / treble cut", 0.0, 1.0),
        ("bass cut / treble boost", 1.0, 0.0),
    )
    frequencies = np.geomspace(10.0, 50e3, 301)
    print("Combined G3 tone network + D-026 MNA (not SPICE)")
    for scenario_name, scenario in scenarios.items():
        print(f"\n{scenario_name.upper()} scenario: {scenario}")
        for label, bass, treble in settings:
            gain_1k = db(closed_gain(1e3, bass, treble, scenario))
            connector_gain = gain_1k - 6.0206 + 20*np.log10(0.959813452183423) - 0.620
            gc, pc = margins(bass, treble, scenario)
            print(f"  {label}: 1 kHz={gain_1k:+.4f} dB at D-026 output; "
                  f"conditional connector={connector_gain:+.4f} dB; "
                  f"PM={gc[0][2]:.3f} deg at {gc[0][0]:.1f} Hz; "
                  f"GM={pc[0][1]:.3f} dB at {pc[0][0]:.1f} Hz")

        flat_db = np.array([db(closed_gain(f, 0.5, 0.5, scenario))
                            for f in frequencies])
        reference = db(closed_gain(1e3, 0.5, 0.5, scenario))
        relative = flat_db - reference
        i_min, i_max = int(np.argmin(relative)), int(np.argmax(relative))
        print(f"  Flat response relative to 1 kHz: {relative.min():+.4f} dB "
              f"at {frequencies[i_min]:.1f} Hz to {relative.max():+.4f} dB "
              f"at {frequencies[i_max]:.1f} Hz; p-p={np.ptp(relative):.4f} dB")

        gc, pc = margins(0.5, 0.5, scenario)
        for f in (1e3, gc[0][0], pc[0][0]):
            print(f"  determinant identity residual at {f:.1f} Hz: "
                  f"{determinant_residual(f, 0.5, 0.5, scenario):.3e}")

    print("\nNo SPICE simulation, nonlinear transient analysis, physical measurement or safety review.")


if __name__ == "__main__":
    main()
