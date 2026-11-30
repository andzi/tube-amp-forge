#!/usr/bin/env python3
"""Small-signal MNA AC and return-ratio screen for the D-026 ECC83S line stage.

This is a custom linearized nodal analysis, NOT LTspice/SPICE. It uses local
gm/gp derivatives of the project's third-party ECC83S Koren model at the
calculated D-026 Q points, manufacturer/model inter-electrode capacitances,
and explicitly stated lumped parasitic/source/load scenarios.

The MNA includes: three triodes; plate/cathode resistors; 1 MOhm grid returns;
0.47 uF input/interstage coupling; 220 uF output coupling; 30 kOhm + 22 uF
global feedback; 22 pF compensation capacitor across stage-2 grid/plate;
grid stoppers; source resistance; output-stage input resistance/capacitance;
and lumped node-to-ground stray capacitance.

It excludes distributed wiring, socket layout, heater coupling, transformer
and PSU impedances, tube production spread, ageing, nonlinear large-signal
behavior, grid current, capacitor ESR/ESL, and output-stage dynamic input
admittance. Results are screening estimates only.

Dependencies: Python 3, NumPy, SciPy.
"""
from math import exp, log1p, pi, sqrt
import numpy as np
from scipy.optimize import brentq

# Third-party Koren ECC83S parameters from simulation/models/JJ_Triodes_Koren.lib.
# The library is not supplied or endorsed by JJ Electronic.
ECC83 = dict(mu=98.32, ex=1.456, kg1=1722.8, kp=749.41,
             kvb=131.2, vct=0.50)

BPLUS = 250.0
RA = 68_000.0
RK_GAIN = 2_260.0
RK_FOLLOWER = 40_200.0
VG_FOLLOWER_DC = 80.0
R_FEEDBACK = 30_000.0
C_FEEDBACK = 22e-6
C_COMP_STAGE2 = 22e-12  # across stage-2 grid and plate
C_COUPLING = 0.47e-6
C_OUTPUT = 220e-6
R_GRID = 1e6
R_OUTPUT_LOAD = 100e3

C_GK = 1.6e-12
C_GA = 1.7e-12
C_AK = 0.5e-12

# Node order: g1, p1, k1, g2, p2, k2, g3, k3, output.
G1, P1, K1, G2, P2, K2, G3, K3, OUT = range(9)
N = 9


def triode_current(vpk, vgk):
    if vpk <= 0.0:
        return 0.0
    x = ECC83["kp"] * (
        1.0 / ECC83["mu"]
        + (vgk + ECC83["vct"]) / sqrt(ECC83["kvb"] + vpk * vpk)
    )
    softplus = max(x, 0.0) + log1p(exp(-abs(x)))
    e1 = (vpk / ECC83["kp"]) * softplus
    return 2.0 * max(e1, 0.0) ** ECC83["ex"] / ECC83["kg1"]


def derivatives(vpk, vgk, step=1e-4):
    gm = (triode_current(vpk, vgk+step)
          - triode_current(vpk, vgk-step)) / (2.0*step)
    gp = (triode_current(vpk+step, vgk)
          - triode_current(vpk-step, vgk)) / (2.0*step)
    return gm, gp


def gain_stage_q():
    ia = brentq(
        lambda i: triode_current(BPLUS-i*(RA+RK_GAIN), -i*RK_GAIN)-i,
        1e-10, 0.01
    )
    vk = ia*RK_GAIN
    vp = BPLUS-ia*RA
    return dict(ia=ia, vk=vk, vp=vp, vpk=vp-vk, vgk=-vk)


def follower_q():
    ia = brentq(
        lambda i: triode_current(BPLUS-i*RK_FOLLOWER,
                                 VG_FOLLOWER_DC-i*RK_FOLLOWER)-i,
        1e-10, 0.01
    )
    vk = ia*RK_FOLLOWER
    return dict(ia=ia, vk=vk, vpk=BPLUS-vk,
                vgk=VG_FOLLOWER_DC-vk)


