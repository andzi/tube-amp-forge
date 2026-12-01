#!/usr/bin/env python3
"""Output-node capacitance limit for the matched 50 kOhm T-pad."""
import math

R_TH_OHM = 25_000.0
F_MAX_HZ = 20_000.0
LOSSES_DB = (0.1, 0.25, 0.5)
TEST_CAP_PF = (20.0, 30.0, 35.9, 50.0, 100.0)


def c_limit(loss_db):
    x = math.sqrt(10.0 ** (loss_db / 10.0) - 1.0)
    return x / (2.0 * math.pi * F_MAX_HZ * R_TH_OHM)


def loss_db(cap_pf):
    x = 2.0 * math.pi * F_MAX_HZ * R_TH_OHM * cap_pf * 1e-12
    return 10.0 * math.log10(1.0 + x*x)


def main():
    print(f"Rth={R_TH_OHM:.0f} ohm, f={F_MAX_HZ:.0f} Hz")
    for limit in LOSSES_DB:
        print(f"C limit for {limit:.2f} dB: {c_limit(limit)*1e12:.3f} pF")
    for cap in TEST_CAP_PF:
        print(f"{cap:.1f} pF -> {loss_db(cap):.6f} dB")
    print("Assumes ideal matched T sections, 50 kohm source and load,")
    print("and lumped shunt capacitance at the output node.")


if __name__ == "__main__":
    main()
