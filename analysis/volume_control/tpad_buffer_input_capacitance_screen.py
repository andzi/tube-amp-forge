#!/usr/bin/env python3
"""G3 E88CC volume-buffer input-capacitance / T-pad interface screen.

Analytical first-order calculation only; not SPICE or measurement.
"""
from math import log10, pi, sqrt

# Candidate values transcribed from project engineering records.
GM_S = 11.143e-3
RP_OHM = 3.13e3
RK_OHM = 6.8e3
CGK_F = 3.1e-12
CGA_F = 1.4e-12
RTH_NOM_OHM = 25.000e3
RTH_SOURCE_STRESS_OHM = 25.53816e3
FREQUENCIES_HZ = (20e3, 50e3)
LOSS_ALLOCATIONS_DB = (0.10, 0.25, 0.50)


def cathode_follower_gain(gm_s: float, rp_ohm: float, rk_ohm: float) -> float:
    return gm_s * rk_ohm / (1.0 + gm_s * rk_ohm + rk_ohm / rp_ohm)


def input_capacitance_f(cgk_f: float, cga_f: float, av: float) -> float:
    return cgk_f + cga_f * (1.0 - av)


def shunt_cap_loss_db(f_hz: float, rth_ohm: float, capacitance_f: float) -> float:
    return 10.0 * log10(1.0 + (2.0 * pi * f_hz * rth_ohm * capacitance_f) ** 2)


def maximum_capacitance_f(f_hz: float, rth_ohm: float, loss_db: float) -> float:
    return sqrt(10.0 ** (loss_db / 10.0) - 1.0) / (2.0 * pi * f_hz * rth_ohm)


def main() -> None:
    av = cathode_follower_gain(GM_S, RP_OHM, RK_OHM)
    cin = input_capacitance_f(CGK_F, CGA_F, av)
    conservative_min = CGK_F
    conservative_max = CGK_F + CGA_F

    print(f"Cathode-follower gain estimate: {av:.9f}")
    print(f"Input capacitance estimate: {cin * 1e12:.6f} pF")
    print(f"Interelectrode-only bound: {conservative_min * 1e12:.3f}–"
          f"{conservative_max * 1e12:.3f} pF")

    for rth_name, rth in (
        ("nominal", RTH_NOM_OHM),
        ("source-impedance sensitivity", RTH_SOURCE_STRESS_OHM),
    ):
        print(f"\nRth {rth_name}: {rth:.3f} ohm")
        for f_hz in FREQUENCIES_HZ:
            print(f"  {f_hz / 1e3:.0f} kHz:")
            for allocation in LOSS_ALLOCATIONS_DB:
                cmax = maximum_capacitance_f(f_hz, rth, allocation)
                print(f"    Cmax at {allocation:.2f} dB: {cmax * 1e12:.4f} pF")
            print(f"    loss from Cin estimate: "
                  f"{shunt_cap_loss_db(f_hz, rth, cin):.6f} dB")
            print(f"    loss from conservative 4.5 pF: "
                  f"{shunt_cap_loss_db(f_hz, rth, conservative_max):.6f} dB")

    c_budget = maximum_capacitance_f(50e3, RTH_NOM_OHM, 0.10)
    c_budget_stress = maximum_capacitance_f(
        50e3, RTH_SOURCE_STRESS_OHM, 0.10
    )
    print(f"\nOther-parasitic allowance at 50 kHz / 0.10 dB:")
    print(f"  nominal: {(c_budget - cin) * 1e12:.4f} pF")
    print(f"  source-impedance sensitivity: "
          f"{(c_budget_stress - cin) * 1e12:.4f} pF")


if __name__ == "__main__":
    main()
