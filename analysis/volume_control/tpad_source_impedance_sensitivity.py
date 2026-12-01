#!/usr/bin/env python3
"""Source-impedance sensitivity of the proposed 50 kOhm binary T-pad."""
import math
import numpy as np

K_B = 1.380649e-23
T_K = 290.0
Z0 = 50_000.0
FIXED_SERIES = 50_000.0
LOAD = 50_000.0
BANDWIDTH_HZ = 20_000.0 - 20.0
PAD_DB = (0.5, 1.0, 2.0, 4.0, 8.0, 16.0, 32.0)


def make_sections():
    out = []
    for db in PAD_DB:
        k = 10.0 ** (-db / 20.0)
        out.append((Z0 * (1-k)/(1+k), 2*Z0*k/(1-k*k)))
    return tuple(out)


SECTIONS = make_sections()


def build_network(code, source_r, inject_current=False):
    parent = list(range(8))

    def find(n):
        while parent[n] != n:
            parent[n] = parent[parent[n]]
            n = parent[n]
        return n

    def union(a, b):
        ra, rb = find(a), find(b)
        if ra != rb:
            parent[rb] = ra

    active = [i for i in range(7) if code & (1 << i)]
    for i in range(7):
        if i not in active:
            union(i, i + 1)

    roots = sorted({find(i) for i in range(8)})
    index = {root: j for j, root in enumerate(roots)}
    midpoint = {i: len(roots) + j for j, i in enumerate(active)}
    size = len(roots) + len(active)
    G = np.zeros((size, size), dtype=float)
    b = np.zeros(size, dtype=float)

    def resistor(a, c, resistance):
        g = 1.0 / resistance
        G[a, a] += g
        if c is not None:
            G[c, c] += g
            G[a, c] -= g
            G[c, a] -= g

    input_node = index[find(0)]
    output_node = index[find(7)]
    if inject_current:
        resistor(input_node, None, source_r)
        b[output_node] = 1.0
    else:
        g = 1.0 / source_r
        G[input_node, input_node] += g
        b[input_node] += g  # 1 V Thevenin source
    resistor(output_node, None, LOAD)

    for i, (rs, rp) in enumerate(SECTIONS):
        if i in midpoint:
            m = midpoint[i]
            resistor(index[find(i)], m, rs)
            resistor(m, index[find(i + 1)], rs)
            resistor(m, None, rp)

    voltage = np.linalg.solve(G, b)
    return float(voltage[output_node])


def main():
    print("External source R | max-volume insertion | Rth range | output noise range")
    for external_r in (0.0, 100.0, 600.0, 2200.0):
        source_r = FIXED_SERIES + external_r
        gains = [build_network(c, source_r) for c in range(128)]
        rths = [build_network(c, source_r, inject_current=True)
                for c in range(128)]
        max_volume_db = 20.0 * math.log10(LOAD / (source_r + LOAD))
        nmin = math.sqrt(4*K_B*T_K*min(rths))*math.sqrt(BANDWIDTH_HZ)
        nmax = math.sqrt(4*K_B*T_K*max(rths))*math.sqrt(BANDWIDTH_HZ)
        # Each code's gain relative to code 0 must match the nominal binary law.
        nominal = [20.0*math.log10(g/gains[0]) for g in gains]
        target = [-sum(PAD_DB[i] for i in range(7) if c & (1 << i))
                  for c in range(128)]
        max_law_error = max(abs(a-b) for a, b in zip(nominal, target))
        print(f"{external_r:7.0f} ohm | {max_volume_db: .6f} dB | "
              f"{min(rths):.3f}..{max(rths):.3f} ohm | "
              f"{nmin*1e6:.6f}..{nmax*1e6:.6f} uV RMS | "
              f"max code-law error {max_law_error:.3e} dB")

    mismatch_db = 20.0 * math.log10(
        (FIXED_SERIES + LOAD + 2200.0) / (FIXED_SERIES + LOAD))
    print(f"0 vs 2.2 kohm inter-channel source-R mismatch: {mismatch_db:.6f} dB")


if __name__ == "__main__":
    main()
