#!/usr/bin/env python3
"""Conditional low-frequency overload screen for constant cartridge voltage.

Run from the repository root:
    python analysis/phono/mm_constant_velocity_low_frequency_screen.py

This is a quasi-static Koren-model boundary screen, not SPICE. It assumes
the 1 kHz cartridge/SUT voltage is held constant with frequency (constant
groove-velocity idealization), a flat LL1941 transfer, and a 50 kOhm Q4
load representing the proposed T-pad input. These assumptions are not
approved overload requirements.
"""
from math import pi, sin, sqrt

import mm_full_chain_ac_response as ac
import mm_full_chain_1khz_screen as nl

OUTPUT_LOAD_OHM = 50e3
PHASE_COUNT = 2048
SOURCE_CASES = {
    "2M Red MM, 5x": 5.0 * 5.500e-3,
    "DL-103 / LL1941 1:16, 5x": 5.0 * 3.899093668e-3,
    "Quintet Red / LL1941 1:16, 5x": 5.0 * 7.610e-3,
    "Quintet Red / LL1941 1:32, 5x": 5.0 * 13.726e-3,
}


def bisect(fn, lo, hi, iterations=100):
    flo = fn(lo)
    fhi = fn(hi)
    if flo * fhi > 0.0:
        raise ValueError("Root is not bracketed")
    for _ in range(iterations):
        mid = 0.5 * (lo + hi)
        fm = fn(mid)
        if flo * fm <= 0.0:
            hi, fhi = mid, fm
        else:
            lo, flo = mid, fm
    return 0.5 * (lo + hi)


def q1_plate_transfer(freq_hz):
    s = 1j * 2.0 * pi * freq_hz
    load1 = 1e6 + 1.0 / (s * 22e-6)
    return ac.cc_gain(ac.GM1, ac.RP1, 100e3, load1, 1.5e3, 0.0, freq_hz)


def q1_cathode_gain(freq_hz):
    s = 1j * 2.0 * pi * freq_hz
    gm, rp = ac.GM1, ac.RP1
    ra, rl, rk = 100e3, 1e6 + 1.0 / (s * 22e-6), 1.5e3
    a11 = 1.0 / ra + 1.0 / rl + 1.0 / rp
    a12 = -1.0 / rp - gm
    a21 = -1.0 / rp
    a22 = 1.0 / rk + 1.0 / rp + gm
    b1, b2 = -gm, gm
    det = a11 * a22 - a12 * a21
    return (a11 * b2 - a21 * b1) / det


def q1_vgk_transfer(freq_hz):
    return 1.0 - q1_cathode_gain(freq_hz)


def q2_vgk_transfer(freq_hz):
    s = 1j * 2.0 * pi * freq_hz
    grid_coupling = 1e6 / (1e6 + 1.0 / (s * 22e-6))
    q2_grid = q1_plate_transfer(freq_hz) * grid_coupling
    av2 = ac.follower_gain(ac.GM2, ac.RP2, 6.8e3, ac.riaa_zin(freq_hz))
    return q2_grid * (1.0 - av2)


def q3_grid_transfer(freq_hz):
    s = 1j * 2.0 * pi * freq_hz
    load1 = 1e6 + 1.0 / (s * 22e-6)
    a1 = ac.cc_gain(ac.GM1, ac.RP1, 100e3, load1, 1.5e3, 0.0, freq_hz)
    a2 = ac.follower_gain(ac.GM2, ac.RP2, 6.8e3, ac.riaa_zin(freq_hz))
    return a1 * a2 * ac.riaa_node_to_grid(freq_hz)


def q3_cathode_gain(freq_hz):
    s = 1j * 2.0 * pi * freq_hz
    gm, rp = ac.GM3, ac.RP3
    ra, rl, rk, ck = 180e3, 1e6 + 1.0 / (s * 22e-6), 1.5e3, 470e-6
    zk = 1.0 / (1.0 / rk + s * ck)
    yk = 1.0 / zk
    a11 = 1.0 / ra + 1.0 / rl + 1.0 / rp
    a12 = -1.0 / rp - gm
    a21 = -1.0 / rp
    a22 = yk + 1.0 / rp + gm
    b1, b2 = -gm, gm
    det = a11 * a22 - a12 * a21
    return (a11 * b2 - a21 * b1) / det


def q3_vgk_transfer(freq_hz):
    return q3_grid_transfer(freq_hz) * (1.0 - q3_cathode_gain(freq_hz))


def q4_grid_transfer(freq_hz):
    s = 1j * 2.0 * pi * freq_hz
    load3 = 1e6 + 1.0 / (s * 22e-6)
    a3 = ac.cc_gain(ac.GM3, ac.RP3, 180e3, load3, 1.5e3, 470e-6, freq_hz)
    grid_coupling = 1e6 / (1e6 + 1.0 / (s * 22e-6))
    return q3_grid_transfer(freq_hz) * a3 * grid_coupling


