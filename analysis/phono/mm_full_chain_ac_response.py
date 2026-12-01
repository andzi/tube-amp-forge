#!/usr/bin/env python3
"""Small-signal MM phono-chain AC response with cartridge R-L loading.

Uses Koren-model DC operating points and small-signal gm/rp, a complex
N1 RIAA network, the actual loaded-node RIAA reference plane, and a
first-order Miller input-capacitance estimate. No tube interelectrode
capacitances are explicitly included in the stage MNA; the input triode's
Miller capacitance is represented as a shunt at its grid.

This is an analytical linear screen, not SPICE or measurement.
"""
from math import log10, pi, sqrt, log1p, exp


E88 = {"mu": 35.56, "ex": 1.134, "kg1": 196.7, "kp": 278.19,
       "kvb": 300.0, "vct": 0.0}
ECC83 = {"mu": 98.32, "ex": 1.456, "kg1": 1722.8, "kp": 749.41,
         "kvb": 131.2, "vct": 0.5}

def softplus(x):
    return max(x, 0.0) + log1p(exp(-abs(x)))


def triode_current(vpk, vgk, model):
    if vpk <= 0.0:
        return 0.0
    e1 = vpk / model["kp"] * softplus(
        model["kp"] * (1.0 / model["mu"]
        + (vgk + model["vct"]) / sqrt(model["kvb"] + vpk * vpk))
    )
    return 2.0 * max(e1, 0.0) ** model["ex"] / model["kg1"]


def bisect(fn, lo, hi, iterations=120):
    flo, fhi = fn(lo), fn(hi)
    if flo * fhi > 0.0:
        raise ValueError("Operating-point current root is not bracketed")
    for _ in range(iterations):
        mid = 0.5 * (lo + hi)
        fm = fn(mid)
        if flo * fm <= 0.0:
            hi, fhi = mid, fm
        else:
            lo, flo = mid, fm
    return 0.5 * (lo + hi)


def parallel(*z):
    return 1.0 / sum(1.0 / x for x in z)


def solve_cc(vb, ra, rk, model):
    def residual(i):
        vp, vk = vb - i * ra, i * rk
        return triode_current(vp - vk, -vk, model) - i
    i = bisect(residual, 1e-10, 0.01)
    vp, vk = vb - i * ra, i * rk
    return {"i": i, "vp": vp, "vk": vk, "vpk": vp-vk, "vgk": -vk}


def solve_cf(vb, vg, rk, model, hi=0.03):
    def residual(i):
        vk = i * rk
        return triode_current(vb - vk, vg - vk, model) - i
    i = bisect(residual, 1e-10, hi)
    vk = i * rk
    return {"i": i, "vp": vb, "vk": vk, "vpk": vb-vk, "vgk": vg-vk}


def small_signal(q, model, step=1e-3):
    vpk, vgk = q["vpk"], q["vgk"]
    gm = (triode_current(vpk, vgk+step, model)
          - triode_current(vpk, vgk-step, model)) / (2.0*step)
    gp = (triode_current(vpk+step, vgk, model)
          - triode_current(vpk-step, vgk, model)) / (2.0*step)
    return gm, 1.0/gp


def cc_gain(gm, rp, ra, rl, rk, ck, f):
    s = 1j * 2.0*pi*f
    zk = 1.0 / (1.0/rk + s*ck) if ck > 0.0 else complex(rk, 0.0)
    yk = 1.0 / zk
    a11 = 1.0/ra + 1.0/rl + 1.0/rp
    a12 = -1.0/rp - gm
    a21 = -1.0/rp
    a22 = yk + 1.0/rp + gm
    b1, b2 = -gm, gm
    det = a11*a22 - a12*a21
    return (b1*a22 - a12*b2) / det


def follower_gain(gm, rp, rk, zload):
    return gm / (gm + 1.0/rp + 1.0/rk + 1.0/zload)


def riaa_zin(f):
    s = 1j*2.0*pi*f
    zc1, zc2 = 1.0/(s*293e-9), 1.0/(s*100e-9)
    zbranch = parallel(806.0, zc2) + zc1
    zgrid = parallel(1e6, 1.0/(s*170e-12))
    zout = 1.0/(s*2.2e-6)
    zload = zout + zgrid
    zparallel = parallel(zbranch, zload)
    return 1.0/(s*22e-6) + 10.2e3 + zparallel


def riaa_node_to_grid(f):
    s = 1j*2.0*pi*f
    zc1, zc2 = 1.0/(s*293e-9), 1.0/(s*100e-9)
    zbranch = parallel(806.0, zc2) + zc1
    zgrid = parallel(1e6, 1.0/(s*170e-12))
    zout = 1.0/(s*2.2e-6)
    zload = zout + zgrid
    zparallel = parallel(zbranch, zload)
    zinput = 1.0/(s*22e-6)
    vnode = zparallel / (zinput + 10.2e3 + zparallel)
    return vnode * zgrid / (zout + zgrid)


def ideal_riaa(f):
    s = 1j*2.0*pi*f
    h = (1.0+s*318e-6)/((1.0+s*3180e-6)*(1.0+s*75e-6))
    s1 = 1j*2.0*pi*1000.0
    h1 = (1.0+s1*318e-6)/((1.0+s1*3180e-6)*(1.0+s1*75e-6))
    return h/h1


