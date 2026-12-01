#!/usr/bin/env python3
"""Integrated G3 tone + D-026 + parallel-ECC99 RCA MNA (JJ datasheet capacitances).

The D-026 output drives the proposed ECC99 grid bus through the existing
220 uF coupling capacitor. The ECC99 input is modeled as a proposed 1 MOhm
common grid return, one 1 kOhm stopper per triode, and the JJ datasheet
triode capacitance values (systems I and II). Analytical linearized MNA, not SPICE.
Requires Python 3 and NumPy.
"""
import numpy as np

# G3 passive tone candidate.
R1, R2, R3, R4, R5, R6 = 10e3, 20e3, 10e3, 680.0, 1.5e6, 20e3
C1 = C2 = 51e-9
C3 = C4 = 2.0e-9
R_BUFFER_OUT = 150.0

# D-026 linearized Q points and topology.
GM_GAIN, GP_GAIN = 1.40449e-3, 14.7018e-6
GM_FOLLOWER, GP_FOLLOWER = 1.99931e-3, 20.3985e-6
RA, RK_GAIN, RK_FOLLOWER = 68e3, 2.260e3, 40.2e3
R_FEEDBACK, C_FEEDBACK = 30e3, 22e-6
C_COMP, C_COUPLING, C_D026_OUT = 22e-12, 0.47e-6, 220e-6
R_GRID_D026 = 1e6
C_GK_D026, C_GA_D026, C_AK_D026 = 1.6e-12, 1.7e-12, 0.5e-12

# Proposed parallel-ECC99 RCA output stage.
GM_ECC99, GP_ECC99 = 9.667e-3, 1.0 / 2.345e3
IA_ECC99 = 17.8458e-3
R_ECC99_GRID = 1e6            # common grid return to +96.41 V reference
R_ECC99_STOP = 1e3            # one stopper per triode
R_ECC99_BALLAST = 22.0        # one cathode ballast per triode
R_ECC99_K_COMMON = 2.8e3
C_GK_ECC99, C_GA_ECC99 = 5.8e-12, 5.1e-12
C_AK_ECC99_SYSTEM_I, C_AK_ECC99_SYSTEM_II = 0.91e-12, 0.81e-12
C_ECC99_OUT = 220e-6
R_RCA_LOAD = 10e3

