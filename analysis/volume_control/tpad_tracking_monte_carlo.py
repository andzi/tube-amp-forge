#!/usr/bin/env python3
"""Monte Carlo tolerance study for a 50 kOhm binary T-pad volume ladder.

Model:
- Seven matched T-pad sections with nominal attenuations 0.5, 1, 2, 4, 8, 16, 32 dB.
- Each pad has two series resistors and one shunt resistor.
- The source termination and output load are each nominally 50 kOhm.
- Each resistor, source termination and load termination is independently
  uniform-distributed over +/-0.1%.
- Every one of the 128 relay codes is evaluated.
- 200,000 trials, NumPy RNG seed 42.

Omitted: external source output impedance, relay contact resistance and
parasitics, wiring capacitance, temperature coefficients, resistor ageing,
tube-buffer input impedance variation, layout leakage and physical effects.
This is a resistor-tolerance calculation, not an SPICE simulation.
"""

import numpy as np

Z0 = 50_000.0
STEPS_DB = np.array([0.5, 1.0, 2.0, 4.0, 8.0, 16.0, 32.0])
TOLERANCE = 0.001
TRIALS = 200_000
SEED = 42


def nominal_values(z0=Z0):
    """Return ideal equal-arm T-pad series and shunt resistor values."""
    k = 10.0 ** (-STEPS_DB / 20.0)
    rs = z0 * (1.0 - k) / (1.0 + k)
    rp = 2.0 * z0 * k / (1.0 - k * k)
    return rs, rp


def channel_code_gains(rng):
    """Return linear gain for all 128 codes and all Monte Carlo trials."""
    rs, rp = nominal_values()
    rsrc = Z0 * (1.0 + rng.uniform(-TOLERANCE, TOLERANCE, TRIALS))
    rload = Z0 * (1.0 + rng.uniform(-TOLERANCE, TOLERANCE, TRIALS))

    rs1 = rs[:, None] * (
        1.0 + rng.uniform(-TOLERANCE, TOLERANCE, (7, TRIALS))
    )
    rs2 = rs[:, None] * (
        1.0 + rng.uniform(-TOLERANCE, TOLERANCE, (7, TRIALS))
    )
    rsh = rp[:, None] * (
        1.0 + rng.uniform(-TOLERANCE, TOLERANCE, (7, TRIALS))
    )

    # ABCD matrix for each T section: series Rs1, shunt Rsh, series Rs2.
    a_pad = 1.0 + rs1 / rsh
    b_pad = rs1 + rs2 + rs1 * rs2 / rsh
    c_pad = 1.0 / rsh
    d_pad = 1.0 + rs2 / rsh

    gains = np.empty((128, TRIALS), dtype=np.float64)
    for code in range(128):
        a = np.ones(TRIALS)
        b = np.zeros(TRIALS)
        c = np.zeros(TRIALS)
        d = np.ones(TRIALS)

        for bit in range(7):
            if (code >> bit) & 1:
                a_new = a * a_pad[bit] + b * c_pad[bit]
                b_new = a * b_pad[bit] + b * d_pad[bit]
                c_new = c * a_pad[bit] + d * c_pad[bit]
                d_new = c * b_pad[bit] + d * d_pad[bit]
                a, b, c, d = a_new, b_new, c_new, d_new

        # Thevenin source with Rsrc, cascaded two-port, and Rload termination.
        gains[code] = rload / (
            a * rload + b + rsrc * (c * rload + d)
        )
    return gains


def main():
    rs, rp = nominal_values()
    print("Z0 =", Z0, "ohm")
    print("Step(dB)  Rs(each, ohm)  Rp(ohm)")
    for step, series, shunt in zip(STEPS_DB, rs, rp):
        print(f"{step:7.1f}  {series:13.3f}  {shunt:10.3f}")

    rng = np.random.default_rng(SEED)
    left_db = 20.0 * np.log10(channel_code_gains(rng))
    right_db = 20.0 * np.log10(channel_code_gains(rng))
    # Worst absolute channel-tracking error across all 128 states per trial.
    worst_by_trial = np.max(np.abs(left_db - right_db), axis=0)
    p = np.percentile(worst_by_trial, [50, 95, 99, 99.9, 100])
    print("Trials =", TRIALS, "seed =", SEED)
    print("Worst channel difference across all 128 codes (dB):")
    print("median, 95%, 99%, 99.9%, max =", p)


if __name__ == "__main__":
    main()
