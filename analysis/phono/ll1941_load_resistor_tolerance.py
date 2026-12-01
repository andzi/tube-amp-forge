#!/usr/bin/env python3
"""Worst-case resistor-tolerance screen for LL1941 PH-003 load networks.

Only the external secondary-load resistors are varied. Transformer DCR,
cartridge impedance, contact resistance and temperature are held nominal;
their tolerances are unknown and excluded.
"""
from math import inf

SECONDARY_DCR_OHM = 210.0
TARGET_LOADS = (40, 100, 500)
TOLERANCES = (0.01, 0.05)
NETWORKS = {
    16: {"primary_dcr_ohm": 1.6,
         40: (12.1e3, 47e3), 100: (53.6e3, 47e3), 500: (127e3,)},
    32: {"primary_dcr_ohm": 0.4,
         40: (287e3, 47e3), 100: (102e3,), 500: (511e3,)},
}


def parallel(values):
    return 1.0 / sum(1.0 / value for value in values)


def reflected_load(ratio, network, tolerance):
    secondary = parallel([r * (1.0 + tolerance) for r in network])
    return NETWORKS[ratio]["primary_dcr_ohm"] + (
        secondary + SECONDARY_DCR_OHM
    ) / ratio**2


def main():
    for ratio, config in NETWORKS.items():
        print(f"LL1941 1:{ratio}")
        for target in TARGET_LOADS:
            network = config[target]
            nominal = reflected_load(ratio, network, 0.0)
            print(f"  {target} ohm target; network={network}")
            for tolerance in TOLERANCES:
                low = reflected_load(ratio, network, -tolerance)
                high = reflected_load(ratio, network, tolerance)
                print(
                    f"    resistor tolerance +/-{tolerance*100:.0f}%: "
                    f"{low:.3f} to {high:.3f} ohm "
                    f"({(low/nominal-1)*100:+.3f}% / "
                    f"{(high/nominal-1)*100:+.3f}%)"
                )


if __name__ == "__main__":
    main()
