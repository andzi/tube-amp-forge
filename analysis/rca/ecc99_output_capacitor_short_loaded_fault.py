#!/usr/bin/env python3
"""ECC99 output-coupling capacitor short: loaded DC fault and tube dissipation.

Third-party JJ ECC99 Koren model, quasi-static DC calculation; not SPICE.
"""
from itertools import product
from math import exp, log1p, sqrt

MU, EX, KG1, KP, KVB, VCT = 23.21, 1.482, 460.3, 178.32, 300.0, 0.0
BPLUS = (237.5, 262.5)
VREF = (95.9099318468, 96.9099318468)
RK = (5544.0, 5656.0)
RLOAD = 10e3
RISO = 22.0
RPLATE_CATHODE_NOM = 3.5


def triode_current(vpk, vgk):
    if vpk <= 0.0:
        return 0.0
    x = KP * (1.0 / MU + (vgk + VCT) / sqrt(KVB + vpk * vpk))
    softplus = max(x, 0.0) + log1p(exp(-abs(x)))
    e1 = (vpk / KP) * softplus
    return 2.0 * max(e1, 0.0) ** EX / KG1


def bisect(fn, lo, hi, iterations=120):
    flo, fhi = fn(lo), fn(hi)
    if flo * fhi > 0.0:
        raise ValueError("Q-point root is not bracketed")
    for _ in range(iterations):
        mid = (lo + hi) / 2.0
        fm = fn(mid)
        if flo * fm <= 0.0:
            hi, fhi = mid, fm
        else:
            lo, flo = mid, fm
    return (lo + hi) / 2.0


def solve(bplus, vref, rk, load_faulted):
    r_eq = 1.0 / (1.0 / rk + (1.0 / (RLOAD + RISO) if load_faulted else 0.0))
    ia = bisect(
        lambda current: triode_current(bplus-current*r_eq, vref-current*r_eq)-current,
        1e-10, 0.20
    )
    vk = ia * r_eq
    vpk = bplus - vk
    vgk = vref - vk
    vout = vk * RLOAD / (RLOAD + RISO) if load_faulted else 0.0
    iload = vout / RLOAD
    return dict(ia=ia, vk=vk, vpk=vpk, vgk=vgk,
                pa=vpk*ia, prk=vk*vk/rk, vout=vout, iload=iload,
                pload=vout*iload)


def main():
    rows = []
    for b, v, r in product(BPLUS, VREF, RK):
        normal = solve(b, v, r, False)
        fault = solve(b, v, r, True)
        rows.append((b, v, r, normal, fault))
    for label, key, scale, unit in (
        ("Section current", "ia", 1e3, "mA"),
        ("Plate dissipation", "pa", 1.0, "W"),
        ("RCA DC voltage", "vout", 1.0, "V"),
        ("RCA load current", "iload", 1e3, "mA"),
        ("RCA load power", "pload", 1.0, "W"),
        ("Cathode resistor power", "prk", 1.0, "W"),
    ):
        vals = [row[4][key] for row in rows]
        print(f"{label}: {min(vals)*scale:.6f} .. {max(vals)*scale:.6f} {unit}")
    worst = max(rows, key=lambda row: row[4]["pa"])
    print("Worst plate-dissipation corner:")
    print(f"  B+={worst[0]:.1f} V, Vref={worst[1]:.4f} V, Rk={worst[2]:.1f} ohm")
    print(f"  normal Ia={worst[3]['ia']*1e3:.4f} mA, "
          f"Pa={worst[3]['pa']:.4f} W")
    print(f"  fault Ia={worst[4]['ia']*1e3:.4f} mA, "
          f"Pa={worst[4]['pa']:.4f} W, RCA DC={worst[4]['vout']:.4f} V")
    print(f"  conservative working plate limit={RPLATE_CATHODE_NOM:.2f} W")
    print("Model omits grid current, tube spread, ageing, thermal transients and PSU impedance.")
    print("No relay threshold, trip time, fuse or safety design is selected.")


if __name__ == "__main__":
    main()