def q4_phase(grid_ac_v, output_load_ohm=OUTPUT_LOAD_OHM):
    """Solve ECC83S follower including cutoff and instantaneous cathode Vgk."""
    req = 1.0 / (1.0 / nl.RK4 + 1.0 / output_load_ohm)
    vk_at_zero_current = nl.VK4Q * nl.RK4 / (nl.RK4 + output_load_ohm)

    def cathode(i_a):
        return vk_at_zero_current + i_a * req

    def residual(i_a):
        vk = cathode(i_a)
        return nl.triode_current(nl.B4 - vk,
                                 nl.VG4 + grid_ac_v - vk,
                                 nl.ECC83) - i_a

    if residual(0.0) <= 0.0:
        current = 0.0
    else:
        upper = (nl.B4 - vk_at_zero_current) / req
        current = bisect(residual, 0.0, upper)

    vk = cathode(current)
    vgk = nl.VG4 + grid_ac_v - vk
    return current, vk, vgk


def q4_max_vgk(input_rms_v, phase_count=PHASE_COUNT):
    peak = sqrt(2.0) * input_rms_v
    values = [
        q4_phase(peak * sin(2.0 * pi * i / phase_count))[2]
        for i in range(phase_count)
    ]
    return max(values)


def q4_boundary_input():
    return bisect(lambda x: q4_max_vgk(x) , 16.0, 20.0)


def crossing_frequency(ratio_function, required_ratio):
    """Find downward crossing in 20 Hz..1 kHz; None means below 20 Hz."""
    lo, hi = 20.0, 1000.0
    if ratio_function(lo) < required_ratio:
        return None
    if ratio_function(hi) > required_ratio:
        return hi
    return bisect(lambda f: ratio_function(f) - required_ratio, lo, hi)


def main():
    q3_1k = abs(q3_grid_transfer(1000.0))
    q4_1k = abs(q4_grid_transfer(1000.0))
    q4_boundary_vrms = q4_boundary_input()
    q3_boundary_vgk_peak = abs(nl.VK3Q)

    q3_ratio = lambda f: abs(q3_vgk_transfer(f) / q3_vgk_transfer(1000.0))
    q4_ratio = lambda f: abs(q4_grid_transfer(f) / q4_grid_transfer(1000.0))

    print("Conditional constant-velocity low-frequency overload screen")
    print(f"Q4 load: {OUTPUT_LOAD_OHM/1e3:.1f} kOhm (proposed T-pad termination)")
    print(f"Q3 grid gain at 1 kHz: {q3_1k:.6f} V/V")
    print(f"Q4 grid gain at 1 kHz: {q4_1k:.6f} V/V")
    print(f"ECC83S Q4 model Vgk=0 boundary input: {q4_boundary_vrms:.4f} V RMS")
    print("Assumption: each 1 kHz source voltage is held constant with frequency.")
    print("This is not a record-cutting envelope or an approved overload requirement.")

    for name, input_rms in SOURCE_CASES.items():
        q3_grid_1k = input_rms * q3_1k
        q4_grid_1k = input_rms * q4_1k
        q3_required_ratio = q3_boundary_vgk_peak / (sqrt(2.0) * abs(input_rms * q3_vgk_transfer(1000.0)))
        q4_required_ratio = q4_boundary_vrms / q4_grid_1k
        q3_freq = crossing_frequency(q3_ratio, q3_required_ratio)
        q4_freq = crossing_frequency(q4_ratio, q4_required_ratio)

        q1_vgk_max_20 = -nl.VK1Q + sqrt(2.0) * input_rms * abs(q1_vgk_transfer(20.0))
        q2_vgk_q = nl.VG2 - nl.VK2Q
        q2_vgk_max_20 = q2_vgk_q + sqrt(2.0) * input_rms * abs(q2_vgk_transfer(20.0))
        q3_grid_20 = input_rms * abs(q3_grid_transfer(20.0))
        q3_vgk_rms_20 = input_rms * abs(q3_vgk_transfer(20.0))
        q3_vgk_max_20 = -q3_boundary_vgk_peak + sqrt(2.0) * q3_vgk_rms_20
        q4_grid_20 = input_rms * abs(q4_grid_transfer(20.0))
        q4_vgk_max_20 = q4_max_vgk(q4_grid_20)

        print(f"\n{name}")
        print(f"  Q3 grid at 1 kHz: {q3_grid_1k*1e3:.3f} mV RMS")
        print(f"  Q4 grid at 1 kHz: {q4_grid_1k:.3f} V RMS")
        print(f"  Q3 Vgk=0 crossing: {q3_freq if q3_freq is not None else '<20 Hz'}")
        if q4_freq is not None and q3_freq is not None and q3_freq < q4_freq:
            print(f"  Q4 Vgk=0 crossing: {q4_freq:.2f} Hz (linear-chain extrapolation; Q3 crosses first)")
        else:
            print(f"  Q4 Vgk=0 crossing: {q4_freq if q4_freq is not None else '<20 Hz'}")
        print(f"  At 20 Hz: Q1 Vgk max={q1_vgk_max_20:+.3f} V; "
              f"Q2 Vgk max={q2_vgk_max_20:+.3f} V")
        print(f"  At 20 Hz: Q3 grid={q3_grid_20:.3f} V RMS, "
              f"linear Q3 Vgk max={q3_vgk_max_20:+.3f} V")
        print(f"  At 20 Hz: Q4 grid={q4_grid_20:.3f} V RMS, "
              f"Koren Q4 Vgk max={q4_vgk_max_20:+.3f} V")
        print("  Positive Vgk values are boundary-crossing indicators only; "
              "grid current is not modelled.")


if __name__ == "__main__":
    main()
