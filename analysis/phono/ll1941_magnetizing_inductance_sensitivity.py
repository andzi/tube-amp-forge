#!/usr/bin/env python3
"""First-order LL1941 1:16 magnetizing-inductance sensitivity.

Uses only the manufacturer's 1:16 open-secondary frequency-response condition
as a lower-bound exercise. It does NOT model or predict the loaded LL1941
response and must not be extrapolated to the 1:32 connection.

Run from repository root:
    python analysis/phono/ll1941_magnetizing_inductance_sensitivity.py
"""
from math import log10, pi, sqrt

F_TEST_HZ = 10.0
TEST_SOURCE_OHM = 10.0
PRIMARY_DCR_16_OHM = 1.6
SECONDARY_DCR_OHM = 210.0
RATIO = 16.0
SPEC_LIMIT_DB = -1.0
F_AUDIO_HZ = (20.0, 50.0, 100.0)
LM_SCENARIOS_H = (0.313, 0.363, 0.5, 1.0, 2.0)

CARTRIDGES = {
    "DL-103": 40.0,
    "Quintet Red": 7.0,
}


def parallel(a, b):
    return 1.0 / (1.0 / a + 1.0 / b)


LOADS = (
    ("fixed 47 kOhm", 47e3),
    ("40 ohm cartridge target", parallel(47e3, 12.1e3)),
    ("100 ohm cartridge target", parallel(47e3, 53.6e3)),
    ("500 ohm cartridge target", 127e3),
)


def fc_for_source(r_source_ohm, lm_h):
    return r_source_ohm / (2.0 * pi * lm_h)


def attenuation_db(f_hz, fc_hz):
    return 20.0 * log10(f_hz / sqrt(f_hz * f_hz + fc_hz * fc_hz))


def main():
    h_min = 10.0 ** (SPEC_LIMIT_DB / 20.0)
    fc_limit = F_TEST_HZ * sqrt(1.0 / (h_min * h_min) - 1.0)
    lm_if_10ohm_includes_primary_dcr = TEST_SOURCE_OHM / (2.0 * pi * fc_limit)
    lm_if_10ohm_external = (
        (TEST_SOURCE_OHM + PRIMARY_DCR_16_OHM) / (2.0 * pi * fc_limit)
    )

    print("LL1941 serial 1:16 first-order magnetizing-inductance sensitivity")
    print("Manufacturer condition: 10 Hz-100 kHz +/-1 dB, 10 ohm source, secondaries open")
    print(f"-1 dB corner at 10 Hz: fc <= {fc_limit:.4f} Hz")
    print(f"Lm lower bound if 10 ohm includes primary DCR: "
          f"{lm_if_10ohm_includes_primary_dcr:.4f} H")
    print(f"Lm lower bound if 10 ohm is external to 1.6 ohm primary DCR: "
          f"{lm_if_10ohm_external:.4f} H")
    print("These are simple-model bounds, not measured LL1941 inductance.")
    print("No corresponding 1:32 frequency-response condition is specified; do not extrapolate.")

    for cartridge, r_cart in CARTRIDGES.items():
        print(f"\nCartridge: {cartridge}; source resistance={r_cart:.2f} ohm")
        for load_name, r_load in LOADS:
            r_load_ref = (r_load + SECONDARY_DCR_OHM) / (RATIO * RATIO)
            r_source = r_cart + PRIMARY_DCR_16_OHM
            r_eq = parallel(r_source, r_load_ref)
            lm_req_20hz = r_eq / (
                2.0 * pi * (20.0 * sqrt(1.0 / (10.0 ** (SPEC_LIMIT_DB / 20.0))**2 - 1.0))
            )
            print(f"  {load_name}: Rload_ref={r_load_ref:.3f} ohm, "
                  f"Req={r_eq:.3f} ohm, Lm for <=1 dB at 20 Hz={lm_req_20hz:.4f} H")
            for lm_h in LM_SCENARIOS_H:
                fc = fc_for_source(r_eq, lm_h)
                at = ", ".join(
                    f"{f:.0f}Hz {attenuation_db(f, fc):.3f}dB"
                    for f in F_AUDIO_HZ
                )
                print(f"    Lm={lm_h:.3f} H: fc={fc:.3f} Hz; {at}")


if __name__ == "__main__":
    main()
