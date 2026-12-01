#!/usr/bin/env python3
"""A-weighted, shorted-input phono noise sensitivity for 100 kOhm/50 kOhm loads.

Run from repository root:
    python analysis/phono/mm_phono_noise_vs_perf006.py

This is an analytical partial noise calculation over 200 Hz-20 kHz. It is
not a PERF-006 compliance test and does not include the actual T-pad network.
"""
from math import sqrt
import numpy as np

import mm_blencowe_noise_screen as tube
import mm_stage_resistor_noise as stage
import mm_grid_reference_noise as gridref
import mm_riaa_network_noise as riaa
import mm_full_chain_ac_response as ac

K_B = 1.380649e-23
TEMPERATURE_K = 293.15
R_INPUT_GRID = 1e6
C_INPUT_COUPLING = 2.2e-6
F_MIN = 200.0
F_MAX = 20_000.0
POINTS = 300_001


def a_weighting_power(freq_hz):
    f = np.asarray(freq_hz, dtype=float)
    f2 = f * f
    ra = (12200.0**2 * f2**2) / (
        (f2 + 20.6**2) * (f2 + 12200.0**2)
        * np.sqrt((f2 + 107.7**2) * (f2 + 737.9**2))
    )
    f1 = 1000.0
    f12 = f1 * f1
    ra_1k = (12200.0**2 * f12**2) / (
        (f12 + 20.6**2) * (f12 + 12200.0**2)
        * sqrt((f12 + 107.7**2) * (f12 + 737.9**2))
    )
    return (ra / ra_1k) ** 2


def main():
    frequencies = np.geomspace(F_MIN, F_MAX, POINTS)
    aw = a_weighting_power(frequencies)
    for output_load in (100e3, 50e3):
        tube_psd = np.zeros((4, POINTS))
        stage_psd = np.zeros((7, POINTS))
        gridref_psd = np.zeros((2, POINTS))
        riaa_psd = np.zeros((3, POINTS))
        input_grid_psd = np.zeros(POINTS)

        resistances = (100e3, 1.5e3, 6.8e3, 180e3, 1.5e3, 40.2e3, output_load)
        for j, f in enumerate(frequencies):
            tube_h = tube.transfers(f, output_load)
            for i, h in enumerate(tube_h):
                gm = tube.GM[i]
                si = 3.5e-20 * gm / tube.SIGMA[i] + tube.K[i] * tube.IA[i]**2 / f
                if i >= 2:
                    si *= 2.0
                tube_psd[i, j] = si / gm**2 * abs(h)**2

            stage_h = stage.stage_noise_transfers(f, output_load)
            for i, (h, resistance) in enumerate(zip(stage_h, resistances)):
                stage_psd[i, j] = abs(h)**2 * 4.0 * K_B * TEMPERATURE_K / resistance

            h2, h4 = gridref.transfer_from_grid_resistor_noise(f, output_load)
            gridref_psd[0, j] = abs(h2)**2 * 4.0 * K_B * TEMPERATURE_K * gridref.R_GRID
            gridref_psd[1, j] = abs(h4)**2 * 4.0 * K_B * TEMPERATURE_K * gridref.R_GRID

            riaa_psd[:, j] = riaa.resistor_noise_output_psd(f, output_load)

            s = 1j * 2.0 * np.pi * f
            z_node = 1.0 / (
                1.0 / R_INPUT_GRID + s * C_INPUT_COUPLING
                + s * ac.CM_JJ_PF * 1e-12
            )
            input_grid_psd[j] = (
                4.0 * K_B * TEMPERATURE_K / R_INPUT_GRID
                * abs(z_node)**2
                * abs(ac.stage_transfer(f, output_load))**2
            )

        def integrate(psd):
            return np.sqrt(np.trapezoid(psd * aw, frequencies, axis=-1)) * 1e6

        tube_uV = integrate(tube_psd)
        stage_uV = integrate(stage_psd)
        gridref_uV = integrate(gridref_psd)
        riaa_uV = integrate(riaa_psd)
        input_grid_uV = float(integrate(input_grid_psd))
        groups = (
            float(np.sqrt(np.sum(tube_uV**2))),
            float(np.sqrt(np.sum(stage_uV**2))),
            float(np.sqrt(np.sum(gridref_uV**2))),
            float(np.sqrt(np.sum(riaa_uV**2))),
            input_grid_uV,
        )
        total = sqrt(sum(x*x for x in groups))
        print(f"\\nQ4 output load: {output_load/1e3:.1f} kOhm")
        print("A-weighted 200 Hz-20 kHz, output-referred")
        print(f"  Blencowe tube RSS: {groups[0]:.6f} uV RMS")
        print(f"  Stage resistor/output-load RSS: {groups[1]:.6f} uV RMS")
        print(f"  Q2/Q4 grid-reference resistor RSS: {groups[2]:.6f} uV RMS")
        print(f"  N1 RIAA resistor RSS: {groups[3]:.6f} uV RMS")
        print(f"  Q1 1 MOhm grid-return, input shorted: {groups[4]:.6f} uV RMS")
        print(f"  Included-source RSS: {total:.6f} uV RMS")


if __name__ == "__main__":
    main()