Q_GAIN = gain_stage_q()
Q_FOLLOWER = follower_q()
GM_GAIN, GP_GAIN = derivatives(Q_GAIN["vpk"], Q_GAIN["vgk"])
GM_FOLLOWER, GP_FOLLOWER = derivatives(
    Q_FOLLOWER["vpk"], Q_FOLLOWER["vgk"]
)


def add_admittance(y_matrix, node_a, node_b, admittance):
    if node_a is not None:
        y_matrix[node_a, node_a] += admittance
    if node_b is not None:
        y_matrix[node_b, node_b] += admittance
    if node_a is not None and node_b is not None:
        y_matrix[node_a, node_b] -= admittance
        y_matrix[node_b, node_a] -= admittance


def add_resistor(y_matrix, node_a, node_b, resistance):
    add_admittance(y_matrix, node_a, node_b, 1.0/resistance)


def add_capacitor(y_matrix, node_a, node_b, capacitance, s):
    add_admittance(y_matrix, node_a, node_b, s*capacitance)


def add_series_rc(y_matrix, node_a, node_b, resistance, capacitance, s):
    impedance = resistance + 1.0/(s*capacitance)
    add_admittance(y_matrix, node_a, node_b, 1.0/impedance)


def add_triode(y_matrix, grid, plate, cathode, gm, gp, s):
    # Plate-to-cathode current: gm*(vg-vk) + gp*(vp-vk).
    if plate is not None:
        y_matrix[plate, grid] += gm
        y_matrix[plate, cathode] -= gm + gp
        y_matrix[plate, plate] += gp
    y_matrix[cathode, grid] -= gm
    y_matrix[cathode, cathode] += gm + gp
    if plate is not None:
        y_matrix[cathode, plate] -= gp

    add_capacitor(y_matrix, grid, cathode, C_GK, s)
    add_capacitor(y_matrix, grid, plate, C_GA, s)
    add_capacitor(y_matrix, plate, cathode, C_AK, s)


def build_base_matrix(frequency, scenario, output_load=R_OUTPUT_LOAD):
    """Build Y with the global feedback branch open; compensation remains."""
    s = 1j*2*pi*frequency
    y_matrix = np.zeros((N, N), dtype=complex)

    add_triode(y_matrix, G1, P1, K1, GM_GAIN, GP_GAIN, s)
    add_triode(y_matrix, G2, P2, K2, GM_GAIN, GP_GAIN, s)
    add_triode(y_matrix, G3, None, K3, GM_FOLLOWER, GP_FOLLOWER, s)

    add_resistor(y_matrix, P1, None, RA)
    add_resistor(y_matrix, K1, None, RK_GAIN)
    add_resistor(y_matrix, P2, None, RA)
    add_resistor(y_matrix, K2, None, RK_GAIN)
    add_resistor(y_matrix, K3, None, RK_FOLLOWER)

    for node in (G1, G2, G3):
        add_resistor(y_matrix, node, None, R_GRID)
    add_resistor(y_matrix, OUT, None, output_load)

    # Coupling capacitors with grid stoppers in series.
    rstop = scenario["grid_stopper"]
    add_series_rc(y_matrix, P1, G2, rstop, C_COUPLING, s)
    add_series_rc(y_matrix, P2, G3, rstop, C_COUPLING, s)
    add_capacitor(y_matrix, K3, OUT, C_OUTPUT, s)

    # Input source resistance + first-grid stopper + input coupling capacitor.
    add_series_rc(
        y_matrix, None, G1,
        scenario["source_resistance"] + rstop, C_COUPLING, s
    )

    # Output-stage input capacitance and lumped stray capacitance.
    add_capacitor(y_matrix, OUT, None, scenario["output_capacitance"], s)
    for node in (G1, P1, K1, G2, P2, K2, G3, K3):
        add_capacitor(y_matrix, node, None, scenario["node_stray"], s)

    # Miller compensation across stage-2 grid and plate.
    add_capacitor(y_matrix, G2, P2, C_COMP_STAGE2, s)
    return y_matrix


