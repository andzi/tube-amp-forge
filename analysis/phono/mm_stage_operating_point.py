#!/usr/bin/env python3
"""Preliminary MM phono operating-point and small-signal gain calculation.

Uses the Koren equation and parameter sets in simulation/models/JJ_Triodes_Koren.lib.
This is an analytical calculation, not LTspice, a nonlinear transient simulation,
or a physical measurement. The Koren models must be validated against JJ curves.
"""

from cmath import log, sqrt
from math import exp, log1p, pi, sqrt as msqrt, log10


MODELS = {
    "JJ-ECC83S": dict(mu=98.32, ex=1.456, kg1=1722.8, kp=749.41, kvb=131.2, vct=0.5,
                      ccg=2.3e-12, cgp=2.4e-12, ccp=0.9e-12),
    "JJ-E88CC": dict(mu=35.56, ex=1.134, kg1=196.7, kp=278.19, kvb=300.0, vct=0.0,
                     ccg=3.7e-12, cgp=2.3e-12, ccp=2.2e-12),
}


def softplus(x):
    return max(x, 0.0) + log1p(exp(-abs(x)))


def current(vpk, vgk, m):
    if vpk <= 0:
        return 0.0
    e1 = vpk / m["kp"] * softplus(
        m["kp"] * (1.0 / m["mu"] + (vgk + m["vct"]) / msqrt(m["kvb"] + vpk * vpk))
    )
    return 2.0 * max(e1, 0.0) ** m["ex"] / m["kg1"]


def small_signal(vpk, vgk, m, step=1e-3):
    ip = current(vpk, vgk, m)
    gm = (current(vpk, vgk + step, m) - current(vpk, vgk - step, m)) / (2 * step)
    gp = (current(vpk + step, vgk, m) - current(vpk - step, vgk, m)) / (2 * step)
    return ip, gm, 1.0 / gp, gm / gp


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


def solve_cc(vb, ra, rk, model):
    def residual(i):
        vp = vb - i * ra
        vk = i * rk
        return current(vp - vk, -vk, model) - i
    i = bisect(residual, 1e-8, 0.01)
    vp, vk = vb - i * ra, i * rk
    ip, gm, rp, mu = small_signal(vp - vk, -vk, model)
    return dict(i=i, vp=vp, vk=vk, vpk=vp-vk, gm=gm, rp=rp, mu=mu,
                pd=(vp-vk)*i)


def solve_cf(vb, vg, rk, model):
    def residual(i):
        vk = i * rk
        return current(vb-vk, vg-vk, model) - i
    i = bisect(residual, 1e-8, 0.03)
    vk = i * rk
    ip, gm, rp, mu = small_signal(vb-vk, vg-vk, model)
    return dict(i=i, vk=vk, vgk=vg-vk, vpk=vb-vk, gm=gm, rp=rp, mu=mu,
                pd=(vb-vk)*i, rk_power=vk*vk/rk, rout=1.0/gm)


def cc_gain(gm, rp, ra, rl, rk, ck, freq):
    s = 1j * 2.0 * pi * freq
    zk = 1.0 / (1.0 / rk + s * ck) if ck > 0 else complex(rk, 0.0)
    yk = 1.0 / zk
    a11 = 1.0 / ra + 1.0 / rl + 1.0 / rp
    a12 = -1.0 / rp - gm
    a21 = -1.0 / rp
    a22 = yk + 1.0 / rp + gm
    b1, b2 = -gm, gm
    det = a11 * a22 - a12 * a21
    vp = (b1 * a22 - a12 * b2) / det
    # Cathode voltage is not needed for the gain, but the full solution is retained.
    return vp


def parallel(a, b):
    return 1.0 / (1.0 / a + 1.0 / b)


def riaa_zin(freq=1000.0):
    s = 1j * 2.0 * pi * freq
    zc1 = 1.0 / (s * 293e-9)
    zc2 = 1.0 / (s * 100e-9)
    z_branch = parallel(806.0, zc2) + zc1
    z_grid = parallel(1e6, 1.0 / (s * 170e-12))
    z_output = 1.0 / (s * 2.2e-6)
    z_load = z_output + z_grid
    z_parallel = parallel(z_branch, z_load)
    return 1.0 / (s * 22e-6) + 10.2e3 + z_parallel


def riaa_transfer(freq=1000.0):
    s = 1j * 2.0 * pi * freq
    w = 2.0 * pi * freq
    zc1 = 1.0 / (s * 293e-9)
    zc2 = 1.0 / (s * 100e-9)
    z_branch = parallel(806.0, zc2) + zc1
    z_grid = parallel(1e6, 1.0 / (s * 170e-12))
    z_output = 1.0 / (s * 2.2e-6)
    z_load = z_output + z_grid
    z_parallel = parallel(z_branch, z_load)
    # The preceding follower_gain() already includes loading by riaa_zin().
    # Therefore this transfer starts at the actual loaded RIAA input node;
    # do not insert the follower's ~90 ohm output resistance a second time.
    z_input_cap = 1.0 / (s * 22e-6)
    v_node = z_parallel / (z_input_cap + 10.2e3 + z_parallel)
    return v_node * z_grid / (z_output + z_grid)


