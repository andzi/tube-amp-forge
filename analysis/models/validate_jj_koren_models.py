#!/usr/bin/env python3
"""Check curated JJ Koren triode models against published typical points.

The current law is the Koren triode equation used by the source library.
This script is an analytical model check, not an LTspice simulation. Common-cathode stage calculations use V(plate,cathode) in the Koren equation.
"""

from math import exp, log1p, sqrt


MODELS = {
    "JJ-ECC83S": dict(mu=98.32, ex=1.456, kg1=1722.8, kp=749.41, kvb=131.2, vct=0.5),
    "JJ-E88CC": dict(mu=35.56, ex=1.134, kg1=196.7, kp=278.19, kvb=300.0, vct=0.0),
    "JJ-ECC99": dict(mu=23.21, ex=1.482, kg1=460.3, kp=178.32, kvb=300.0, vct=0.0),
}


def softplus(x):
    return max(x, 0.0) + log1p(exp(-abs(x)))


def current(vpk, vgk, m):
    if vpk <= 0:
        return 0.0
    e1 = vpk / m["kp"] * softplus(
        m["kp"] * (1.0 / m["mu"] + (vgk + m["vct"]) / sqrt(m["kvb"] + vpk * vpk))
    )
    return 2.0 * max(e1, 0.0) ** m["ex"] / m["kg1"]


def small_signal(vpk, vgk, m, step=1e-3):
    ip = current(vpk, vgk, m)
    gm = (current(vpk, vgk + step, m) - current(vpk, vgk - step, m)) / (2 * step)
    gp = (current(vpk + step, vgk, m) - current(vpk - step, vgk, m)) / (2 * step)
    rp = 1.0 / gp
    return ip, gm, rp, gm * rp


def bisect(fn, lo, hi, iterations=120):
    flo = fn(lo)
    fhi = fn(hi)
    if flo * fhi > 0:
        raise ValueError("Root not bracketed")
    for _ in range(iterations):
        mid = (lo + hi) / 2.0
        fm = fn(mid)
        if flo * fm <= 0:
            hi, fhi = mid, fm
        else:
            lo, flo = mid, fm
    return (lo + hi) / 2.0


def solve_common_cathode(vb, ra, rk, model):
    def residual(i):
        vp = vb - i * ra
        vk = i * rk
        return current(vp - vk, -vk, model) - i
    i = bisect(residual, 1e-8, 0.01)
    vp, vk = vb - i * ra, i * rk
    ip, gm, rp, mu = small_signal(vp - vk, -vk, model)
    return dict(i=i, vp=vp, vk=vk, vpk=vp-vk, ip=ip, gm=gm, rp=rp, mu=mu,
                pd=(vp-vk)*i)


def solve_cathode_follower(vb, vg, rk, model):
    def residual(i):
        vk = i * rk
        return current(vb-vk, vg-vk, model) - i
    i = bisect(residual, 1e-8, 0.03)
    vk = i * rk
    ip, gm, rp, mu = small_signal(vb-vk, vg-vk, model)
    return dict(i=i, vk=vk, vgk=vg-vk, vpk=vb-vk, gm=gm, rp=rp, mu=mu,
                pd=(vb-vk)*i, rk_power=vk*vk/rk, rout=1.0/gm)


def main():
    typical = {
        "JJ-ECC83S": (250.0, -2.0, 1.2e-3, 1.6e-3, 62.5e3, 100.0),
        "JJ-E88CC": (90.0, -1.3, 15.0e-3, 12.5e-3, 2.6e3, 33.0),
        "JJ-ECC99": (150.0, -4.0, 18.0e-3, 9.5e-3, 2.3e3, 22.0),
    }
    print("Model vs JJ published typical-point screen (analytical Koren equation)")
    for name, (vpk, vgk, ref_i, ref_gm, ref_rp, ref_mu) in typical.items():
        ip, gm, rp, mu = small_signal(vpk, vgk, MODELS[name])
        print(f"{name}:")
        print(f"  Ia {ip*1e3:.3f} mA vs {ref_i*1e3:.3f} mA ({(ip/ref_i-1)*100:+.1f}%)")
        print(f"  gm {gm*1e3:.3f} mA/V vs {ref_gm*1e3:.3f} mA/V ({(gm/ref_gm-1)*100:+.1f}%)")
        print(f"  rp {rp/1e3:.3f} kOhm vs {ref_rp/1e3:.3f} kOhm ({(rp/ref_rp-1)*100:+.1f}%)")
        print(f"  mu {mu:.2f} vs {ref_mu:.2f} ({(mu/ref_mu-1)*100:+.1f}%)")

    print("\nCandidate MM ECC83S stages (250 V B+, 1.5 kOhm cathode resistor):")
    q1 = solve_common_cathode(250.0, 100e3, 1.5e3, MODELS["JJ-ECC83S"])
    q2 = solve_common_cathode(250.0, 68e3, 1.5e3, MODELS["JJ-ECC83S"])
    for label, q in [("First stage, 100 kOhm plate resistor", q1),
                     ("Second stage, 68 kOhm plate resistor", q2)]:
        print(f"  {label}: Ia={q['i']*1e3:.3f} mA, Va={q['vp']:.1f} V, Vk={q['vk']:.2f} V, "
              f"Vpk={q['vpk']:.1f} V, Pd={q['pd']*1e3:.1f} mW")

    print("\nCandidate E88CC followers (180 V rail, 80 V grid reference, 6.8 kOhm cathode resistor):")
    qf = solve_cathode_follower(180.0, 80.0, 6.8e3, MODELS["JJ-E88CC"])
    print(f"  Ia={qf['i']*1e3:.3f} mA, Vk={qf['vk']:.2f} V, Vgk={qf['vgk']:.2f} V, "
          f"Vpk={qf['vpk']:.2f} V, gm={qf['gm']*1e3:.3f} mA/V, "
          f"Rout~{qf['rout']:.1f} Ohm, Pd={qf['pd']:.3f} W, Rk={qf['rk_power']:.3f} W")


if __name__ == "__main__":
    main()
