#!/usr/bin/env python3
"""Integrated source/tone-extrema screen for the proposed ECC83S line stage.

Analytical quasi-static Koren calculation, not LTspice/SPICE. This is a
reproducibility companion to docs/G1_ECC83S_LINE_STAGE_GAIN_AND_TONE_EXTREMA_SCREEN_REV0_1.md.
It evaluates the repository's existing ECC83S line-stage equations at 1 kHz.
The tone network is represented only by ideal voltage ratios; its exact circuit,
source impedance, parasitics and frequency dependence are not included.

Python 3 standard library only.
"""
from math import exp, log1p, pi, sin, cos, sqrt

MU, EX, KG1, KP, KVB, VCT = 98.32, 1.456, 1722.8, 749.41, 131.2, 0.50
BPLUS, RP, RK1 = 250.0, 47_000.0, 2_260.0
RG2, RK2 = 1_000_000.0, 40_200.0
RGI, D_IS, D_RS, VT = 2_000.0, 1e-9, 1.0, 0.02585
SAMPLES = 2048
SOURCE_RMS = 2.1
VOLUME_RATIO = 10.0 ** (-6.02 / 20.0)
TONE_FLAT_RATIO = 10.0 ** (-6.0 / 20.0)
TONE_MAX_BOOST_RATIO = 1.0
LOADS = (50_000.0, 100_000.0, 1_000_000.0)


def bisect(fn, lo, hi, iterations=56):
    flo, fhi = fn(lo), fn(hi)
    if flo * fhi > 0.0:
        raise ValueError(f"root not bracketed: {flo:g}, {fhi:g}")
    for _ in range(iterations):
        mid = (lo + hi) / 2.0
        fm = fn(mid)
        if flo * fm <= 0.0:
            hi, fhi = mid, fm
        else:
            lo, flo = mid, fm
    return (lo + hi) / 2.0


def triode_current(vpk, vgk):
    if vpk <= 0.0:
        return 0.0
    x = KP * (1.0 / MU + (vgk + VCT) / sqrt(KVB + vpk * vpk))
    softplus = max(x, 0.0) + log1p(exp(-abs(x)))
    e1 = vpk / KP * softplus
    return 2.0 * max(e1, 0.0) ** EX / KG1


def grid_current(vgk):
    if vgk <= 0.0:
        return 0.0
    current = max(1e-12, vgk / (RGI + 1_000.0))
    for _ in range(30):
        f = current * (RGI + D_RS) + VT * log1p(current / D_IS) - vgk
        df = RGI + D_RS + VT / (D_IS + current)
        step = f / df
        current = max(0.0, current - step)
        if abs(step) < 1e-14:
            break
    return current


def gain_stage(vg1):
    def residual(current):
        vp = BPLUS - current * RP
        vk = current * RK1
        return triode_current(vp - vk, vg1 - vk) - current
    current = bisect(residual, 1e-8, 0.01)
    return BPLUS - current * RP, current * RK1, current


VP0, VK10, I10 = gain_stage(0.0)
VPK0, VGK10 = VP0 - VK10, -VK10
STEP = 1e-5
GM = (triode_current(VPK0, VGK10 + STEP) -
      triode_current(VPK0, VGK10 - STEP)) / (2.0 * STEP)
GPA = (triode_current(VPK0 + 1e-3, VGK10) -
       triode_current(VPK0 - 1e-3, VGK10)) / 2e-3
RP_TUBE = 1.0 / GPA
MU_LOCAL = GM * RP_TUBE
RTH = 1.0 / (1.0 / RP + 1.0 / (RP_TUBE + (MU_LOCAL + 1.0) * RK1))


def follower_grid(vsource, vk):
    def residual(vg):
        return ((vsource - vg) / RTH - (vg - 80.0) / RG2
                - grid_current(vg - vk))
    return bisect(residual, 0.0, 200.0)


def follower_dc():
    def residual(vk):
        vg = follower_grid(80.0, vk)
        ig = grid_current(vg - vk)
        return vk / RK2 - triode_current(BPLUS - vk, vg - vk) - ig
    vk = bisect(residual, 40.0, 120.0)
    return follower_grid(80.0, vk), vk


