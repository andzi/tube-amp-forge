#!/usr/bin/env python3
"""Exploratory JJ ECC99 parallel cathode-follower screen for phono Q4.

This uses the repository's third-party Koren ECC99 model parameters. The
candidate low-current, high-negative-grid-bias region is NOT validated against
JJ curves. It is an exploratory calculation only, not a released design.
"""
import argparse
from math import exp, log1p, pi, sqrt
import numpy as np
from scipy.optimize import brentq

MU, EX, KG1, KP, KVB, VCT = 23.21, 1.482, 460.3, 178.32, 300.0, 0.0
BPLUS_V = 250.0
GRID_REF_V = 80.0
VGK_Q_V = -7.5
R_BALLAST_OHM = 22.0
R_LOAD_OHM = 100e3
C_OUT_F = 22e-6
R_GRID_OHM = 200e3
R_Q3_PLATE_OHM = 180e3
R_Q3_RP_OHM = 68.7e3
C_Q3_COUPLING_F = 22e-6
C_GK_PF = 5.8
C_GA_PF = 5.1
INPUT_RMS_V = 4.600623691
N_SECTIONS = 2
N_PHASES = 8192
F_MIN_HZ, F_MAX_HZ, N_FREQ = 200.0, 20_000.0, 100_001
K_B = 1.380649e-23
TEMP_K = 293.15


def softplus(x):
    return max(x, 0.0) + log1p(exp(-abs(x)))


def triode_current(vpk, vgk):
    if vpk <= 0.0:
        return 0.0
    e1 = vpk / KP * softplus(
        KP * (1.0 / MU + (vgk + VCT) / sqrt(KVB + vpk * vpk))
    )
    return 2.0 * max(e1, 0.0)**EX / KG1


def gm_rp(vpk, vgk, step=1e-3):
    gm = (
        triode_current(vpk, vgk + step)
        - triode_current(vpk, vgk - step)
    ) / (2.0 * step)
    gp = (
        triode_current(vpk + step, vgk)
        - triode_current(vpk - step, vgk)
    ) / (2.0 * step)
    return gm, 1.0 / gp


def dc_candidate():
    vk_section = GRID_REF_V - VGK_Q_V
    vpk = BPLUS_V - vk_section
    ia = triode_current(vpk, VGK_Q_V)
    v_common = vk_section - ia * R_BALLAST_OHM
    r_k = v_common / (N_SECTIONS * ia)
    gm, rp = gm_rp(vpk, VGK_Q_V)
    g = gm + 1.0 / rp
    zout = 1.0 / (
        N_SECTIONS * g / (1.0 + g * R_BALLAST_OHM) + 1.0 / r_k
    )
    return ia, vk_section, v_common, vpk, r_k, gm, rp, zout


def current_at_node(vin, vnode):
    def residual(ia):
        vk = vnode + ia * R_BALLAST_OHM
        return triode_current(BPLUS_V - vk, GRID_REF_V + vin - vk) - ia

    if residual(0.0) <= 0.0:
        return 0.0
    # Ensure the upper bracket drives Vpk <= 0, where the model current is zero.
    # A fixed 0.1 A bound does not bracket the equation at low trial-node
    # voltages during the outer node solve, because the ideal Koren law allows
    # unrealistically large positive-grid current at those intermediate points.
    upper = max(0.1, (BPLUS_V - vnode) / R_BALLAST_OHM + 1e-3)
    return brentq(residual, 0.0, upper, xtol=1e-13, rtol=1e-12)


def solve_phase(vin, r_k, v_common_q):
    def node_residual(vnode):
        ia = current_at_node(vin, vnode)
        load_current = (vnode - v_common_q) / R_LOAD_OHM
        return vnode / r_k + load_current - N_SECTIONS * ia

    vnode = brentq(node_residual, 1.0, 150.0, xtol=1e-11, rtol=1e-12)
    ia = current_at_node(vin, vnode)
    # The section cathode includes its individual ballast resistor. Vgk must
    # use the instantaneous cathode voltage, not the fixed quiescent node.
    vk_section = vnode + ia * R_BALLAST_OHM
    vgk = GRID_REF_V + vin - vk_section
    return vnode, ia, vgk


def nonlinear_screen():
    ia_q, vk, vq, vpk, r_k, gm, rp, zout = dc_candidate()
    phase = 2.0 * pi * np.arange(N_PHASES) / N_PHASES
    output = np.empty(N_PHASES)
    currents = np.empty(N_PHASES)
    vgk_values = np.empty(N_PHASES)
    for i, p in enumerate(phase):
        vin = sqrt(2.0) * INPUT_RMS_V * np.sin(p)
        vnode, ia, vgk = solve_phase(vin, r_k, vq)
        output[i] = vnode - vq
        currents[i] = ia
        vgk_values[i] = vgk

    spectrum = np.fft.rfft(output) / N_PHASES
    harmonics = 2.0 * np.abs(spectrum)
    harmonics[0] = 0.0
    thd = sqrt(sum(harmonics[h]**2 for h in range(2, 11))) / harmonics[1]
    output_rms = sqrt(float(np.mean(output**2)))
    return {
        "ia_q": ia_q, "vk": vk, "v_common_q": vq, "vpk": vpk,
        "r_k": r_k, "gm": gm, "rp": rp, "zout": zout,
        "output_rms": output_rms, "thd": thd,
        "ia_min": float(np.min(currents)), "ia_max": float(np.max(currents)),
        "vgk_min": float(np.min(vgk_values)), "vgk_max": float(np.max(vgk_values)),
        "vout_min": float(np.min(output)), "vout_max": float(np.max(output)),
    }