Q1 = solve_cc(250.0, 100e3, 1.5e3, E88)
Q2 = solve_cf(180.0, 80.0, 6.8e3, E88)
Q3 = solve_cc(250.0, 180e3, 1.5e3, ECC83)
Q4 = solve_cf(250.0, 80.0, 40.2e3, ECC83)
GM1, RP1 = small_signal(Q1, E88)
GM2, RP2 = small_signal(Q2, E88)
GM3, RP3 = small_signal(Q3, ECC83)
GM4, RP4 = small_signal(Q4, ECC83)
AV1_1K = cc_gain(GM1, RP1, 100e3, 1e6+1.0/(1j*2*pi*1000*22e-6),
                 1.5e3, 0.0, 1000.0)
CM_JJ_PF = 3.1 + 1.4*(1.0 + abs(AV1_1K))
CM_KOREN_PF = 3.7 + 2.3*(1.0 + abs(AV1_1K))


def stage_transfer(f, output_load_ohm=100e3):
    s = 1j*2.0*pi*f
    load1 = 1e6 + 1.0/(s*22e-6)
    a1 = cc_gain(GM1, RP1, 100e3, load1, 1.5e3, 0.0, f)
    a2 = follower_gain(GM2, RP2, 6.8e3, riaa_zin(f))
    hr = riaa_node_to_grid(f)
    load3 = 1e6 + 1.0/(s*22e-6)
    a3 = cc_gain(GM3, RP3, 180e3, load3, 1.5e3, 470e-6, f)
    load4 = 1.0/(s*22e-6) + output_load_ohm
    a4 = follower_gain(GM4, RP4, 40.2e3, load4)
    output_coupling = output_load_ohm/load4
    return a1*a2*hr*a3*a4*output_coupling


def cartridge_to_grid1(f, cmiller_pf, cable_pf, source_r=1300.0, source_l=0.700):
    s = 1j*2.0*pi*f
    zsource = source_r + s*source_l
    zgrid = parallel(1e6, 1.0/(s*cmiller_pf*1e-12))
    zbranch = 1.0/(s*2.2e-6) + zgrid
    c_connector = (50.0+cable_pf)*1e-12
    znode = parallel(49.3e3, 1.0/(s*c_connector), zbranch)
    vnode = znode/(zsource+znode)
    return vnode*zgrid/(1.0/(s*2.2e-6)+zgrid)


def db(x):
    return 20.0*log10(abs(x))


def main():
    frequencies = [10.0*(50000.0/10.0)**(i/30000.0) for i in range(30001)]
    for output_load in (100e3, 50e3):
        h1k = stage_transfer(1000.0, output_load)
        gain_db = db(h1k)
        errors = [db(stage_transfer(f, output_load)/h1k/ideal_riaa(f))
                  for f in frequencies]
        imax = max(range(len(errors)), key=errors.__getitem__)
        imin = min(range(len(errors)), key=errors.__getitem__)
        print(f"\\nQ4 output load: {output_load/1e3:.1f} kOhm")
        print(f"Small-signal phono gain at 1 kHz: {gain_db:.6f} dB")
        print(f"RIAA stage normalized error, 10 Hz-50 kHz: "
              f"{min(errors):.6f} to {max(errors):.6f} dB")
        print(f"Maximum at {frequencies[imax]:.3f} Hz; minimum at {frequencies[imin]:.3f} Hz")
        print(f"Input-stage gain at 1 kHz: {db(AV1_1K):.6f} dB")
        print(f"First-order Miller estimates: JJ typical {CM_JJ_PF:.3f} pF; "
              f"Koren model {CM_KOREN_PF:.3f} pF")

        for f in (10, 20, 50, 100, 1000, 10000, 20000, 50000):
            rel = db(stage_transfer(f, output_load)/h1k)
            ideal = db(ideal_riaa(f))
            print(f"Stage response {f:6.0f} Hz: {rel:+.5f} dB; "
                  f"ideal RIAA {ideal:+.5f} dB; error {rel-ideal:+.5f} dB")

        print("\\n2M Red cartridge source loading; normalized to 1 kHz")
        for cm, label in ((CM_JJ_PF, "JJ typical"), (CM_KOREN_PF, "Koren")):
            cable_rows = []
            print(label)
            for ctotal in (150.0, 200.0, 250.0, 300.0):
                cable = ctotal - 50.0 - cm
                h1 = cartridge_to_grid1(1000.0, cm, cable)
                rows = []
                for f in (10000.0, 20000.0):
                    hs = cartridge_to_grid1(f, cm, cable)/h1
                    ht = hs*stage_transfer(f, output_load)/h1k
                    rows.append((db(hs), db(ht)))
                print(f"  Ctotal={ctotal:.0f} pF, cable={cable:.2f} pF, "
                      f"10 kHz cartridge={rows[0][0]:+.3f} dB total={rows[0][1]:+.3f} dB, "
                      f"20 kHz cartridge={rows[1][0]:+.3f} dB total={rows[1][1]:+.3f} dB")


if __name__ == "__main__":
    main()