VG2_DC, VK2_DC = follower_dc()


def run(input_rms, load_ohm):
    output, vgk_values, plate_values, cathode_values, grid_values = [], [], [], [], []
    for index in range(SAMPLES):
        phase = 2.0 * pi * index / SAMPLES
        vin = input_rms * sqrt(2.0) * sin(phase)
        vp, _vk1, _i1 = gain_stage(vin)
        vsource = 80.0 + (vp - VP0)

        def follower_residual(vk):
            vg = follower_grid(vsource, vk)
            ig = grid_current(vg - vk)
            ip = triode_current(BPLUS - vk, vg - vk)
            return vk / RK2 + (vk - VK2_DC) / load_ohm - ip - ig

        vk = bisect(follower_residual, 40.0, 120.0)
        vg = follower_grid(vsource, vk)
        ig = grid_current(vg - vk)
        output.append(vk - VK2_DC)
        vgk_values.append(vg - vk)
        plate_values.append(vp)
        cathode_values.append(vk)
        grid_values.append(ig)

    harmonics_peak = []
    for harmonic in range(1, 11):
        c = 2.0 / SAMPLES * sum(
            output[k] * cos(2.0 * pi * harmonic * k / SAMPLES)
            for k in range(SAMPLES))
        s = 2.0 / SAMPLES * sum(
            output[k] * sin(2.0 * pi * harmonic * k / SAMPLES)
            for k in range(SAMPLES))
        harmonics_peak.append(sqrt(c * c + s * s))

    fundamental_rms = harmonics_peak[0] / sqrt(2.0)
    thd = sqrt(sum(value * value for value in harmonics_peak[1:])) / harmonics_peak[0]
    return {
        "output_rms_v": fundamental_rms,
        "thd_percent": 100.0 * thd,
        "vgk_min_v": min(vgk_values),
        "vgk_max_v": max(vgk_values),
        "grid_current_peak_ma": max(grid_values) * 1e3,
        "gain_plate_min_v": min(plate_values),
        "gain_plate_max_v": max(plate_values),
        "follower_cathode_min_v": min(cathode_values),
        "follower_cathode_max_v": max(cathode_values),
    }


def input_for_output(target_rms, load_ohm):
    return bisect(lambda value: run(value, load_ohm)["output_rms_v"] - target_rms,
                  1e-4, 1.5)


def main():
    flat_input = SOURCE_RMS * VOLUME_RATIO * TONE_FLAT_RATIO
    boost_input = SOURCE_RMS * VOLUME_RATIO * TONE_MAX_BOOST_RATIO
    print("Analytical quasi-static Koren calculation; not SPICE")
    print(f"Gain-stage Q: Ia={I10*1e3:.4f} mA, Vp={VP0:.3f} V, Vk={VK10:.3f} V")
    print(f"Tone-flat grid input: {flat_input:.6f} V RMS")
    print(f"Maximum-boost grid input: {boost_input:.6f} V RMS")
    print("Setting       Load(ohm)   Output(Vrms)   THD(%)      Vgk min/max(V)      Igrid(pk,mA)")
    for name, value in (("flat", flat_input), ("max-boost", boost_input)):
        for load in LOADS:
            result = run(value, load)
            print(f"{name:11s} {load:10.0f} {result['output_rms_v']:13.6f} "
                  f"{result['thd_percent']:10.6f} "
                  f"{result['vgk_min_v']:8.4f}/{result['vgk_max_v']:.4f} "
                  f"{result['grid_current_peak_ma']:13.6f}")
    print("Internal-output test-level inversion at 1 MOhm:")
    for target in (1.0, 5.0):
        vin = input_for_output(target, 1_000_000.0)
        result = run(vin, 1_000_000.0)
        print(f"{target:.1f} V RMS: input={vin*1e3:.3f} mV RMS, "
              f"THD={result['thd_percent']:.6f}%, "
              f"Vgk={result['vgk_min_v']:.4f}..{result['vgk_max_v']:.4f} V")


if __name__ == "__main__":
    main()