def feedback_admittance(frequency):
    s = 1j*2*pi*frequency
    return 1.0/(R_FEEDBACK + 1.0/(s*C_FEEDBACK))


def return_ratio(frequency, scenario):
    """Return ratio from the determinant lemma for the opened feedback branch."""
    y_open = build_base_matrix(frequency, scenario)
    a = np.zeros(N, dtype=complex)
    a[OUT] = 1.0
    a[K1] = -1.0
    response = np.linalg.solve(y_open, a)
    return feedback_admittance(frequency)*np.dot(a, response)


def find_margins(scenario):
    frequencies = np.logspace(0, 8, 5000)
    loop = np.array([return_ratio(f, scenario) for f in frequencies])
    magnitude_db = 20.0*np.log10(np.abs(loop))
    phase_deg = np.unwrap(np.angle(loop))*180.0/pi

    gain_crossings = []
    for i in np.where(np.diff(np.sign(magnitude_db)) != 0)[0]:
        x0, x1 = np.log10(frequencies[i:i+2])
        y0, y1 = magnitude_db[i:i+2]
        x = x0 + (0.0-y0)*(x1-x0)/(y1-y0)
        f_cross = 10.0**x
        phase = np.interp(x, np.log10(frequencies), phase_deg)
        gain_crossings.append((f_cross, phase, 180.0+phase))

    phase_crossings = []
    indices = np.where((phase_deg[:-1] > -180.0)
                       & (phase_deg[1:] <= -180.0))[0]
    for i in indices:
        x0, x1 = np.log10(frequencies[i:i+2])
        y0, y1 = phase_deg[i:i+2]
        x = x0 + (-180.0-y0)*(x1-x0)/(y1-y0)
        f_cross = 10.0**x
        t_cross = return_ratio(f_cross, scenario)
        phase_crossings.append(
            (f_cross, -20.0*np.log10(abs(t_cross)))
        )
    return gain_crossings, phase_crossings


def closed_solution(frequency, scenario):
    y_matrix = build_base_matrix(frequency, scenario)
    a = np.zeros(N, dtype=complex)
    a[OUT] = 1.0
    a[K1] = -1.0
    y_matrix += feedback_admittance(frequency)*np.outer(a, a)

    s = 1j*2*pi*frequency
    source_z = (scenario["source_resistance"]
                + scenario["grid_stopper"] + 1.0/(s*C_COUPLING))
    source_y = 1.0/source_z
    current = np.zeros(N, dtype=complex)
    current[G1] = source_y  # 1 V ideal source
    return np.linalg.solve(y_matrix, current)


def closed_gain_db(frequency, scenario):
    return 20.0*np.log10(abs(closed_solution(frequency, scenario)[OUT]))


def input_impedance(frequency, scenario):
    solution = closed_solution(frequency, scenario)
    s = 1j*2*pi*frequency
    source_z = (scenario["source_resistance"]
                + scenario["grid_stopper"] + 1.0/(s*C_COUPLING))
    input_current = (1.0-solution[G1])/source_z
    # Remove the external source resistance; retain grid stopper/coupling cap.
    z_input = 1.0/input_current - scenario["source_resistance"]
    y_input = 1.0/z_input
    c_equivalent = y_input.imag/(2*pi*frequency)
    return z_input, c_equivalent


def output_impedance(frequency, scenario):
    y_matrix = build_base_matrix(frequency, scenario, output_load=1e15)
    a = np.zeros(N, dtype=complex)
    a[OUT] = 1.0
    a[K1] = -1.0
    y_matrix += feedback_admittance(frequency)*np.outer(a, a)
    current = np.zeros(N, dtype=complex)
    current[OUT] = 1.0  # 1 A test current, input source is AC-grounded.
    solution = np.linalg.solve(y_matrix, current)
    return solution[OUT]


