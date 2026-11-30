#!/usr/bin/env python3
"""Small-signal ECC88 differential-pair mismatch screen.

Analytical 3-node modified-nodal solution; NOT SPICE and NOT a validated
tube model. Uses local gm/rp, resistive plate loads, and a real tail impedance.
All voltages are small-signal volts and all impedances are ohms.
"""

from math import log10


def solve_3x3(a, b):
    """Gaussian elimination with partial pivoting for a 3x3 system."""
    m = [list(row) + [rhs] for row, rhs in zip(a, b)]
    for col in range(3):
        pivot = max(range(col, 3), key=lambda row: abs(m[row][col]))
        if abs(m[pivot][col]) < 1e-30:
            raise ArithmeticError("singular nodal matrix")
        m[col], m[pivot] = m[pivot], m[col]
        scale = m[col][col]
        m[col] = [value / scale for value in m[col]]
        for row in range(3):
            if row == col:
                continue
            factor = m[row][col]
            m[row] = [m[row][j] - factor * m[col][j] for j in range(4)]
    return [m[row][3] for row in range(3)]


def solve_pair(gm1, rp1, ra1, gm2, rp2, ra2, ztail, vg1, vg2):
    """Return (vplate1, vplate2, vcathode) for the linearized pair."""
    gp1, gp2 = 1.0 / rp1, 1.0 / rp2
    matrix = [
        [1.0 / ra1 + gp1, 0.0, -(gm1 + gp1)],
        [0.0, 1.0 / ra2 + gp2, -(gm2 + gp2)],
        [gp1, gp2, -(gm1 + gp1 + gm2 + gp2 + 1.0 / ztail)],
    ]
    rhs = [
        -gm1 * vg1,
        -gm2 * vg2,
        -gm1 * vg1 - gm2 * vg2,
    ]
    return solve_3x3(matrix, rhs)


def cmrr_db(gm1, rp1, ra1, gm2, rp2, ra2, ztail):
    # 1 V common-mode input and 1 V differential input (±0.5 V).
    common = solve_pair(gm1, rp1, ra1, gm2, rp2, ra2, ztail, 1.0, 1.0)
    differential = solve_pair(
        gm1, rp1, ra1, gm2, rp2, ra2, ztail, 0.5, -0.5
    )
    vcm_to_diff = common[0] - common[1]
    vd_to_diff = differential[0] - differential[1]
    if abs(vcm_to_diff) < 1e-18:
        return float("inf"), vcm_to_diff, vd_to_diff
    return 20.0 * log10(abs(vd_to_diff / vcm_to_diff)), vcm_to_diff, vd_to_diff


def mismatch_limit(target_db, parameter, gm, rp, ra, ztail=122_600.0):
    """Return symmetric +/- mismatch around nominal giving target CMRR."""
    def evaluate(delta):
        if parameter == "gm":
            values = (gm * (1 + delta), rp, ra, gm * (1 - delta), rp, ra)
        elif parameter == "rp":
            values = (gm, rp * (1 + delta), ra, gm, rp * (1 - delta), ra)
        elif parameter == "ra":
            values = (gm, rp, ra * (1 + delta), gm, rp, ra * (1 - delta))
        else:
            raise ValueError("parameter must be gm, rp or ra")
        return cmrr_db(*values, ztail)[0]
    low, high = 0.0, 0.5
    if evaluate(high) >= target_db:
        return None
    for _ in range(80):
        delta = (low + high) / 2.0
        if evaluate(delta) >= target_db:
            low = delta
        else:
            high = delta
    return (low + high) / 2.0

def main():
    gm = 9.745e-3       # S, JJ E88CC Koren local value at candidate point
    rp = 3497.0         # ohm, same Koren local point
    ra = 10_000.0       # ohm, proposed plate load
    cases = {
        "matched": (gm, rp, ra, gm, rp, ra),
        "plate loads +/-1%": (gm, rp, 10_100.0, gm, rp, 9_900.0),
        "gm +/-1%": (gm * 1.01, rp, ra, gm * 0.99, rp, ra),
        "gm +/-5%": (gm * 1.05, rp, ra, gm * 0.95, rp, ra),
        "rp +/-5%": (gm, rp * 1.05, ra, gm, rp * 0.95, ra),
        "plate +/-1%, gm +/-1%": (
            gm * 1.01, rp, 10_100.0, gm * 0.99, rp, 9_900.0
        ),
    }
    for ztail in (125.0, 51_300.0, 122_600.0, 135_900.0, 500_000.0):
        print(f"\nTail impedance = {ztail:,.0f} ohm")
        for label, values in cases.items():
            db, vcm, vd = cmrr_db(*values, ztail)
            result = "ideal (matched)" if db == float("inf") else f"{db:8.2f} dB"
            print(f"{label:27s} {result:>16s}  Vcm->Vdiff={vcm:+.6g} V")
    print("\\nSymmetric +/- single-parameter mismatch limits at 122.6 kΩ:")
    for target in (60.0, 70.0, 80.0):
        limits = {}
        for name in ("gm", "rp", "ra"):
            value = mismatch_limit(target, name, gm, rp, ra)
            limits[name] = ">50%" if value is None else "+/-{:.4f}%".format(100.0 * value)
        print("{} dB: gm {}, rp {}, Ra {}".format(target, limits["gm"], limits["rp"], limits["ra"]))


if __name__ == "__main__":
    main()
