#!/usr/bin/env python3
"""Add maximum-volume T-pad and E88CC buffer noise to combined G3/D-026 MNA.

Imports the shared combined tone/D-026 noise model from this directory.
T-pad Rth=25k is the shorted-input equivalent at the E88CC buffer grid,
including the fixed 50k series resistor and 50k buffer-grid termination.
The 150 ohm buffer output impedance is active-stage termination, not a
Johnson-noise source. Analytical MNA, not SPICE.
"""
import numpy as np
from scipy.integrate import simpson

import g3_tone_d026_combined_noise_mna as base

K_B = 1.380649e-23
TEMPERATURE_K = 290.0
T_PAD_RTH = 25.0e3
E88_GM = 11.143e-3
E88_IA = 12.007e-3
E88_SIGMA = 0.6
E88_K = 6.2e-14
E88_AV = 0.959813452183423
RCA_OUTPUT_CORRECTION_DB = -0.620
N_FREQ = 10001


def upstream_noise(scenario):
    frequencies = np.geomspace(200.0, 20e3, N_FREQ)
    transfer = np.zeros(N_FREQ, dtype=complex)
    for i, f in enumerate(frequencies):
        y = base.build_matrix(f, scenario, bass=0.5, treble=0.5)
        rhs = np.zeros(base.N_AUX, dtype=complex)
        # 1 V Thevenin source ahead of the assumed 150 ohm buffer output Z.
        rhs[base.T_SOURCE] = 1.0 / base.R_BUFFER_OUT
        transfer[i] = np.linalg.solve(y, rhs)[base.OUT]

    # T-pad equivalent voltage noise at the E88CC grid, then buffer gain.
    pad_input_psd = 4.0 * K_B * TEMPERATURE_K * T_PAD_RTH
    pad_buffer_output_psd = E88_AV**2 * pad_input_psd

    # Blencowe average-ECC88 grid-referred tube noise, then buffer gain.
    e88_grid_psd = (
        3.5e-20 * E88_GM / E88_SIGMA + E88_K * E88_IA**2 / frequencies
    ) / E88_GM**2
    e88_buffer_output_psd = E88_AV**2 * e88_grid_psd

    pad_output_psd = np.abs(transfer)**2 * pad_buffer_output_psd
    e88_output_psd = np.abs(transfer)**2 * e88_buffer_output_psd
    weighting = base.a_weight_power(frequencies)

    def integrate(psd):
        unweighted = np.sqrt(simpson(psd, x=frequencies))
        weighted = np.sqrt(simpson(psd * weighting, x=frequencies))
        return unweighted, weighted

    return integrate(pad_output_psd), integrate(e88_output_psd)


def main():
    scenarios = {
        "nominal": dict(grid_stopper=1e3, node_stray=5e-12,
                        output_capacitance=10e-12),
        "stress": dict(grid_stopper=4.7e3, node_stray=15e-12,
                       output_capacitance=50e-12),
    }
    for name, scenario in scenarios.items():
        tube_u, tube_a = base.tube_noise(scenario)
        labels, resistor_u, resistor_a = base.resistor_noise(scenario)
        pad, e88 = upstream_noise(scenario)

        tone_resistor_a = np.linalg.norm(resistor_a[:8])
        d026_resistor_a = np.linalg.norm(resistor_a[8:])
        tube_rss_a = np.linalg.norm(tube_a)
        resistor_rss_a = np.linalg.norm(resistor_a)
        upstream_rss_a = np.hypot(pad[1], e88[1])
        total_a = np.sqrt(tube_rss_a**2 + resistor_rss_a**2
                          + pad[1]**2 + e88[1]**2)

        tube_rss_u = np.linalg.norm(tube_u)
        resistor_rss_u = np.linalg.norm(resistor_u)
        upstream_rss_u = np.hypot(pad[0], e88[0])
        total_u = np.sqrt(tube_rss_u**2 + resistor_rss_u**2
                          + pad[0]**2 + e88[0]**2)

        connector_a = total_a * 10.0**(RCA_OUTPUT_CORRECTION_DB / 20.0)
        print(f"\n{name.upper()} — 200 Hz–20 kHz, internal D-026 output")
        print(f"  T-pad resistor noise: {pad[1]*1e6:.5f} uV A; "
              f"{pad[0]*1e6:.5f} uV unweighted")
        print(f"  E88CC buffer intrinsic noise: {e88[1]*1e6:.5f} uV A; "
              f"{e88[0]*1e6:.5f} uV unweighted")
        print(f"  T-pad + E88CC RSS: {upstream_rss_a*1e6:.5f} uV A; "
              f"{upstream_rss_u*1e6:.5f} uV unweighted")
        print(f"  D-026 ECC83 tube RSS: {tube_rss_a*1e6:.5f} uV A; "
              f"{tube_rss_u*1e6:.5f} uV unweighted")
        print(f"  Tone-network resistor RSS: {tone_resistor_a*1e6:.5f} uV A")
        print(f"  D-026 resistor RSS: {d026_resistor_a*1e6:.5f} uV A")
        print(f"  All sources partial RSS: {total_a*1e6:.5f} uV A; "
              f"{total_u*1e6:.5f} uV unweighted")
        print(f"  Conditional RCA partial after -0.62 dB: {connector_a*1e6:.5f} uV A")
    print("\nRCA correction is a candidate scalar transfer only. Excludes RCA/XLR stage noise, "
          "wiper/contact noise, PSU/heater/layout noise and noise below 200 Hz.")
    print("No SPICE noise simulation, physical measurement or safety review.")


if __name__ == "__main__":
    main()
