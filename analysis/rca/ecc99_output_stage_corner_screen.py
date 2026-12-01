#!/usr/bin/env python3
"""Deterministic ECC99 output-stage resistor/B+/bias sensitivity screen.

Assumptions are explicit screening envelopes, not approved tolerances or
statistical distributions. No ECC99 tube spread is included.
"""
from itertools import product
from math import sqrt
import numpy as np
from scipy.optimize import brentq

import ecc99_parallel_cathode_follower_screen as ecc

K_BPLUS = 0.05
K_RCOMMON = 0.05
K_RBALLAST = 0.01
K_RLOAD = 0.01
K_VREF = 1.0
VREF_NOM = 96.40993184680397
RCOMMON_NOM = 2800.0
RBALLAST_NOM = 22.0
RLOAD_NOM = 10000.0
BPLUS_NOM = 250.0
N_CORNER = 512
N_VERIFY = 1024
D026_THD_NOMINAL = {1.0: 0.00249445, 5.0: 0.01263093}
THD_LIMIT = {1.0: 0.010, 5.0: 0.100}
PLATE_LIMIT_PER_SECTION = 3.5  # conservative working interpretation, W


def solve_q(bplus, rcommon, rballast, vref):
    def residual(ia):
        node = 2.0 * ia * rcommon
        vk = node + ia * rballast
        return ecc.triode_current(bplus-vk, vref-vk) - ia
    ia = brentq(residual, 1e-10, 0.10)
    node = 2.0 * ia * rcommon
    vk = node + ia * rballast
    return ia, node, vk


def derivatives(vpk, vgk):
    step = 1e-4
    gm = (ecc.triode_current(vpk, vgk+step)
          - ecc.triode_current(vpk, vgk-step)) / (2.0*step)
    gp = (ecc.triode_current(vpk+step, vgk)
          - ecc.triode_current(vpk-step, vgk)) / (2.0*step)
    return gm, gp


def output_wave(grid_peak, bplus, rcommon, rballast, rload, vref,
                iq, vout_q, samples):
    phase = 2.0*np.pi*np.arange(samples)/samples
    grid = vref + grid_peak*np.sin(phase)
    output = np.empty(samples)
    cathode = np.empty(samples)
    current = np.empty(samples)
    conductance = 1.0/rcommon + 1.0/rload
    for index, vg in enumerate(grid):
        def residual(ia):
            node = (2.0*ia + vout_q/rload) / conductance
            vk = node + ia*rballast
            return ecc.triode_current(bplus-vk, vg-vk) - ia
        ia = brentq(residual, 1e-10, 0.20)
        node = (2.0*ia + vout_q/rload) / conductance
        vk = node + ia*rballast
        output[index] = node - vout_q
        cathode[index] = vk
        current[index] = ia
    return output, grid, cathode, current


def harmonic_rms(signal, maximum=10):
    spectrum = np.fft.rfft(signal) / len(signal)
    return np.array([sqrt(2.0)*abs(spectrum[h])
                     for h in range(1, maximum+1)])


def screen_case(bplus, rcommon, rballast, rload, vref, samples=N_CORNER):
    iq, common_q, cathode_q = solve_q(bplus, rcommon, rballast, vref)
    vout_q = 2.0*iq*rcommon
    vpk_q = bplus-cathode_q
    vgk_q = vref-cathode_q
    gm, gp = derivatives(vpk_q, vgk_q)
    rpath = rballast + 1.0/(gm+gp)
    zout = 1.0/(1.0/rcommon + 2.0/rpath)

    result = {
        "iq_mA": iq*1e3, "vpk_q": vpk_q, "vgk_q": vgk_q,
        "gm_mS": gm*1e3, "rp_kOhm": 1.0/gp/1e3,
        "zout_ohm": zout,
        "levels": {},
    }
    for target in (1.0, 5.0):
        estimate = target/0.932*sqrt(2.0)
        def rms_error(grid_peak):
            y, _, _, _ = output_wave(
                grid_peak,bplus,rcommon,rballast,rload,vref,
                iq,vout_q,samples
            )
            return np.sqrt(np.mean(y*y))-target
        grid_peak = brentq(
            rms_error, estimate*0.8, estimate*1.2, xtol=1e-9
        )
        output, grid, cathode, current = output_wave(
            grid_peak,bplus,rcommon,rballast,rload,vref,
            iq,vout_q,samples
        )
        h = harmonic_rms(output)
        thd = 100.0*sqrt(float(np.sum(h[1:]**2)))/h[0]
        common = cathode-current*rballast
        plate_power = (bplus-cathode)*current
        common_power = common**2/rcommon
        ballast_power = current**2*rballast
        result["levels"][target] = {
            "grid_rms": grid_peak/sqrt(2.0),
            "output_rms": float(np.sqrt(np.mean(output**2))),
            "thd": thd,
            "vgk_min": float((grid-cathode).min()),
            "vgk_max": float((grid-cathode).max()),
            "vpk_min": float((bplus-cathode).min()),
            "vpk_max": float((bplus-cathode).max()),
            "current_min_mA": float(current.min()*1e3),
            "current_max_mA": float(current.max()*1e3),
            "plate_power_avg": float(plate_power.mean()),
            "plate_power_peak": float(plate_power.max()),
            "common_power_avg": float(common_power.mean()),
            "common_power_peak": float(common_power.max()),
            "ballast_power_avg": float(ballast_power.mean()),
            "ballast_power_peak": float(ballast_power.max()),
        }
    return result


