#!/usr/bin/env python3
"""Candidate two-pole DC detector filter arithmetic for ECC99 RCA fault.

Analytical control-filter screen only; no hardware/relay timing is validated.
"""
from math import exp, pi, sqrt, log10

V_FAULT = 100.215
V_TRIP_RCA = 1.0
DIVIDER_RATIO = 0.1
FC_POLE = 1.0
V_AUDIO_RMS = 5.0
F_AUDIO_MIN = 10.0
RELAY_OPENING_CANDIDATE = 0.010


def step_response(t, omega):
    return 1.0 - exp(-omega*t)*(1.0 + omega*t)


def main():
    omega = 2.0*pi*FC_POLE
    detector_trip = V_TRIP_RCA*DIVIDER_RATIO
    fault_at_filter = V_FAULT*DIVIDER_RATIO
    fraction = detector_trip/fault_at_filter
    lo, hi = 0.0, 1.0
    for _ in range(120):
        mid = 0.5*(lo+hi)
        if step_response(mid, omega) < fraction:
            lo = mid
        else:
            hi = mid
    trip_time = 0.5*(lo+hi)

    audio_peak = V_AUDIO_RMS*sqrt(2.0)
    divider_audio_peak = audio_peak*DIVIDER_RATIO
    audio_at_detector = divider_audio_peak/(1.0+(F_AUDIO_MIN/FC_POLE)**2)
    threshold_margin = detector_trip/audio_at_detector

    r_top, r_bottom = 900e3, 100e3
    r_th = 1.0/(1.0/r_top+1.0/r_bottom)
    c_pole = 1.0/(2.0*pi*FC_POLE*r_th)

    print(f"Output-bus DC fault: {V_FAULT:.3f} V")
    print(f"Candidate trip threshold: +/-{V_TRIP_RCA:.3f} V at RCA bus")
    print(f"Divider: {r_top/1e3:.0f} kohm / {r_bottom/1e3:.0f} kohm, ratio={DIVIDER_RATIO:.3f}")
    print(f"Each 1 Hz pole: Rth={r_th/1e3:.3f} kohm, C={c_pole*1e6:.3f} uF")
    print(f"Two-pole attenuation at 10 Hz: {1/(1+(F_AUDIO_MIN/FC_POLE)**2):.6f} "
          f"({20*log10(1/(1+(F_AUDIO_MIN/FC_POLE)**2)):.2f} dB)")
    print(f"5 Vrms, 10 Hz audio peak after divider and filter: {audio_at_detector*1e3:.3f} mV")
    print(f"Comparator threshold after divider: {detector_trip:.3f} V")
    print(f"Audio-to-threshold margin at 10 Hz: {threshold_margin:.1f}:1")
    print(f"100 V-class fault threshold crossing time: {trip_time*1e3:.2f} ms")
    print(f"Candidate relay opening time: {RELAY_OPENING_CANDIDATE*1e3:.1f} ms")
    print(f"Candidate electrical detection + relay time: {(trip_time+RELAY_OPENING_CANDIDATE)*1e3:.2f} ms")
    print("All threshold, filter, startup and relay values are proposals, not selected.")
    print("No thermal transient, comparator tolerance, relay operation or hardware test is modeled.")


if __name__ == "__main__":
    main()