# Tone nodes 0..6; D-026 external nodes 7..15; D-026 internal grids 16..18;
# ECC99 nodes 19..26; auxiliary ideal series-noise-source currents 27..31.
T_SOURCE, T_BASS_TOP, T_BASS_BOTTOM, T_BASS_WIPER = 0, 1, 2, 3
T_TREBLE_TOP, T_TREBLE_BOTTOM, T_OUTPUT = 4, 5, 6
G1, P1, K1, G2, P2, K2, G3, K3, D_OUT = range(7, 16)
GI1, GI2, GI3 = 16, 17, 18
EG1, EGI1, EK1, EG2, EGI2, EK2, EK_COMMON, RCA_OUT = 19, 20, 21, 22, 23, 24, 25, 26
N_TOTAL = 32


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

    def resistor(a, b, r):
        stamp(y, a, b, 1.0 / r)

    def capacitor(a, b, c):
        stamp(y, a, b, s * c)

    # Passive tone network, driven by a 1 V source through 150 ohm.
    resistor(None, T_SOURCE, R_BUFFER_OUT)
    rhs[T_SOURCE] += source_voltage / R_BUFFER_OUT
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

    # D-026: two gain stages and cathode follower.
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
    z_coupling = 1.0 / (s * C_COUPLING)
    stamp(y, T_OUTPUT, G1, 1.0 / (rstop + z_coupling))
    stamp(y, P1, G2, 1.0 / (rstop + z_coupling))
    stamp(y, P2, G3, 1.0 / (rstop + z_coupling))
    # Existing D-026 output coupling capacitor now drives ECC99 grid bus.
    capacitor(K3, D_OUT, C_D026_OUT)
    for node in (G1, P1, K1, G2, P2, K2, G3, K3):
        capacitor(node, None, scenario["node_stray"])
    capacitor(G2, P2, C_COMP)

    # Proposed ECC99 input: one common grid return, individual grid stoppers.
    resistor(D_OUT, None, R_ECC99_GRID)  # to AC-grounded +96.41 V bias reference
    resistor(D_OUT, EG1, R_ECC99_STOP)
    resistor(D_OUT, EG2, R_ECC99_STOP)
    capacitor(D_OUT, None, scenario["output_stage_stray"])

    # Two parallel ECC99 triodes, each with its own cathode ballast.
    triode(EGI1, None, EK1, GM_ECC99, GP_ECC99,
           C_GK_ECC99, C_GA_ECC99, C_AK_ECC99_SYSTEM_I)
    triode(EGI2, None, EK2, GM_ECC99, GP_ECC99,
           C_GK_ECC99, C_GA_ECC99, C_AK_ECC99_SYSTEM_II)
    resistor(EK1, EK_COMMON, R_ECC99_BALLAST)
    resistor(EK2, EK_COMMON, R_ECC99_BALLAST)
    resistor(EK_COMMON, None, R_ECC99_K_COMMON)
    capacitor(EK_COMMON, RCA_OUT, C_ECC99_OUT)
    if include_output_load:
        resistor(RCA_OUT, None, R_RCA_LOAD)

    # D-026 global feedback.
    y_feedback = 1.0 / (R_FEEDBACK + 1.0 / (s * C_FEEDBACK))
    a = np.zeros(N_TOTAL, dtype=complex)
    a[D_OUT], a[K1] = 1.0, -1.0
    if feedback_closed:
        y += y_feedback * np.outer(a, a)

    # Zero-volt sources preserve separate external/internal grid nodes.
    # Noise analyses drive the corresponding auxiliary RHS entries.
    for j, (external, internal) in enumerate((
        (G1, GI1), (G2, GI2), (G3, GI3), (EG1, EGI1), (EG2, EGI2)
    )):
        aux = 27 + j
        y[external, aux] += 1.0
        y[internal, aux] -= 1.0
        y[aux, external] += 1.0
        y[aux, internal] -= 1.0

    return y, rhs, a, y_feedback


def closed_gain(frequency, bass=0.5, treble=0.5, scenario=None):
    y, rhs, _, _ = build_matrix(frequency, bass, treble, scenario, True, True, 1.0)
    return np.linalg.solve(y, rhs)[RCA_OUT]


def return_ratio(frequency, bass=0.5, treble=0.5, scenario=None):
    y, _, a, y_feedback = build_matrix(
        frequency, bass, treble, scenario, False, True, 0.0
    )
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
        x = x0 + (0.0-y0) * (x1-x0) / (y1-y0)
        f_cross = 10.0**x
        phase = np.interp(x, np.log10(frequencies), phase_deg)
        gain_crossings.append((f_cross, 180.0 + phase))
    phase_crossings = []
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


def determinant_residual(frequency, bass=0.5, treble=0.5, scenario=None):
    y_open, _, a, y_feedback = build_matrix(
        frequency, bass, treble, scenario, False, True, 0.0
    )
    y_closed = y_open + y_feedback * np.outer(a, a)
    t = y_feedback * np.dot(a, np.linalg.solve(y_open, a))
    return abs(np.linalg.det(y_closed)/np.linalg.det(y_open) - (1.0+t))


def output_impedance(frequency, scenario=None):
    y, rhs, _, _ = build_matrix(
        frequency, 0.5, 0.5, scenario, True, False, 0.0
    )
    rhs[RCA_OUT] = 1.0
    return np.linalg.solve(y, rhs)[RCA_OUT]


