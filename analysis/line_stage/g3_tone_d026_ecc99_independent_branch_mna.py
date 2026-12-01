#!/usr/bin/env python3
"""Integrated G3 + D-026 + independent-branch ECC99 RCA small-signal MNA.

The ECC99 output stage uses separate 5.6 kohm cathode resistors and separate
22 ohm / 470 uF output branches. Each ECC99 grid has two 3.9 Mohm returns
in parallel to an AC-grounded reference (1.95 Mohm effective per grid).
Analytical linearized MNA, not SPICE. Requires Python 3 and NumPy.
"""
import numpy as np

# G3 passive tone network.
R1, R2, R3, R4, R5, R6 = 10e3, 20e3, 10e3, 680.0, 1.5e6, 20e3
C1 = C2 = 51e-9
C3 = C4 = 2.0e-9
R_BUFFER_OUT = 150.0

# D-026 ECC83S small-signal Q-point model.
GM_GAIN, GP_GAIN = 1.40449e-3, 14.7018e-6
GM_FOLLOWER, GP_FOLLOWER = 1.99931e-3, 20.3985e-6
RA, RK_GAIN, RK_FOLLOWER = 68e3, 2.260e3, 40.2e3
R_FEEDBACK, C_FEEDBACK = 30e3, 22e-6
C_COMP, C_COUPLING, C_D026_OUT = 22e-12, 0.47e-6, 220e-6
R_GRID_D026 = 1e6
C_GK_D026, C_GA_D026, C_AK_D026 = 1.6e-12, 1.7e-12, 0.5e-12

# ECC99 per-section linearization and JJ datasheet capacitances.
GM_ECC99, GP_ECC99 = 9.667e-3, 1.0 / 2.345e3
R_ECC99_GRID_EACH = 3.9e6 / 2.0
R_ECC99_STOP = 1e3
R_ECC99_K = 5.6e3
R_ECC99_ISO = 22.0
C_ECC99_OUT_EACH = 470e-6
C_GK_ECC99, C_GA_ECC99 = 5.8e-12, 5.1e-12
C_AK_ECC99_I, C_AK_ECC99_II = 0.91e-12, 0.81e-12
R_RCA_LOAD = 10e3

