#!/usr/bin/env python3
"""Analytical AC check for the Tube Amp Forge candidate passive RIAA network.

This is a linear small-signal network calculation, not LTspice and not a
physical measurement. It models the preceding ECC83S stage as a Thevenin
source and the following ECC83S grid as a resistive/capacitive load.

Candidate assumptions:
- Source resistance: 38.5 kOhm (100 kOhm plate resistor || 62.5 kOhm
  typical ECC83S plate resistance).
- Source-node capacitance: 5 pF (engineering assumption; must be refined).
- Input coupling capacitor: 22 uF.
- RIAA N1 network: R1=32.4 kOhm, R2=5.36 kOhm,
  C1=44.2 nF, C2=15 nF.
- Output coupling capacitor: 2.2 uF.
- Following grid: 1 MOhm || 100 pF (100 pF is a conservative input-capacitance
  allowance, including Miller and wiring capacitance).

The ideal reference is the three-time-constant RIAA playback transfer:
(1+s*318 us)/((1+s*3180 us)*(1+s*75 us)), normalized at 1 kHz.
"""

import cmath
import math

R_SOURCE = 38_500.0
C_SOURCE = 5e-12
C_INPUT_COUPLING = 22e-6
R1 = 32_400.0
R2 = 5_360.0
C1 = 44.2e-9
C2 = 15e-9
C_OUTPUT_COUPLING = 2.2e-6
R_GRID = 1_000_000.0
C_GRID = 100e-12
RIAA_T1 = 3180e-6
RIAA_T2 = 318e-6
RIAA_T3 = 75e-6
F_MIN = 10.0
F_MAX = 50_000.0
POINTS = 4001


def parallel(a, b):
    return 1.0 / (1.0 / a + 1.0 / b)


def network_transfer(frequency):
    """Complex transfer from ideal source to second-stage grid."""
    s = 1j * 2.0 * math.pi * frequency
    zc1 = 1.0 / (s * C1)
    zc2 = 1.0 / (s * C2)
    z_branch = parallel(R2, zc2) + zc1

    z_grid = parallel(R_GRID, 1.0 / (s * C_GRID))
    z_output_cap = 1.0 / (s * C_OUTPUT_COUPLING)
    z_load = z_output_cap + z_grid
    z_parallel = parallel(z_branch, z_load)

    z_source = parallel(R_SOURCE, 1.0 / (s * C_SOURCE))
    z_input_cap = 1.0 / (s * C_INPUT_COUPLING)
    v_network = z_parallel / (z_source + z_input_cap + R1 + z_parallel)
    return v_network * z_grid / (z_output_cap + z_grid)


def ideal_riaa(frequency):
    s = 1j * 2.0 * math.pi * frequency
    return (1.0 + s * RIAA_T2) / (
        (1.0 + s * RIAA_T1) * (1.0 + s * RIAA_T3)
    )


def db(value):
    return 20.0 * math.log10(abs(value))


def main():
    log_span = math.log10(F_MAX / F_MIN)
    frequencies = [
        F_MIN * (10.0 ** (log_span * i / (POINTS - 1)))
        for i in range(POINTS)
    ]
    ratio_db = [db(network_transfer(f) / ideal_riaa(f)) for f in frequencies]
    ref_index = min(range(POINTS), key=lambda i: abs(frequencies[i] - 1000.0))
    reference = ratio_db[ref_index]
    error_db = [value - reference for value in ratio_db]

    worst_index = max(range(POINTS), key=lambda i: abs(error_db[i]))
    insertion_loss_1k = db(network_transfer(1000.0))

    print("Tube Amp Forge — candidate passive RIAA analytical AC check")
    print(f"1 kHz insertion loss: {insertion_loss_1k:.4f} dB")
    print(
        "Maximum absolute normalized RIAA error "
        f"({F_MIN:g} Hz to {F_MAX:g} Hz): "
        f"{abs(error_db[worst_index]):.4f} dB at "
        f"{frequencies[worst_index]:.1f} Hz"
    )
    print("Frequency (Hz)  Error (dB)")
    for f in (10, 20, 50, 100, 1000, 10000, 20000, 50000):
        i = min(range(POINTS), key=lambda j: abs(frequencies[j] - f))
        print(f"{f:14.0f}  {error_db[i]: .4f}")

    print("\nModel limitations:")
    print("- Tube gain, nonlinear distortion, noise and operating-point variation are not modeled.")
    print("- Source impedance/capacitance and grid load are assumptions, not measured values.")
    print("- Component tolerances, temperature coefficients and parasitics are not swept.")
    print("- The result is not an LTspice run or a hardware measurement.")


if __name__ == "__main__":
    main()