def determinant_crosscheck(frequency, scenario):
    y_open = build_base_matrix(frequency, scenario)
    y_closed = y_open.copy()
    a = np.zeros(N, dtype=complex)
    a[OUT] = 1.0
    a[K1] = -1.0
    y_closed += feedback_admittance(frequency)*np.outer(a, a)
    t = return_ratio(frequency, scenario)
    ratio = np.linalg.det(y_closed)/np.linalg.det(y_open)
    return abs(ratio-(1.0+t))


def main():
    scenarios = {
        "nominal": dict(source_resistance=1e3, grid_stopper=1e3,
                        node_stray=5e-12, output_capacitance=10e-12),
        "stress": dict(source_resistance=5e3, grid_stopper=4.7e3,
                       node_stray=15e-12, output_capacitance=50e-12),
    }
    print("D-026 ECC83S LINE STAGE — SMALL-SIGNAL MNA SCREEN (NOT SPICE)")
    print(f"Gain-stage Q: Ia={Q_GAIN['ia']*1e3:.6f} mA, "
          f"Vgk={Q_GAIN['vgk']:.6f} V, Vpk={Q_GAIN['vpk']:.6f} V")
    print(f"Gain-stage gm={GM_GAIN*1e3:.6f} mS, "
          f"rp={1/GP_GAIN/1e3:.3f} kOhm")
    print(f"Follower Q: Ia={Q_FOLLOWER['ia']*1e3:.6f} mA, "
          f"Vgk={Q_FOLLOWER['vgk']:.6f} V, "
          f"Vpk={Q_FOLLOWER['vpk']:.6f} V")
    print(f"Follower gm={GM_FOLLOWER*1e3:.6f} mS, "
          f"rp={1/GP_FOLLOWER/1e3:.3f} kOhm")
    print(f"Compensation: {C_COMP_STAGE2*1e12:.1f} pF across stage-2 grid/plate")

    response_frequencies = (10.0, 20.0, 1e3, 10e3, 20e3, 50e3)
    for name, scenario in scenarios.items():
        gain_1k = closed_gain_db(1e3, scenario)
        relative = [
            closed_gain_db(f, scenario)-gain_1k
            for f in response_frequencies
        ]
        gc, pc = find_margins(scenario)
        print(f"\n{name.upper()} scenario: {scenario}")
        print(f"  1 kHz gain into 100 kOhm: {gain_1k:.4f} dB")
        print("  response relative to 1 kHz at "
              + ", ".join(f"{f:g} Hz" for f in response_frequencies)
              + ": " + ", ".join(f"{v:+.4f} dB" for v in relative))
        for f in (1e3, 50e3):
            zin, ceq = input_impedance(f, scenario)
            print(f"  input at {f:g} Hz: |Z|={abs(zin):.1f} Ohm, "
                  f"phase={np.angle(zin, deg=True):.2f} deg, "
                  f"Ceq={ceq*1e12:.3f} pF")
        for f in (20.0, 1e3, 50e3):
            zout = output_impedance(f, scenario)
            print(f"  unloaded output impedance at {f:g} Hz: "
                  f"{abs(zout):.2f} Ohm, "
                  f"phase={np.angle(zout, deg=True):.2f} deg")
        print(f"  gain crossover(s): {gc}")
        print(f"  phase crossover(s) / gain margin: {pc}")
        for f in (1e3, 115.5e3, 593.2e3):
            print(f"  determinant identity residual at {f:g} Hz: "
                  f"{determinant_crosscheck(f, scenario):.3e}")

    print("\nNo SPICE simulation, nonlinear transient, physical measurement, "
          "or safety review is performed.")


if __name__ == "__main__":
    main()