def ecc99_port_model(frequency):
    """Standalone ECC99 input impedance and grid-to-RCA transfer."""
    s = 1j * 2.0 * np.pi * frequency
    # Nodes: grid bus, external grid 1, internal grid 1, cathode 1,
    # external grid 2, internal grid 2, cathode 2, common cathode, RCA.
    n = 11
    y = np.zeros((n, n), dtype=complex)
    rhs = np.zeros(n, dtype=complex)

    def resistor(a, b, r):
        stamp(y, a, b, 1.0/r)

    def capacitor(a, b, c):
        stamp(y, a, b, s*c)

    resistor(0, None, R_ECC99_GRID)
    resistor(0, 1, R_ECC99_STOP)
    resistor(0, 4, R_ECC99_STOP)
    for grid, cathode, cak in ((2, 3, C_AK_ECC99_SYSTEM_I), (5, 6, C_AK_ECC99_SYSTEM_II)):
        y[cathode, grid] -= GM_ECC99
        y[cathode, cathode] += GM_ECC99 + GP_ECC99
        capacitor(grid, cathode, C_GK_ECC99)
        capacitor(grid, None, C_GA_ECC99)
        capacitor(cathode, None, cak)
    resistor(3, 7, R_ECC99_BALLAST)
    resistor(6, 7, R_ECC99_BALLAST)
    resistor(7, None, R_ECC99_K_COMMON)
    capacitor(7, 8, C_ECC99_OUT)
    resistor(8, None, R_RCA_LOAD)
    # Ideal zero-volt links from each stopper output to its tube grid.
    for (external, internal, aux) in ((1, 2, 9), (4, 5, 10)):
        y[external, aux] += 1.0
        y[internal, aux] -= 1.0
        y[aux, external] += 1.0
        y[aux, internal] -= 1.0

    # Input impedance: 1 A test current into grid bus.
    rhs_z = rhs.copy()
    rhs_z[0] = 1.0
    zin = np.linalg.solve(y, rhs_z)[0]

    # Grid-to-RCA gain: ideal 1 V source at grid bus via large conductance.
    y_gain = y.copy()
    rhs_gain = rhs.copy()
    y_gain[0, 0] += 1e12
    rhs_gain[0] += 1e12
    gain = np.linalg.solve(y_gain, rhs_gain)[8]
    return zin, gain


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
    print("Integrated G3 tone + D-026 + parallel ECC99 RCA MNA (not SPICE)")
    print("Proposed ECC99 interface: 1 MOhm common grid return, 1 kOhm per-grid stopper.")
    for name, scenario in scenarios.items():
        print(f"\n{name.upper()} scenario: {scenario}")
        for label, bass, treble in settings:
            gain_1k = db(closed_gain(1e3, bass, treble, scenario))
            connector_gain = gain_1k - 6.0206 + 20*np.log10(0.959813452183423)
            gc, pc = margins(bass, treble, scenario)
            print(f"  {label}: RCA 1 kHz={gain_1k:+.4f} dB; "
                  f"conditional system gain={connector_gain:+.4f} dB; "
                  f"PM={gc[0][1]:.3f} deg at {gc[0][0]:.1f} Hz; "
                  f"GM={pc[0][1]:.3f} dB at {pc[0][0]:.1f} Hz")
        flat = np.array([db(closed_gain(f, 0.5, 0.5, scenario))
                         for f in frequencies])
        reference = db(closed_gain(1e3, 0.5, 0.5, scenario))
        relative = flat - reference
        i_min, i_max = int(np.argmin(relative)), int(np.argmax(relative))
        print(f"  Flat response: {relative.min():+.4f} dB at {frequencies[i_min]:.1f} Hz "
              f"to {relative.max():+.4f} dB at {frequencies[i_max]:.1f} Hz; "
              f"p-p={np.ptp(relative):.4f} dB")
        for f in (20, 1e3, 20e3, 50e3):
            z = output_impedance(f, scenario)
            print(f"  RCA output Z at {f:.1f} Hz: {abs(z):.3f} ohm, "
                  f"{np.angle(z, deg=True):+.3f} deg")
        gc, pc = margins(0.5, 0.5, scenario)
        for f in (1e3, gc[0][0], pc[0][0]):
            print(f"  determinant identity residual at {f:.1f} Hz: "
                  f"{determinant_residual(f, scenario=scenario):.3e}")

    for f in (1e3, 50e3):
        zin, gain = ecc99_port_model(f)
        print(f"ECC99 standalone at {f:.1f} Hz: Zin={abs(zin):.2f} ohm, "
              f"phase={np.angle(zin, deg=True):+.2f} deg, "
              f"grid-to-RCA gain={db(gain):+.5f} dB")
    print("No SPICE simulation, nonlinear system THD analysis, physical measurement or safety review.")


if __name__ == "__main__":
    main()