def db(x):
    from math import log10
    return 20.0 * log10(abs(x))


def follower_gain(q, rk, load):
    return q["gm"] / (q["gm"] + 1.0/q["rp"] + 1.0/rk + 1.0/load)


def main():
    e88 = MODELS["JJ-E88CC"]
    ecc83 = MODELS["JJ-ECC83S"]

    # Input E88CC: 250 V B+, 100 kOhm plate resistor, 1.5 kOhm unbypassed cathode.
    q_in = solve_cc(250.0, 100e3, 1.5e3, e88)
    av_in = cc_gain(q_in["gm"], q_in["rp"], 100e3, 1e6, 1.5e3, 0.0, 1000.0)
    cin_miller = e88["ccg"] + e88["cgp"] * (1.0 + abs(av_in))

    # Interstage E88CC cathode follower: 180 V rail, 80 V grid reference, 6.8 kOhm cathode.
    q_if = solve_cf(180.0, 80.0, 6.8e3, e88)
    zin_riaa = riaa_zin()
    av_if = follower_gain(q_if, 6.8e3, abs(zin_riaa))

    # Post-RIAA ECC83S gain stage: 250 V, 180 kOhm plate, 1.5 kOhm cathode,
    # 470 uF cathode bypass.
    q_gain = solve_cc(250.0, 180e3, 1.5e3, ecc83)
    av_gain = cc_gain(q_gain["gm"], q_gain["rp"], 180e3, 1e6, 1.5e3, 470e-6, 1000.0)

    # Final ECC83S cathode follower: 250 V plate, 80 V grid reference, 40.2 kOhm cathode.
    q_out = solve_cf(250.0, 80.0, 40.2e3, ecc83)
    av_out = follower_gain(q_out, 40.2e3, 100e3)

    h_riaa = riaa_transfer()
    total_db = db(av_in) + db(av_if) + db(h_riaa) + db(av_gain) + db(av_out)
    phono_out = 5.5e-3 * 10.0 ** (total_db / 20.0)
    system_out = phono_out * 10.0 ** (10.0 / 20.0)

    input_load = parallel(49.3e3, 1e6)

    print("Preliminary MM phono stage — analytical Koren-model calculation")
    print(f"Input load: 49.3 kOhm || 1 MOhm = {input_load/1e3:.2f} kOhm")
    print(f"E88CC input-stage gain: {db(av_in):.3f} dB; Miller Cin estimate: {cin_miller*1e12:.1f} pF")
    print(f"  Q: Ia={q_in['i']*1e3:.3f} mA, Va={q_in['vp']:.2f} V, Vk={q_in['vk']:.2f} V, "
          f"Vpk={q_in['vpk']:.2f} V, Pd={q_in['pd']:.3f} W")
    print(f"E88CC interstage follower: Ia={q_if['i']*1e3:.3f} mA, Vk={q_if['vk']:.2f} V, "
          f"Vgk={q_if['vgk']:.2f} V, Vpk={q_if['vpk']:.2f} V, gm={q_if['gm']*1e3:.3f} mA/V, "
          f"Rout~{q_if['rout']:.1f} Ohm, Pd={q_if['pd']:.3f} W, Rk power={q_if['rk_power']:.3f} W")
    print(f"  RIAA input impedance at 1 kHz: {abs(zin_riaa):.1f} Ohm; follower gain {db(av_if):.3f} dB")
    print(f"RIAA network absolute transfer at 1 kHz: {db(h_riaa):.3f} dB")
    print(f"ECC83S post-RIAA gain stage: gain={db(av_gain):.3f} dB, Ia={q_gain['i']*1e3:.3f} mA, "
          f"Va={q_gain['vp']:.2f} V, Vk={q_gain['vk']:.2f} V, Vpk={q_gain['vpk']:.2f} V, "
          f"Pd={q_gain['pd']:.3f} W")
    print(f"ECC83S final follower: Ia={q_out['i']*1e3:.3f} mA, Vk={q_out['vk']:.2f} V, "
          f"Vgk={q_out['vgk']:.2f} V, Vpk={q_out['vpk']:.2f} V, gm={q_out['gm']*1e3:.3f} mA/V, "
          f"Rout~{q_out['rout']:.1f} Ohm, Pd={q_out['pd']:.3f} W")
    print(f"  Final follower gain into 100 kOhm: {db(av_out):.3f} dB")
    print(f"Total phono gain at 1 kHz: {total_db:.3f} dB")
    print(f"At 5.5 mV cartridge output: phono output={phono_out:.3f} V RMS; "
          f"with +10 dB line gain={system_out:.3f} V RMS")
    i_stereo = 2.0 * (q_in['i'] + q_if['i'] + q_gain['i'] + q_out['i'])
    print(f"Phono B+ current, stereo: {i_stereo*1e3:.2f} mA (four triode sections per channel total)")


if __name__ == "__main__":
    main()
