#!/usr/bin/env python3
"""Independent-cathode ECC99 parallel output branch proposal.

Each ECC99 section has its own 5.6 kOhm cathode resistor and its own
22 Ohm / 470 uF AC-coupled output branch. Two 2 MOhm grid returns in parallel
preserve the nominal 1 MOhm D-026 load. The output branches combine at the
10 kOhm RCA load. This is a proposal, not an approved topology.
"""
from math import sqrt, pi
import numpy as np
from scipy.optimize import brentq
import ecc99_parallel_cathode_follower_screen as ecc

BPLUS = 250.0
VREF = 96.40993184680397
RK_SECTION = 5600.0
RISO = 22.0
COUT_SECTION = 470e-6
RLOAD_TOTAL = 10000.0
GRID_RETURN_EACH = 2.0e6
N_SAMPLES = 2048


def triode_current(vpk, vgk):
    return ecc.triode_current(vpk, vgk)


def q_point():
    def residual(ia):
        vk = ia*RK_SECTION
        return triode_current(BPLUS-vk,VREF-vk)-ia
    ia = brentq(residual,1e-10,0.10)
    vk = ia*RK_SECTION
    vpk = BPLUS-vk
    vgk = VREF-vk
    h = 1e-4
    gm = (triode_current(vpk,vgk+h)-triode_current(vpk,vgk-h))/(2*h)
    gp = (triode_current(vpk+h,vgk)-triode_current(vpk-h,vgk))/(2*h)
    z_tube = 1.0/(1.0/RK_SECTION+gm+gp)
    z_branch_midband = RISO+z_tube
    x_c_20 = 1.0/(2*pi*20.0*COUT_SECTION)
    z_branch_20 = complex(z_branch_midband,-x_c_20)
    return dict(ia=ia,vk=vk,vpk=vpk,vgk=vgk,gm=gm,gp=gp,
                z_tube=z_tube,z_branch_midband=z_branch_midband,
                z_branch_20=z_branch_20)


def output_wave(grid_peak,branch_load,qp,samples=N_SAMPLES):
    phase=2*pi*np.arange(samples)/samples
    grid=VREF+grid_peak*np.sin(phase)
    output=np.empty(samples)
    cathode=np.empty(samples)
    current=np.empty(samples)
    vkq=qp["vk"]
    for index,vg in enumerate(grid):
        def residual(vk):
            return (triode_current(BPLUS-vk,vg-vk)
                    -vk/RK_SECTION
                    -(vk-vkq)/(branch_load+RISO))
        vk=brentq(residual,max(1.0,vkq-30.0),min(BPLUS-1.0,vkq+30.0))
        ia=triode_current(BPLUS-vk,vg-vk)
        output[index]=(vk-vkq)*branch_load/(branch_load+RISO)
        cathode[index]=vk
        current[index]=ia
    return output,grid,cathode,current


def harmonic_rms(signal,maximum=10):
    spectrum=np.fft.rfft(signal)/len(signal)
    return np.array([sqrt(2.0)*abs(spectrum[h])
                     for h in range(1,maximum+1)])


def screen_mode(branch_count,qp,samples=N_SAMPLES):
    branch_load=RLOAD_TOTAL/branch_count
    results=[]
    for target in (1.0,5.0):
        estimate=target/0.94*sqrt(2.0)
        grid_peak=brentq(
            lambda x:np.sqrt(np.mean(output_wave(x,branch_load,qp,samples)[0]**2))-target,
            estimate*0.8,estimate*1.2,xtol=1e-9
        )
        output,grid,cathode,current=output_wave(grid_peak,branch_load,qp,samples)
        h=harmonic_rms(output)
        thd=100.0*sqrt(float(np.sum(h[1:]**2)))/h[0]
        plate=(BPLUS-cathode)*current
        cathode_power=cathode**2/RK_SECTION
        results.append(dict(
            target=target,grid_rms=grid_peak/sqrt(2.0),
            output_rms=float(np.sqrt(np.mean(output**2))),thd=thd,
            vgk_min=float((grid-cathode).min()),
            vgk_max=float((grid-cathode).max()),
            current_min_mA=float(current.min()*1e3),
            current_max_mA=float(current.max()*1e3),
            plate_power_avg=float(plate.mean()),
            plate_power_peak=float(plate.max()),
            cathode_power_avg=float(cathode_power.mean()),
            cathode_power_peak=float(cathode_power.max()),
        ))
    return results


