#!/usr/bin/env python3
"""ECC99 cathode-resistor short sensitivity; flags positive-grid model invalidity."""
from math import exp, log1p, sqrt

MU, EX, KG1, KP, KVB, VCT = 23.21, 1.482, 460.3, 178.32, 300.0, 0.0
BPLUS = 250.0
VREF = 96.4099318468


def triode_current(vpk, vgk):
    if vpk <= 0.0:
        return 0.0
    x = KP * (1.0/MU + (vgk+VCT)/sqrt(KVB+vpk*vpk))
    softplus = max(x, 0.0) + log1p(exp(-abs(x)))
    e1 = vpk/KP*softplus
    return 2.0*max(e1,0.0)**EX/KG1


def bisect(fn, lo, hi):
    flo, fhi = fn(lo), fn(hi)
    if flo*fhi > 0:
        raise ValueError("root not bracketed")
    for _ in range(120):
        mid=(lo+hi)/2
        fm=fn(mid)
        if flo*fm<=0:
            hi,fhi=mid,fm
        else:
            lo,flo=mid,fm
    return (lo+hi)/2


def main():
    for rk in (5600.0, 1000.0, 100.0):
        ia=bisect(lambda i:triode_current(BPLUS-i*rk,VREF-i*rk)-i,1e-10,2.0)
        vk=ia*rk
        vpk=BPLUS-vk
        vgk=VREF-vk
        pa=vpk*ia
        prk=vk*vk/rk
        validity="POSITIVE-GRID: model omits grid current; current is not design-valid" if vgk>=0 else "negative-grid model region"
        print(f"Rk={rk:.1f} ohm: Ia={ia*1e3:.4f} mA, Vk={vk:.4f} V, "
              f"Vgk={vgk:.4f} V, Pa={pa:.4f} W, PRk={prk:.4f} W")
        print("  "+validity)
    print("The 1 kohm and 100 ohm cases are partial-short sensitivity points,")
    print("not predictions for a hard short. No fuse rating is derived.")


if __name__ == "__main__":
    main()
