#!/usr/bin/env python3
"""ECC99 independent-cathode grid-reference tolerance and single-fault screen.

Uses the project's third-party JJ ECC99 Koren parameters. This is a DC
quasi-static analytical calculation, not SPICE or manufacturer curve validation.
"""
from itertools import product
from math import exp, log1p, sqrt

MU, EX, KG1, KP, KVB, VCT = 23.21, 1.482, 460.3, 178.32, 300.0, 0.0
BPLUS_NOM = 250.0
VREF_NOM = 96.40993184680397
RK_NOM = 5600.0
R_BALLAST = 22.0
BPLUS_CORNERS = (237.5, 262.5)
VREF_CORNERS = (VREF_NOM - 0.5, VREF_NOM + 0.5)
RK_CORNERS = (RK_NOM * 0.99, RK_NOM * 1.01)


def triode_current(vpk, vgk):
    if vpk <= 0.0:
        return 0.0
    x = KP * (1.0 / MU + (vgk + VCT) / sqrt(KVB + vpk * vpk))
    softplus = max(x, 0.0) + log1p(exp(-abs(x)))
    e1 = (vpk / KP) * softplus
    return 2.0 * max(e1, 0.0) ** EX / KG1


def bisect(function, low, high, iterations=120):
    f_low, f_high = function(low), function(high)
    if f_low == 0.0:
        return low
    if f_high == 0.0:
        return high
    if f_low * f_high > 0.0:
        raise ValueError(f"Root not bracketed: f({low})={f_low}, f({high})={f_high}")
    for _ in range(iterations):
        mid = 0.5 * (low + high)
        f_mid = function(mid)
        if f_low * f_mid <= 0.0:
            high, f_high = mid, f_mid
        else:
            low, f_low = mid, f_mid
    return 0.5 * (low + high)


def operating_point(bplus, vref, rk):
    ia = bisect(
        lambda current: triode_current(bplus - current * rk,
                                       vref - current * rk) - current,
        1e-10, 0.20
    )
    vk = ia * rk
    vpk = bplus - vk
    vgk = vref - vk
    step = 1e-4
    gm = (triode_current(vpk, vgk + step)
          - triode_current(vpk, vgk - step)) / (2.0 * step)
    gp = (triode_current(vpk + step, vgk)
          - triode_current(vpk - step, vgk)) / (2.0 * step)
    z_out_mid = R_BALLAST + 1.0 / (1.0 / rk + gm + gp)
    return {
        "ia": ia, "vk": vk, "vpk": vpk, "vgk": vgk,
        "pa": vpk * ia, "prk": vk * vk / rk,
        "zout_mid": z_out_mid, "gm": gm, "gp": gp,
    }


def extrema(rows, key):
    values = [row[key] for row in rows]
    return min(values), max(values)


def report_set(label, rows):
    print(f"\\n{label}")
    for key, unit, scale in (
        ("ia", "mA", 1e3), ("vk", "V", 1.0), ("vpk", "V", 1.0),
        ("vgk", "V", 1.0), ("pa", "W", 1.0), ("prk", "W", 1.0),
        ("zout_mid", "ohm", 1.0),
    ):
        lo, hi = extrema(rows, key)
        print(f"  {key:10s}: {lo*scale:.6f} .. {hi*scale:.6f} {unit}")


def main():
    regulated = [
        operating_point(b, v, r)
        for b, v, r in product(BPLUS_CORNERS, VREF_CORNERS, RK_CORNERS)
    ]
    report_set("Independent regulated-reference corners: B+ +/-5%, Vref +/-0.5 V, Rk +/-1%", regulated)

    ratio = VREF_NOM / BPLUS_NOM
    divider = [
        operating_point(b, ratio * b, r)
        for b, r in product(BPLUS_CORNERS, RK_CORNERS)
    ]
    report_set("Ideal divider tracking B+: ratio fixed at nominal Vref/B+", divider)

    print("\\nReference-voltage fault/sensitivity at B+=250 V, Rk=5.6 kohm")
    for vref in (0.0, VREF_NOM, 100.0, 105.0, 110.0, 120.0, 250.0):
        q = operating_point(BPLUS_NOM, vref, RK_NOM)
        print(
            f"  Vref={vref:9.4f} V: Ia={q['ia']*1e3:8.4f} mA, "
            f"Vk={q['vk']:8.3f} V, Vpk={q['vpk']:8.3f} V, "
            f"Vgk={q['vgk']:8.3f} V, Pa={q['pa']:7.4f} W, "
            f"Prk={q['prk']:7.4f} W"
        )

    # Proposed fail-safe grid-return arrangement:
    # two 3.9 Mohm resistors in parallel per grid; two grids per channel;
    # two channels; one shared 1 Mohm reference-node pull-down.
    r_each = 3.9e6
    r_per_grid = r_each / 2.0
    r_per_channel = r_per_grid / 2.0
    r_stereo = r_per_channel / 2.0
    r_pulldown = 1.0e6
    total_current = VREF_NOM / r_stereo + VREF_NOM / r_pulldown
    print("\\nIllustrative redundant grid-return load (proposal, not selected)")
    print(f"  Per grid: 2 x 3.9 Mohm -> {r_per_grid/1e6:.3f} Mohm")
    print(f"  Two grids/channel: {r_per_channel/1e3:.3f} kohm")
    print(f"  Both channels: {r_stereo/1e3:.3f} kohm")
    print(f"  Both channels + 1 Mohm reference pull-down current: {total_current*1e6:.3f} uA")
    print(f"  Reference droop at 1 kohm source resistance: {total_current*1e3:.4f} V")
    print(f"  Maximum source resistance for 0.5 V droop: {0.5/total_current:.1f} ohm")

    print("\\nNo resistor/zener part is selected; no SPICE, transient, noise, grid-current,")
    print("tube-spread, PSU-source-impedance or physical safety validation is performed.")


if __name__ == "__main__":
    main()
