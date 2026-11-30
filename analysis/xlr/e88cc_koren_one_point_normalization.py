#!/usr/bin/env python3
"""One-point current-normalization sensitivity for the JJ E88CC Koren model.

This is an analytical Koren-equation calculation, not SPICE. The adjusted
KG1 is fitted only to JJ's published 15 mA typical point at Va=90 V,
Vg=-1.3 V. It is not a curve fit or model validation.
Dependencies: Python 3, SciPy.
"""
from math import exp, log1p, sqrt

from scipy.optimize import brentq

BASE = dict(mu=35.56, ex=1.134, kg1=196.7, kp=278.19,
            kvb=300.0, vct=0.0)
JJ_TYPICAL = dict(vpk=90.0, vgk=-1.3, ia=15e-3,
                  gm=12.5e-3, rp=2.6e3, mu=33.0)
BPLUS = 180.0
RA = 10e3
RK = 10e3
TAIL = 16.2272e-3


def softplus(x):
    return max(x, 0.0) + log1p(exp(-abs(x)))


def current(vpk, vgk, m):
    if vpk <= 0.0:
        return 0.0
    e1 = vpk / m["kp"] * softplus(
        m["kp"] * (1.0 / m["mu"] +
                   (vgk + m["vct"]) / sqrt(m["kvb"] + vpk * vpk))
    )
    return 2.0 * max(e1, 0.0) ** m["ex"] / m["kg1"]


def small_signal(vpk, vgk, m, step=1e-4):
    ia = current(vpk, vgk, m)
    gm = (current(vpk, vgk + step, m) -
          current(vpk, vgk - step, m)) / (2.0 * step)
    gp = (current(vpk + step, vgk, m) -
          current(vpk - step, vgk, m)) / (2.0 * step)
    rp = 1.0 / gp
    return ia, gm, rp, gm * rp


def branch_current(vg, vk, m):
    return brentq(
        lambda i: current(BPLUS - i * RA - vk, vg - vk, m) - i,
        1e-10, 0.03
    )


def solve_candidate(m):
    vk_pair = brentq(
        lambda vk: 2.0 * branch_current(0.0, vk, m) - TAIL,
        0.0, 10.0
    )
    ipair = branch_current(0.0, vk_pair, m)
    vplate = BPLUS - ipair * RA
    pair = dict(vk=vk_pair, ip=ipair, vp=vplate,
                vpk=vplate - vk_pair,
                pd=(vplate - vk_pair) * ipair,
                local=small_signal(vplate - vk_pair, -vk_pair, m))

    vk_follower = brentq(
        lambda vk: current(BPLUS - vk, vplate - vk, m) - vk / RK,
        0.0, 170.0
    )
    ifollower = vk_follower / RK
    follower = dict(vk=vk_follower, i=ifollower,
                    vpk=BPLUS - vk_follower,
                    vgk=vplate - vk_follower,
                    pd=(BPLUS - vk_follower) * ifollower,
                    rk_power=vk_follower * vk_follower / RK,
                    local=small_signal(BPLUS - vk_follower,
                                       vplate - vk_follower, m))
    return pair, follower


def report(label, model):
    print(f"\n{label}")
    ia, gm, rp, mu = small_signal(
        JJ_TYPICAL["vpk"], JJ_TYPICAL["vgk"], model
    )
    print("JJ typical point: "
          f"Ia={ia*1e3:.4f} mA, gm={gm*1e3:.4f} mA/V, "
          f"rp={rp/1e3:.4f} kOhm, mu={mu:.4f}")
    pair, follower = solve_candidate(model)
    _, gm_p, rp_p, mu_p = pair["local"]
    _, gm_f, rp_f, mu_f = follower["local"]
    print("Differential pair per triode: "
          f"Ia={pair['ip']*1e3:.4f} mA, Vk={pair['vk']:.4f} V, "
          f"Va={pair['vp']:.4f} V, Vpk={pair['vpk']:.4f} V, "
          f"Pd={pair['pd']:.4f} W, gm={gm_p*1e3:.4f} mA/V, "
          f"rp={rp_p/1e3:.4f} kOhm, mu={mu_p:.3f}")
    print("Follower per triode: "
          f"Ia={follower['i']*1e3:.4f} mA, Vk={follower['vk']:.4f} V, "
          f"Vgk={follower['vgk']:.4f} V, Vpk={follower['vpk']:.4f} V, "
          f"Pd={follower['pd']:.4f} W, RkPd={follower['rk_power']:.4f} W, "
          f"gm={gm_f*1e3:.4f} mA/V, rp={rp_f/1e3:.4f} kOhm, "
          f"mu={mu_f:.3f}")


def main():
    ia0, _, _, _ = small_signal(
        JJ_TYPICAL["vpk"], JJ_TYPICAL["vgk"], BASE
    )
    fitted = dict(BASE)
    fitted["kg1"] *= ia0 / JJ_TYPICAL["ia"]
    print("JJ E88CC one-point KG1 normalization; analytical only")
    print(f"Original KG1={BASE['kg1']:.4f}; normalized KG1={fitted['kg1']:.4f}")
    report("Original third-party Koren parameters", BASE)
    report("KG1 normalized to JJ typical-point current only", fitted)


if __name__ == "__main__":
    main()