# Nodes: tone 0..6; D-026 external 7..15; D-026 internal grids 16..18;
# ECC99 external grids 19..20; internal grids 21..22; cathodes 23..24;
# RCA bus 25; auxiliary zero-volt source currents 26..30.
T_SOURCE, BASS_TOP, BASS_BOTTOM, BASS_WIPER = 0, 1, 2, 3
TREBLE_TOP, TREBLE_BOTTOM, TONE_OUT = 4, 5, 6
G1, P1, K1, G2, P2, K2, G3, K3, D_OUT = range(7, 16)
GI1, GI2, GI3 = 16, 17, 18
EG1, EG2, EGI1, EGI2, EK1, EK2, RCA_OUT = range(19, 26)
N_TOTAL = 31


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
                 feedback_closed=True, include_output_load=True,
                 source_voltage=1.0):
    if scenario is None:
        scenario = dict(grid_stopper=1e3, node_stray=5e-12,
                        output_stage_stray=5e-12)
    s = 1j * 2.0 * np.pi * frequency
    y = np.zeros((N_TOTAL, N_TOTAL), dtype=complex)
    rhs = np.zeros(N_TOTAL, dtype=complex)

    def resistor(a, b, resistance):
        stamp(y, a, b, 1.0 / resistance)

    def capacitor(a, b, capacitance):
        stamp(y, a, b, s * capacitance)

    def series_rc(a, b, resistance, capacitance):
        stamp(y, a, b, 1.0 / (resistance + 1.0 / (s * capacitance)))

    # Tone network with finite source resistance.
    resistor(None, T_SOURCE, R_BUFFER_OUT)
    rhs[T_SOURCE] += source_voltage / R_BUFFER_OUT
    resistor(T_SOURCE, BASS_TOP, R1)
    resistor(BASS_TOP, BASS_WIPER, max(R2 * bass, 1e-9))
    resistor(BASS_WIPER, BASS_BOTTOM, max(R2 * (1.0 - bass), 1e-9))
    capacitor(BASS_TOP, BASS_WIPER, C1)
    capacitor(BASS_BOTTOM, BASS_WIPER, C2)
    resistor(BASS_BOTTOM, None, R3)
    resistor(BASS_WIPER, TONE_OUT, R4)
    resistor(TONE_OUT, None, R5)
    capacitor(T_SOURCE, TREBLE_TOP, C3)
    resistor(TREBLE_TOP, TONE_OUT, max(R6 * treble, 1e-9))
    resistor(TONE_OUT, TREBLE_BOTTOM, max(R6 * (1.0 - treble), 1e-9))
    capacitor(TREBLE_BOTTOM, None, C4)

    def triode(grid, plate, cathode, gm, gp, cgk, cga, cak):
        if plate is not None:
            y[plate, grid] += gm
            y[plate, cathode] -= gm + gp
            y[plate, plate] += gp
        y[cathode, grid] -= gm
        y[cathode, cathode] += gm + gp
        if plate is not None:
            y[cathode, plate] -= gp
        capacitor(grid, cathode, cgk)
        capacitor(grid, plate, cga)
        capacitor(plate, cathode, cak)

    # D-026: two gain stages and one cathode follower.
    triode(GI1, P1, K1, GM_GAIN, GP_GAIN,
           C_GK_D026, C_GA_D026, C_AK_D026)
    triode(GI2, P2, K2, GM_GAIN, GP_GAIN,
           C_GK_D026, C_GA_D026, C_AK_D026)
    triode(GI3, None, K3, GM_FOLLOWER, GP_FOLLOWER,
           C_GK_D026, C_GA_D026, C_AK_D026)
    resistor(P1, None, RA)
    resistor(K1, None, RK_GAIN)
    resistor(P2, None, RA)
    resistor(K2, None, RK_GAIN)
    resistor(K3, None, RK_FOLLOWER)
    for node in (G1, G2, G3):
        resistor(node, None, R_GRID_D026)

    rstop = scenario["grid_stopper"]
    series_rc(TONE_OUT, G1, rstop, C_COUPLING)
    series_rc(P1, G2, rstop, C_COUPLING)
    series_rc(P2, G3, rstop, C_COUPLING)
    capacitor(K3, D_OUT, C_D026_OUT)
    for node in (G1, P1, K1, G2, P2, K2, G3, K3):
        capacitor(node, None, scenario["node_stray"])
    capacitor(G2, P2, C_COMP)

    # Independent ECC99 grid returns: 2 x 3.9 Mohm per grid.
    resistor(D_OUT, EG1, R_ECC99_STOP)
    resistor(D_OUT, EG2, R_ECC99_STOP)
    resistor(EG1, None, R_ECC99_GRID_EACH)
    resistor(EG2, None, R_ECC99_GRID_EACH)
    capacitor(D_OUT, None, scenario["output_stage_stray"])

    # Two independent ECC99 triodes and cathode/output branches.
    triode(EGI1, None, EK1, GM_ECC99, GP_ECC99,
           C_GK_ECC99, C_GA_ECC99, C_AK_ECC99_I)
    triode(EGI2, None, EK2, GM_ECC99, GP_ECC99,
           C_GK_ECC99, C_GA_ECC99, C_AK_ECC99_II)
    resistor(EK1, None, R_ECC99_K)
    resistor(EK2, None, R_ECC99_K)
    series_rc(EK1, RCA_OUT, R_ECC99_ISO, C_ECC99_OUT_EACH)
    series_rc(EK2, RCA_OUT, R_ECC99_ISO, C_ECC99_OUT_EACH)
    if include_output_load:
        resistor(RCA_OUT, None, R_RCA_LOAD)

    # D-026 global feedback.
    y_feedback = 1.0 / (R_FEEDBACK + 1.0 / (s * C_FEEDBACK))
    a = np.zeros(N_TOTAL, dtype=complex)
    a[D_OUT], a[K1] = 1.0, -1.0
    if feedback_closed:
        y += y_feedback * np.outer(a, a)

    # Ideal zero-volt sources preserve external/internal grid nodes.
    for j, (external, internal) in enumerate((
        (G1, GI1), (G2, GI2), (G3, GI3), (EG1, EGI1), (EG2, EGI2)
    )):
        aux = 26 + j
        y[external, aux] += 1.0
        y[internal, aux] -= 1.0
        y[aux, external] += 1.0
        y[aux, internal] -= 1.0

    return y, rhs, a, y_feedback


def closed_gain(frequency, bass, treble, scenario):
    y, rhs, _, _ = build_matrix(frequency, bass, treble, scenario)
    return np.linalg.solve(y, rhs)[RCA_OUT]


def return_ratio(frequency, bass, treble, scenario):
    y, _, a, y_feedback = build_matrix(
        frequency, bass, treble, scenario, False, True, 0.0
    )
    return y_feedback * np.dot(a, np.linalg.solve(y, a))


