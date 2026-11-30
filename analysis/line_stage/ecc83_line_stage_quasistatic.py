#!/usr/bin/env python3
"""Quasi-static nonlinear screen of the Tube Amp Forge ECC83S line stage.

NOT a transient circuit simulator or substitute for LTspice. Evaluates the
Koren triode DC law at uniformly spaced phases of a 1 kHz sine, solves the
interstage/follower loading algebraically, and extracts harmonics. Capacitor
reactances and tube capacitances are omitted. Python standard library only.
"""
from math import exp, log1p, pi, sin, cos, sqrt

# JJ-ECC83S parameters copied from simulation/models/JJ_Triodes_Koren.lib
MU, EX, KG1, KP, KVB, VCT = 98.32, 1.456, 1722.8, 749.41, 131.2, 0.50
VB, RP, RK1 = 250.0, 47_000.0, 2_260.0
RG2, RK2 = 1_000_000.0, 40_200.0
RLOAD, RGI, D_IS, D_RS, VT = 50_000.0, 2_000.0, 1e-9, 1.0, 0.02585
N = 1024


def bisect(fn, lo, hi, iterations=48):
    flo, fhi = fn(lo), fn(hi)
    if flo * fhi > 0:
        raise ValueError(f"root not bracketed: {flo:g}, {fhi:g}")
    for _ in range(iterations):
        mid = (lo + hi) / 2.0
        fm = fn(mid)
        if flo * fm <= 0:
            hi, fhi = mid, fm
        else:
            lo, flo = mid, fm
    return (lo + hi) / 2.0


def triode_current(vpk, vgk):
    if vpk <= 0:
        return 0.0
    x = KP * (1.0 / MU + (vgk + VCT) / sqrt(KVB + vpk * vpk))
    softplus = max(x, 0.0) + log1p(exp(-abs(x)))
    e1 = vpk / KP * softplus
    # PWR + PWRS in the source subcircuit gives twice the positive-power term.
    return 2.0 * max(e1, 0.0) ** EX / KG1


def grid_current(vgk):
    """DC current through RGI + diode DX; CJO and TT are omitted."""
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
        vp = VB - current * RP
        vk = current * RK1
        return triode_current(vp - vk, vg1 - vk) - current
    current = bisect(residual, 1e-8, 0.01)
    return VB - current * RP, current * RK1, current


# Gain-stage DC point and local small-signal output resistance.
VP0, VK10, I10 = gain_stage(0.0)
VPK0, VGK10 = VP0 - VK10, -VK10
STEP = 1e-5
GM = (triode_current(VPK0, VGK10 + STEP) -
      triode_current(VPK0, VGK10 - STEP)) / (2 * STEP)
GPA = (triode_current(VPK0 + 1e-3, VGK10) -
       triode_current(VPK0 - 1e-3, VGK10)) / 2e-3
RP_TUBE = 1.0 / GPA
MU_LOCAL = GM * RP_TUBE
# Cathode degeneration increases output resistance: rp + (mu+1)*Rk.
RTH = 1.0 / (1.0 / RP + 1.0 / (RP_TUBE + (MU_LOCAL + 1.0) * RK1))


def follower_grid(vsource, vk):
    def residual(vg):
        return (vsource - vg) / RTH - (vg - 80.0) / RG2 - grid_current(vg - vk)
    return bisect(residual, 0.0, 200.0)


def follower_dc():
    def residual(vk):
        vg = follower_grid(80.0, vk)
        ig = grid_current(vg - vk)
        return vk / RK2 - triode_current(VB - vk, vg - vk) - ig
    vk = bisect(residual, 40.0, 120.0)
    return follower_grid(80.0, vk), vk


VG2_DC, VK2_DC = follower_dc()


def follower_loaded(vsource, load):
    # Output capacitor blocks DC; incremental cathode voltage drives Rload.
    def residual(vk):
        vg = follower_grid(vsource, vk)
        ig = grid_current(vg - vk)
        ip = triode_current(VB - vk, vg - vk)
        return vk / RK2 + (vk - VK2_DC) / load - ip - ig
    vk = bisect(residual, 40.0, 120.0)
    vg = follower_grid(vsource, vk)
    return vg, vk, grid_current(vg - vk)


def run(input_rms, load=RLOAD):
    vg2, vk2, ig2, vp1 = [], [], [], []
    for k in range(N):
        phase = 2.0 * pi * k / N
        vin = input_rms * sqrt(2.0) * sin(phase)
        vp, _vk1, _i1 = gain_stage(vin)
        vsource = 80.0 + (vp - VP0)  # ideal 22 uF interstage coupling approximation
        vg, vk, ig = follower_loaded(vsource, load)
        vg2.append(vg); vk2.append(vk); ig2.append(ig); vp1.append(vp)

    output = [v - VK2_DC for v in vk2]
    harmonic_peak = []
    for h in range(1, 11):
        c = 2.0 / N * sum(output[k] * cos(2.0 * pi * h * k / N) for k in range(N))
        s = 2.0 / N * sum(output[k] * sin(2.0 * pi * h * k / N) for k in range(N))
        harmonic_peak.append(sqrt(c * c + s * s))
    fundamental = harmonic_peak[0]
    thd = sqrt(sum(a * a for a in harmonic_peak[1:])) / fundamental
    vgk = [g - k for g, k in zip(vg2, vk2)]
    return {
        "input_rms_V": input_rms, "load_ohm": load,
        "output_fundamental_rms_V": fundamental / sqrt(2.0),
        "THD_harmonics_2_to_10_percent": thd * 100.0,
        "follower_Vgk_min_V": min(vgk), "follower_Vgk_max_V": max(vgk),
        "grid_current_peak_mA": max(ig2) * 1e3,
        "gain_stage_plate_min_V": min(vp1), "gain_stage_plate_max_V": max(vp1),
        "follower_cathode_min_V": min(vk2), "follower_cathode_max_V": max(vk2),
        "harmonic_rms_V_2_to_10": [a / sqrt(2.0) for a in harmonic_peak[1:]],
    }


if __name__ == "__main__":
    print("QUASI-STATIC KOREN SCREEN — NOT A SPICE TRANSIENT")
    print(f"Gain-stage Q: Ia={I10*1e3:.4f} mA, Vp={VP0:.3f} V, Vk={VK10:.3f} V")
    print(f"Local gm={GM*1e3:.4f} mA/V, rp={RP_TUBE/1e3:.3f} kOhm, Rout={RTH/1e3:.3f} kOhm")
    print(f"Follower Q: Ia={triode_current(VB-VK2_DC,VG2_DC-VK2_DC)*1e3:.4f} mA, "
          f"Vk={VK2_DC:.3f} V, Vgk={VG2_DC-VK2_DC:.3f} V")
    for case in (run(0.08), run(1.05)):
        for key, value in case.items():
            print(f"{key}: {value}")
