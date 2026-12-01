#!/usr/bin/env python3
"""E88CC Blencowe noise sensitivity at candidate and JJ datasheet points.

The calculation applies the same empirical average-triode noise law used by
the existing active-MC feasibility screen. It is not JJ-specific measured
noise and does not establish an optimum MC operating point.
"""
from math import log, log10, sqrt

SIGMA = 0.6
K_FLICKER = 6.2e-14
F1_HZ = 200.0
F2_HZ = 20_000.0
F_REF_HZ = 1_000.0
K_B = 1.380649e-23
TEMPERATURE_K = 293.15

CASES = {
    "Existing MM E88CC candidate": (4.3784e-3, 1.6313e-3),
    "JJ E88CC datasheet typical point": (12.5e-3, 15.0e-3),
}
CARTRIDGE_RESISTANCES = {
    "Denon DL-103 proxy": 40.0,
    "Ortofon Quintet Red proxy": 7.0,
}


def noise_psd_v2_per_hz(gm_s, ia_a, frequency_hz):
    return (
        3.5e-20 * gm_s / SIGMA + K_FLICKER * ia_a**2 / frequency_hz
    ) / gm_s**2


def noise_density_v_per_sqrt_hz(gm_s, ia_a, frequency_hz):
    return sqrt(noise_psd_v2_per_hz(gm_s, ia_a, frequency_hz))


def integrated_noise_v_rms(gm_s, ia_a, f1_hz=F1_HZ, f2_hz=F2_HZ):
    # Exact integral of white + 1/f PSD over a rectangular frequency band.
    white = (3.5e-20 / (SIGMA * gm_s)) * (f2_hz - f1_hz)
    flicker = (K_FLICKER * ia_a**2 / gm_s**2) * log(f2_hz / f1_hz)
    return sqrt(white + flicker)


def source_noise_v_rms(resistance_ohm):
    bandwidth_hz = F2_HZ - F1_HZ
    return sqrt(4.0 * K_B * TEMPERATURE_K * resistance_ohm * bandwidth_hz)


def added_noise_penalty_db(amplifier_noise_v, source_noise_v):
    return 10.0 * log10(1.0 + (amplifier_noise_v / source_noise_v)**2)


def main():
    print("Blencowe average-triode sensitivity; 200 Hz–20 kHz rectangular band")
    print("No JJ-specific noise measurement; same empirical constants as existing screen")
    for name, (gm, ia) in CASES.items():
        integrated = integrated_noise_v_rms(gm, ia)
        print(f"\n{name}: gm={gm*1e3:.4f} mS, Ia={ia*1e3:.4f} mA")
        print(f"  1 kHz density: {noise_density_v_per_sqrt_hz(gm, ia, F_REF_HZ)*1e9:.4f} nV/sqrt(Hz)")
        print(f"  200 Hz density: {noise_density_v_per_sqrt_hz(gm, ia, F1_HZ)*1e9:.4f} nV/sqrt(Hz)")
        print(f"  20 kHz density: {noise_density_v_per_sqrt_hz(gm, ia, F2_HZ)*1e9:.4f} nV/sqrt(Hz)")
        print(f"  Integrated: {integrated*1e6:.6f} uV RMS")
        for cartridge, resistance in CARTRIDGE_RESISTANCES.items():
            source = source_noise_v_rms(resistance)
            print(f"  {cartridge}: source={source*1e6:.6f} uV; "
                  f"added-noise penalty={added_noise_penalty_db(integrated, source):.3f} dB")


if __name__ == "__main__":
    main()