def existing_parallel_open_fault():
    rcommon=2800.0
    rballast=22.0
    def residual(ia):
        vk=ia*(rcommon+rballast)
        return triode_current(BPLUS-vk,VREF-vk)-ia
    ia=brentq(residual,1e-10,0.15)
    vk=ia*(rcommon+rballast)
    return dict(current=ia,vpk=BPLUS-vk,vgk=VREF-vk,
                plate_power=ia*(BPLUS-vk))


def main():
    qp=q_point()
    z2_1k=qp["z_branch_midband"]/2.0
    z1_1k=qp["z_branch_midband"]
    z2_20=abs(qp["z_branch_20"]/2.0)
    z1_20=abs(qp["z_branch_20"])
    print("Independent-cathode ECC99 parallel output proposal — NOT SPICE")
    print(f"Q/section: Ia={qp['ia']*1e3:.4f} mA, Vk={qp['vk']:.4f} V, "
          f"Vpk={qp['vpk']:.4f} V, Vgk={qp['vgk']:.4f} V")
    print(f"gm={qp['gm']*1e3:.4f} mS, rp={1/qp['gp']/1e3:.2f} kOhm")
    print(f"Grid returns: {GRID_RETURN_EACH/1e6:.1f} MOhm each, "
          f"parallel={1/(2/GRID_RETURN_EACH)/1e6:.2f} MOhm")
    print(f"Per-section output coupling: {COUT_SECTION*1e6:.0f} uF; "
          f"Riso={RISO:.1f} Ohm")
    print(f"Output impedance: two branches {z2_1k:.2f} Ohm at midband, "
          f"{z2_20:.2f} Ohm at 20 Hz; one branch {z1_1k:.2f} Ohm at midband, "
          f"{z1_20:.2f} Ohm at 20 Hz")
    for count,label in ((2,"normal two-section operation"),(1,"one-section-open fault")):
        print(f"\n{label}:")
        for r in screen_mode(count,qp):
            print(f"  {r['target']:.0f} V RMS: grid drive={r['grid_rms']:.5f} V RMS, "
                  f"THD={r['thd']:.6f} %, Vgk={r['vgk_min']:.3f}..{r['vgk_max']:.3f} V")
            print(f"    current={r['current_min_mA']:.3f}..{r['current_max_mA']:.3f} mA, "
                  f"plate power avg/peak={r['plate_power_avg']:.4f}/{r['plate_power_peak']:.4f} W, "
                  f"cathode resistor avg/peak={r['cathode_power_avg']:.4f}/"
                  f"{r['cathode_power_peak']:.4f} W")

    old_fault=existing_parallel_open_fault()
    existing_short_i=BPLUS/(2800.0+22.0)
    independent_short_i=BPLUS/RK_SECTION
    print("\nSingle-fault comparison:")
    print(f"  Existing common-cathode stage, one section open: "
          f"remaining section current={old_fault['current']*1e3:.2f} mA, "
          f"Vpk={old_fault['vpk']:.2f} V, Vgk={old_fault['vgk']:.2f} V, "
          f"plate dissipation={old_fault['plate_power']:.3f} W.")
    print(f"  Existing common-cathode stage, plate-cathode short: "
          f"feed current~{existing_short_i*1e3:.2f} mA, 2.8 kOhm resistor "
          f"power~{existing_short_i**2*2800.0:.2f} W.")
    print(f"  Independent branch, one section open: remaining section stays near "
          f"{qp['ia']*1e3:.2f} mA and nominal plate dissipation.")
    print(f"  Independent branch, plate-cathode short: feed current~"
          f"{independent_short_i*1e3:.2f} mA, 5.6 kOhm resistor power~"
          f"{independent_short_i**2*RK_SECTION:.2f} W; per-section B+ protection remains required.")

    print("\nNo tube spread, grid current, output-capacitor fault, bias-reference fault, "
          "B+ fuse coordination, SPICE, physical measurement or safety review is included.")


if __name__=="__main__":
    main()
