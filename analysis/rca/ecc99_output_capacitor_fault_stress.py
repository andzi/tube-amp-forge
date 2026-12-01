#!/usr/bin/env python3
"""ECC99 independent-branch cathode resistor fault and output-capacitor stress.

First-order fault-envelope arithmetic only; not a fuse, component, or safety design.
"""
BPLUS_NOM = 250.0
BPLUS_STRESS = 262.5
RK_NOM = 5600.0
RK_MIN = 5544.0
COUT = 470e-6
VK_NORMAL = 100.3225161628


def main():
    for label, bplus, rk in (
        ("Nominal", BPLUS_NOM, RK_NOM),
        ("B+ +5%, Rk -1% stress", BPLUS_STRESS, RK_MIN),
    ):
        current = bplus / rk
        resistor_power = bplus**2 / rk
        capacitor_energy = 0.5 * COUT * bplus**2
        print(f"{label}:")
        print(f"  plate-cathode-short branch current = {current*1e3:.4f} mA")
        print(f"  cathode resistor dissipation = {resistor_power:.4f} W")
        print(f"  470 uF coupling-capacitor voltage = {bplus:.3f} V")
        print(f"  stored capacitor energy = {capacitor_energy:.4f} J")
    normal_energy = 0.5 * COUT * VK_NORMAL**2
    print(f"Normal 470 uF capacitor energy at {VK_NORMAL:.3f} V = {normal_energy:.4f} J")
    print("Assumptions: plate-cathode short ties cathode node to B+; cathode resistor")
    print("is the only DC return; coupling capacitor remains intact and blocks DC.")
    print("B+ stress is only the provisional +5% envelope; actual PSU high-line/no-load")
    print("voltage and transients are unknown. No component rating or fuse is selected.")


if __name__ == "__main__":
    main()
