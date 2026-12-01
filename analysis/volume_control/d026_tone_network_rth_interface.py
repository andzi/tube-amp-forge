#!/usr/bin/env python3
"""D-026 input-load / passive tone-network output-resistance interface screen.

Models the D-026 input as 1 Mohm in parallel with its equivalent capacitance.
The capacitance values are MNA-derived screening equivalents, not a full
frequency-dependent input-admittance model. Tone-network output impedance is
approximated as a pure resistance; this is an interface bound, not a design.
"""
from math import pi, sqrt, log10, hypot

R_LOAD_OHM = 1_000_000.0
F_HZ = 50_000.0
CASES = {
    "D-026 nominal": 8.323e-12,
    "D-026 stress": 18.661e-12,
    "historical D-023 stress reference": 35.9e-12,
}
ALLOCATIONS_DB = (0.10, 0.25, 0.50)


def z_parallel_rc(f_hz, resistance_ohm, capacitance_f):
    w = 2.0 * pi * f_hz
    return 1.0 / (1.0 / resistance_ohm + 1j * w * capacitance_f)


def divider_loss_db(f_hz, rth_ohm, resistance_ohm, capacitance_f):
    z_load = z_parallel_rc(f_hz, resistance_ohm, capacitance_f)
    return 20.0 * log10(abs(z_load / (rth_ohm + z_load)))


def max_rth_for_loss(f_hz, resistance_ohm, capacitance_f, loss_db):
    """Solve |Zload/(Rth+Zload)| >= 10^(-loss/20) analytically."""
    z = z_parallel_rc(f_hz, resistance_ohm, capacitance_f)
    target = 10.0 ** (-loss_db / 20.0)
    radicand = abs(z) ** 2 / target ** 2 - z.imag ** 2
    return sqrt(radicand) - z.real


def main():
    print("50 kHz D-026 input-load / tone-network Rth screening")
    print("Assumed load: 1 Mohm || C; tone-network output impedance: pure R")
    for label, capacitance in CASES.items():
        print(f"\n{label}: C_eq={capacitance*1e12:.3f} pF")
        for allocation in ALLOCATIONS_DB:
            rmax = max_rth_for_loss(
                F_HZ, R_LOAD_OHM, capacitance, allocation
            )
            print(f"  {allocation:.2f} dB loading allocation: "
                  f"Rth_max={rmax/1e3:.3f} kOhm")
        for rth in (1e3, 5e3, 10e3, 15e3, 24e3):
            loss = divider_loss_db(F_HZ, rth, R_LOAD_OHM, capacitance)
            print(f"  Rth={rth/1e3:5.1f} kOhm -> {loss:.4f} dB")

    # C -> 0 limiting check: purely resistive 1 Mohm load.
    expected = R_LOAD_OHM * (10.0 ** (0.10 / 20.0) - 1.0)
    actual = max_rth_for_loss(F_HZ, R_LOAD_OHM, 0.0, 0.10)
    print(f"\nC=0 limiting check at 0.10 dB: "
          f"calculated={actual:.6f} ohm, closed-form={expected:.6f} ohm")


if __name__ == "__main__":
    main()
