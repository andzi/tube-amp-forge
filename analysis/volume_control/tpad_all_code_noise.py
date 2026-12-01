#!/usr/bin/env python3
"""All-code thermal-noise check for the proposed 50 kOhm binary T-pad.

Model: seven ideal matched T sections (0.5, 1, 2, 4, 8, 16, 32 dB),
each independently inserted/bypassed; 50 kOhm Thevenin source resistance
and 50 kOhm output termination; all resistors at 290 K. Relay contacts are
ideal. The output Thevenin resistance is found by a 1 A nodal test source
with the input signal source shorted. Noise follows the passive-network
equilibrium relation e_n^2 = 4 k T R_th.
"""
import math
import numpy as np

K_B = 1.380649e-23
TEMPERATURE_K = 290.0
Z0_OHM = 50_000.0
SOURCE_R_OHM = 50_000.0
LOAD_R_OHM = 50_000.0
BAND_LOW_HZ = 20.0
BAND_HIGH_HZ = 20_000.0
PAD_DB = (0.5, 1.0, 2.0, 4.0, 8.0, 16.0, 32.0)


def pad_values(db):
    k = 10.0 ** (-db / 20.0)
    rs = Z0_OHM * (1.0 - k) / (1.0 + k)
    rp = 2.0 * Z0_OHM * k / (1.0 - k * k)
    return rs, rp


SECTIONS = tuple(pad_values(db) for db in PAD_DB)


def output_thevenin_resistance(code):
    # Contract boundary nodes joined by bypassed sections.
    parent = list(range(8))

    def find(node):
        while parent[node] != node:
            parent[node] = parent[parent[node]]
            node = parent[node]
        return node

    def union(a, b):
        ra, rb = find(a), find(b)
        if ra != rb:
            parent[rb] = ra

    active = [i for i in range(7) if code & (1 << i)]
    for i in range(7):
        if i not in active:
            union(i, i + 1)

    roots = sorted({find(i) for i in range(8)})
    index = {root: i for i, root in enumerate(roots)}
    midpoint = {section: len(roots) + j
                for j, section in enumerate(active)}
    size = len(roots) + len(active)
    conductance = np.zeros((size, size), dtype=float)

    def add_resistor(a, b, resistance):
        g = 1.0 / resistance
        conductance[a, a] += g
        if b is not None:
            conductance[b, b] += g
            conductance[a, b] -= g
            conductance[b, a] -= g

    add_resistor(index[find(0)], None, SOURCE_R_OHM)
    add_resistor(index[find(7)], None, LOAD_R_OHM)

    for i, (rs, rp) in enumerate(SECTIONS):
        if i in midpoint:
            m = midpoint[i]
            add_resistor(index[find(i)], m, rs)
            add_resistor(m, index[find(i + 1)], rs)
            add_resistor(m, None, rp)

    # 1 A test current at the output gives R_th = V_out / 1 A.
    current = np.zeros(size, dtype=float)
    output_node = index[find(7)]
    current[output_node] = 1.0
    voltage = np.linalg.solve(conductance, current)
    return float(voltage[output_node])


def main():
    results = [output_thevenin_resistance(code) for code in range(128)]
    r_min, r_max = min(results), max(results)
    r_expected = SOURCE_R_OHM / 2.0  # exact matched-network result
    assert max(abs(r - r_expected) for r in results) < 1e-6

    density = math.sqrt(4.0 * K_B * TEMPERATURE_K * r_expected)
    integrated = density * math.sqrt(BAND_HIGH_HZ - BAND_LOW_HZ)
    print(f"Codes evaluated: {len(results)}")
    print(f"Attenuation range: 0 to {sum(PAD_DB):.1f} dB in 0.5 dB steps")
    print(f"R_th min/max: {r_min:.9f} / {r_max:.9f} ohm")
    print(f"Analytical R_th: {r_expected:.9f} ohm")
    print(f"Output noise density: {density * 1e9:.6f} nV/sqrt(Hz)")
    print(f"Integrated noise, 20 Hz-20 kHz: {integrated * 1e6:.6f} uV RMS")
    print("Scope: ideal relays, exact matched values, all resistors at 290 K.")


if __name__ == "__main__":
    main()