def corners(reference_mode, rcommon_tol=K_RCOMMON, vref_tol=K_VREF):
    output = []
    signs = product((-1,1), repeat=4 if reference_mode=="divider" else 5)
    for signs_i in signs:
        bsign,ksign,bsign_r,lsign = signs_i[:4]
        B = BPLUS_NOM*(1.0+K_BPLUS*bsign)
        Rk = RCOMMON_NOM*(1.0+rcommon_tol*ksign)
        Rb = RBALLAST_NOM*(1.0+K_RBALLAST*bsign_r)
        Rl = RLOAD_NOM*(1.0+K_RLOAD*lsign)
        if reference_mode=="divider":
            Vref = VREF_NOM*(B/BPLUS_NOM)
        else:
            Vref = VREF_NOM+vref_tol*signs_i[4]
        r = screen_case(B,Rk,Rb,Rl,Vref,N_CORNER)
        r.update(dict(B=B,Rk=Rk,Rb=Rb,Rl=Rl,Vref=Vref))
        output.append(r)
    return output


def summarise(results, mode, rcommon_tol=K_RCOMMON, vref_tol=K_VREF):
    print(f"\nREFERENCE MODE: {mode}; {len(results)} deterministic corners")
    print(f"B+ +/-5%, Rcommon +/-{100*rcommon_tol:g}%, Rballast +/-1%, Rload +/-1%; "
          + ("Vref tracks B+ divider ratio." if mode.startswith("divider")
             else f"Vref = 96.41 V +/-{vref_tol:g} V independent of B+."))
    for target in (1.0,5.0):
        worst_thd=max(results,key=lambda r:r["levels"][target]["thd"])
        worst_plate=max(results,key=lambda r:r["levels"][target]["plate_power_avg"])
        worst_common=max(results,key=lambda r:r["levels"][target]["common_power_avg"])
        all_levels=[r["levels"][target] for r in results]
        print(f"  {target:.0f} V RMS output:")
        print(f"    THD range {min(x['thd'] for x in all_levels):.6f}.."
              f"{max(x['thd'] for x in all_levels):.6f} %; worst corner "
              f"B+={worst_thd['B']:.1f} V Rk={worst_thd['Rk']:.1f} Ohm "
              f"Rballast={worst_thd['Rb']:.2f} Ohm Rload={worst_thd['Rl']:.0f} Ohm "
              f"Vref={worst_thd['Vref']:.3f} V")
        plate_avg=worst_plate["levels"][target]["plate_power_avg"]
        print(f"    worst average plate dissipation {plate_avg:.4f} W/section "
              f"(peak {worst_plate['levels'][target]['plate_power_peak']:.4f} W; "
              f"margin to {PLATE_LIMIT_PER_SECTION:.1f} W average limit "
              f"{PLATE_LIMIT_PER_SECTION-plate_avg:.4f} W)")
        print(f"    worst average common-resistor power "
              f"{worst_common['levels'][target]['common_power_avg']:.4f} W "
              f"(peak {worst_common['levels'][target]['common_power_peak']:.4f} W)")
        print(f"    worst Vgk envelope "
              f"{min(x['vgk_min'] for x in all_levels):.3f}.."
              f"{max(x['vgk_max'] for x in all_levels):.3f} V")
        worst_sum=worst_thd["levels"][target]["thd"]+D026_THD_NOMINAL[target]
        print(f"    conservative D-026 + ECC99 THD magnitude sum "
              f"{worst_sum:.6f} % vs {THD_LIMIT[target]:.3f} % limit")
    print(f"  quiescent current/section range "
          f"{min(r['iq_mA'] for r in results):.3f}.."
          f"{max(r['iq_mA'] for r in results):.3f} mA")
    print(f"  output impedance range "
          f"{min(r['zout_ohm'] for r in results):.2f}.."
          f"{max(r['zout_ohm'] for r in results):.2f} Ohm")
    for label, corner in (("worst THD", worst_thd), ("worst plate power", worst_plate)):
        verified = screen_case(
            corner["B"], corner["Rk"], corner["Rb"], corner["Rl"],
            corner["Vref"], N_VERIFY
        )
        for target in (1.0, 5.0):
            print(f"  1024-point verification — {label}, {target:.0f} V: "
                  f"THD={verified['levels'][target]['thd']:.6f} %, "
                  f"average plate={verified['levels'][target]['plate_power_avg']:.4f} W/section")


def main():
    divider = corners("divider")
    fixed = corners("fixed",0.05,1.0)
    tight = corners("fixed",0.01,0.5)
    summarise(divider,"divider-tracking",0.05,0.0)
    summarise(fixed,"fixed-reference +/-1 V",0.05,1.0)
    summarise(tight,"tightened fixed-reference candidate",0.01,0.5)
    print("\nNo ECC99 tube/section spread, aging, temperature coefficients, "
          "bias-network impedance/noise, D-026 tolerance corners, SPICE or "
          "physical measurements are included.")


if __name__ == "__main__":
    main()
