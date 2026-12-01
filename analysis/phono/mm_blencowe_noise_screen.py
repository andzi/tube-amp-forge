#!/usr/bin/env python3
"""Blencowe 2013 shot+flicker screen for the four-stage MM candidate."""
from math import pi, sqrt
from mm_full_chain_ac_response import (
    GM1, GM2, GM3, GM4, RP1, RP2, RP3, RP4,
    cc_gain, follower_gain, riaa_zin, riaa_node_to_grid,
)

F1, F2, N = 200.0, 20_000.0, 100_001
GM = (GM1, GM2, GM3, GM4)
RP = (RP1, RP2, RP3, RP4)
IA = (1.6312756362907603e-3, 12.006842104992923e-3,
      0.6996575436830996e-3, 2.00907364701842e-3)
SIGMA = (0.6, 0.6, 1.0, 1.0)
K = (6.2e-14, 6.2e-14, 3.8e-14, 3.8e-14)
NAMES = ("E88CC input", "E88CC RIAA follower",
         "ECC83S post-RIAA gain", "ECC83S final follower")


def trapz(x, y):
    return sum((x[i+1]-x[i])*(y[i+1]+y[i])*0.5
               for i in range(len(x)-1))


def transfers(f, output_load_ohm=100e3):
    s = 1j*2*pi*f
    l1 = 1e6 + 1/(s*22e-6)
    a1 = cc_gain(GM1, RP1, 100e3, l1, 1.5e3, 0.0, f)
    a2 = follower_gain(GM2, RP2, 6.8e3, riaa_zin(f))
    hr = riaa_node_to_grid(f)
    l3 = 1e6 + 1/(s*22e-6)
    a3 = cc_gain(GM3, RP3, 180e3, l3, 1.5e3, 470e-6, f)
    l4 = 1/(s*22e-6) + output_load_ohm
    a4 = follower_gain(GM4, RP4, 40.2e3, l4)
    oc = output_load_ohm/l4
    down = a2*hr*a3*a4*oc
    return (a1*down, down, a3*a4*oc, a4*oc)


def calculate(output_load_ohm=100e3):
    fs = [F1*(F2/F1)**(i/(N-1)) for i in range(N)]
    psds = [[] for _ in GM]
    for f in fs:
        hs = transfers(f, output_load_ohm)
        for i in range(4):
            # Eq. (6) differentiated: shot white PSD + 1/f flicker PSD.
            si = 3.5e-20*GM[i]/SIGMA[i] + K[i]*IA[i]**2/f
            # ECC83 table is for both sections in parallel; single section
            # is stated by the author to be approximately 3 dB noisier.
            if i >= 2:
                si *= 2.0
            psds[i].append(si/(GM[i]**2)*abs(hs[i])**2)
    stage = [sqrt(trapz(fs, p))*1e6 for p in psds]
    return stage, sqrt(sum(x*x for x in stage))


if __name__ == "__main__":
    for output_load in (100e3, 50e3):
        stage, total = calculate(output_load)
        print(f"\\nOutput load: {output_load/1e3:.1f} kOhm")
        for name, value in zip(NAMES, stage):
            print(f"{name}: {value:.6f} uV RMS")
        print(f"RSS tube-noise total, 200 Hz-20 kHz: {total:.6f} uV RMS")
        print(f"Integration points: {N}")