def margins(bass, treble, scenario):
    frequencies = np.logspace(0, 8, 5000)
    loop = np.array([return_ratio(f, bass, treble, scenario) for f in frequencies])
    magnitude_db = 20.0 * np.log10(np.abs(loop))
    phase_deg = np.unwrap(np.angle(loop)) * 180.0 / np.pi
    gain_crossings, phase_crossings = [], []
    for i in np.where(np.diff(np.sign(magnitude_db)) != 0)[0]:
        x0, x1 = np.log10(frequencies[i:i+2])
        y0, y1 = magnitude_db[i:i+2]
        x = x0 + (0.0-y0) * (x1-x0) / (y1-y0)
        f_cross = 10.0**x
        phase = np.interp(x, np.log10(frequencies), phase_deg)
        gain_crossings.append((f_cross, 180.0+phase))
    indices = np.where((phase_deg[:-1] > -180.0)
                       & (phase_deg[1:] <= -180.0))[0]
    for i in indices:
        x0, x1 = np.log10(frequencies[i:i+2])
        y0, y1 = phase_deg[i:i+2]
        x = x0 + (-180.0-y0) * (x1-x0) / (y1-y0)
        f_cross = 10.0**x
        phase_crossings.append((
            f_cross,
            -20.0*np.log10(abs(return_ratio(f_cross, bass, treble, scenario)))
        ))
    return gain_crossings, phase_crossings


def output_impedance(frequency, scenario, active_branches=2):
    y, rhs, _, _ = build_matrix(
        frequency, 0.5, 0.5, scenario, True, False, 0.0
    )
    # Remove one ECC99 output branch for the one-section-available case.
    if active_branches == 1:
        s = 1j * 2.0 * np.pi * frequency
        y[EK2, EK2] -= 1.0 / R_ECC99_K
        y[EK2, EK2] += 1.0 / R_ECC99_K  # keep DC cathode resistor
        branch_y = 1.0 / (R_ECC99_ISO + 1.0 / (s * C_ECC99_OUT_EACH))
        y[EK2, EK2] -= branch_y
        y[EK2, RCA_OUT] += branch_y
        y[RCA_OUT, EK2] += branch_y
        y[RCA_OUT, RCA_OUT] -= branch_y
    rhs[RCA_OUT] = 1.0
    return np.linalg.solve(y, rhs)[RCA_OUT]


def determinant_residual(frequency, bass, treble, scenario):
    y_open, _, a, y_feedback = build_matrix(
        frequency, bass, treble, scenario, False, True, 0.0
    )
    y_closed = y_open + y_feedback * np.outer(a, a)
    t = y_feedback * np.dot(a, np.linalg.solve(y_open, a))
    return abs(np.linalg.det(y_closed)/np.linalg.det(y_open) - (1.0+t))


def main():
    scenarios = {
        "nominal": dict(grid_stopper=1e3, node_stray=5e-12,
                        output_stage_stray=5e-12),
        "stress": dict(grid_stopper=4.7e3, node_stray=15e-12,
                       output_stage_stray=15e-12),
    }
    settings = (
        ("flat", 0.5, 0.5), ("both boost", 0.0, 0.0),
        ("both cut", 1.0, 1.0), ("bass boost / treble cut", 0.0, 1.0),
        ("bass cut / treble boost", 1.0, 0.0),
    )
    frequencies = np.geomspace(10.0, 50e3, 301)
    print("G3 + D-026 + independent ECC99 branch MNA (not SPICE)")
    print("Assumed bias reference is AC ground; two 3.9 Mohm returns per grid.")
    for name, scenario in scenarios.items():
        print(f"\\n{name.upper()} scenario")
        for label, bass, treble in settings:
            g1k = db(closed_gain(1e3, bass, treble, scenario))
            gc, pc = margins(bass, treble, scenario)
            print(f"  {label}: RCA gain={g1k:+.4f} dB; "
                  f"PM={gc[0][1]:.3f} deg; GM={pc[0][1]:.3f} dB")
        flat = np.array([db(closed_gain(f, 0.5, 0.5, scenario))
                         for f in frequencies])
        reference = db(closed_gain(1e3, 0.5, 0.5, scenario))
        relative = flat - reference
        print(f"  Flat response: {relative.min():+.4f} to {relative.max():+.4f} dB; "
              f"p-p={np.ptp(relative):.4f} dB")
        for f in (20.0, 1e3, 20e3, 50e3):
            z = output_impedance(f, scenario, 2)
            print(f"  Zout {f:g} Hz, both branches: {abs(z):.3f} ohm, "
                  f"phase {np.angle(z, deg=True):+.3f} deg")
        z_one = output_impedance(20.0, scenario, 1)
        print(f"  Zout 20 Hz, one branch: {abs(z_one):.3f} ohm")
        gc, pc = margins(0.5, 0.5, scenario)
        for f in (1e3, gc[0][0], pc[0][0]):
            print(f"  determinant residual at {f:.1f} Hz: "
                  f"{determinant_residual(f, 0.5, 0.5, scenario):.3e}")
    print("No SPICE simulation, nonlinear transient analysis, physical measurement or safety review.")


if __name__ == "__main__":
    main()