def small_signal_gain(f, gm, rp, r_k):
    s = 1j * 2.0 * pi * f
    g = gm + 1.0 / rp
    z_load = 1.0 / (s * C_OUT_F) + R_LOAD_OHM
    y_load = 1.0 / z_load
    return (
        N_SECTIONS * gm / (1.0 + g * R_BALLAST_OHM)
    ) / (
        N_SECTIONS * g / (1.0 + g * R_BALLAST_OHM)
        + 1.0 / r_k + y_load
    )


def grid_resistor_noise(gain_1k):
    # Cathode follower: plate is AC ground; Cga is direct, Cgk is bootstrapped by Av.
    c_grid = (C_GA_PF + C_GK_PF * (1.0 - abs(gain_1k))) * 1e-12
    fs = np.geomspace(F_MIN_HZ, F_MAX_HZ, N_FREQ)
    # Q3 plate is not an ideal source: include Ra3 || rp3 and the 22 uF
    # coupling capacitor. The grid-return resistor's Norton noise current is
    # shunted by this finite source impedance.
    r_source = 1.0 / (1.0 / R_Q3_PLATE_OHM + 1.0 / R_Q3_RP_OHM)
    z_source = r_source + 1.0 / (1j * 2.0 * pi * fs * C_Q3_COUPLING_F)
    y_node = 1.0 / R_GRID_OHM + 1.0 / z_source + 1j * 2.0 * pi * fs * c_grid
    z_node = 1.0 / y_node
    # The output follower transfer is calculated at each frequency.
    ia_q, vk, vq, vpk, r_k, gm, rp, zout = dc_candidate()
    gains = np.array([small_signal_gain(f, gm, rp, r_k) for f in fs])
    current_noise_psd = 4.0 * K_B * TEMP_K / R_GRID_OHM
    psd = current_noise_psd * abs(z_node * gains)**2
    noise = sqrt(float(np.trapezoid(psd, fs)))
    r_parallel = 1.0 / (1.0 / R_GRID_OHM + 1.0 / r_source)
    f_loaded = 1.0 / (2.0 * pi * r_parallel * c_grid)
    return c_grid, noise, r_source, f_loaded


def main():
    global INPUT_RMS_V, R_GRID_OHM
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input-rms", type=float, default=INPUT_RMS_V,
                        help="Q4 grid-drive sine RMS voltage")
    parser.add_argument("--grid-return-ohm", type=float, default=R_GRID_OHM,
                        help="Q4 grid-return resistance in ohms")
    args = parser.parse_args()
    if args.input_rms <= 0.0 or args.grid_return_ohm <= 0.0:
        parser.error("input RMS voltage and grid-return resistance must be positive")
    INPUT_RMS_V = args.input_rms
    R_GRID_OHM = args.grid_return_ohm
    r = nonlinear_screen()
    gain_1k = small_signal_gain(1000.0, r["gm"], r["rp"], r["r_k"])
    c_grid, grid_noise, q3_source_r, loaded_pole = grid_resistor_noise(gain_1k)
    print("Exploratory ECC99 parallel phono follower — Koren model only")
    print(f"Q-point per section: Ia={r['ia_q']*1e3:.4f} mA, "
          f"Vpk={r['vpk']:.3f} V, Vgk={VGK_Q_V:.3f} V")
    print(f"Common cathode resistor: {r['r_k']/1e3:.4f} kOhm")
    print(f"Per-section gm={r['gm']*1e3:.4f} mA/V, rp={r['rp']/1e3:.3f} kOhm")
    print(f"Small-signal output resistance: {r['zout']:.2f} ohm")
    print(f"Grid drive: {INPUT_RMS_V:.3f} V RMS; output: {r['output_rms']:.4f} V RMS")
    print(f"Output peak: {r['vout_min']:.4f} to {r['vout_max']:.4f} V")
    print(f"Per-section current swing: {r['ia_min']*1e3:.4f} to {r['ia_max']*1e3:.4f} mA")
    print(f"Instantaneous Vgk range: {r['vgk_min']:.4f} to {r['vgk_max']:.4f} V")
    print(f"Quasi-static H2-H10 THD: {r['thd']*100:.5f} %")
    print(f"JJ typical-capacitance grid estimate: {c_grid*1e12:.3f} pF")
    isolated_att = 20*np.log10(abs(1/(1+1j*2*pi*20_000*R_GRID_OHM*c_grid)))
    loaded_att = 20*np.log10(abs(1/(1+1j*2*pi*20_000/loaded_pole)))
    print(f"Grid return: {R_GRID_OHM/1e3:.1f} kOhm; Q3 source resistance: "
          f"{q3_source_r/1e3:.2f} kOhm")
    print(f"Isolated grid-return pole attenuation at 20 kHz: {isolated_att:.4f} dB")
    print(f"Loaded Q3/Q4 grid-node pole: {loaded_pole/1e3:.1f} kHz; "
          f"attenuation at 20 kHz: {loaded_att:.5f} dB")
    print(f"Grid-return resistor noise: {grid_noise*1e6:.4f} uV RMS, "
          f"{F_MIN_HZ:.0f} Hz–{F_MAX_HZ:.0f} Hz")
    print("WARNING: ECC99 model is not validated at this low-current operating region; "
          "grid current is not modelled.")


if __name__ == "__main__":
    main()
