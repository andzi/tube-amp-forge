#!/usr/bin/env python3
"""LL1941 complete-MM-interface frequency-dependent cartridge-load sweep.

Reproduces 20 Hz and 20 kHz complex cartridge-referred loads for the six
corrected E96 networks, plus 100 pF proposed nominal and 150 pF / 300 pF total-secondary-capacitance
cases at 20 kHz. Transformer model is ideal ratio + nominal winding DCR.
"""
from math import pi

RATIOS = {
    16: {"rp": 1.6, "rs": 210.0},
    32: {"rp": 0.4, "rs": 210.0},
}
LOADS = {
    16: ((40, 12.1e3, 49.3e3), (100, 59e3, 49.3e3), (500, 147e3, None)),
    32: ((40, 287e3, 49.3e3), (100, 116e3, None), (500, 1.24e6, None)),
}
GRID_R = 1e6
COUPLING_C = 2.2e-6
GRID_C = 31.24e-12
BASE_FIXED_C = 50e-12
BASE_TOTAL_C_PF = 81.24


def parallel(a, b):
    return 1.0 / (1.0 / a + 1.0 / b)


def external_load(added, mm):
    return added if mm is None else parallel(added, mm)


def z_secondary(f, rext, total_cap_pf=BASE_TOTAL_C_PF):
    w = 2.0 * pi * f
    extra_fixed = (total_cap_pf - BASE_TOTAL_C_PF) * 1e-12
    z_grid = 1.0 / (1.0 / GRID_R + 1j * w * GRID_C)
    z_grid_branch = 1.0 / (1j * w * COUPLING_C) + z_grid
    y = 1.0 / rext + 1j * w * (BASE_FIXED_C + extra_fixed) + 1.0 / z_grid_branch
    return 1.0 / y


def z_cartridge(f, ratio, rext, total_cap_pf=BASE_TOTAL_C_PF):
    t = RATIOS[ratio]
    return t["rp"] + (t["rs"] + z_secondary(f, rext, total_cap_pf)) / ratio**2


def main():
    print("ratio,target,external_ohm,Zcart_20Hz_ohm,Zcart_20kHz_81p24pF_ohm,"
          "Zcart_20kHz_100pF_ohm,Zcart_20kHz_150pF_ohm,Zcart_20kHz_300pF_ohm")
    for ratio, rows in LOADS.items():
        for target, added, mm in rows:
            rext = external_load(added, mm)
            vals = [z_cartridge(f, ratio, rext) for f in (20.0, 20_000.0)]
            nominal100 = z_cartridge(20_000.0, ratio, rext, 100.0)
            stress150 = z_cartridge(20_000.0, ratio, rext, 150.0)
            stress300 = z_cartridge(20_000.0, ratio, rext, 300.0)
            fmt = lambda z: f"{z.real:.3f}{z.imag:+.3f}j"
            print(f"1:{ratio},{target},{rext:.6f},{fmt(vals[0])},"
                  f"{fmt(vals[1])},{fmt(nominal100)},{fmt(stress150)},{fmt(stress300)}")


if __name__ == "__main__":
    main()
