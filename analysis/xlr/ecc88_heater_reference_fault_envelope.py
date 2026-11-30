#!/usr/bin/env python3
"""Single-fault envelope for the proposed active-ECC88 XLR heater reference.

Analytical voltage-boundary calculation only. It is not a heater-reference
circuit simulation and does not model a particular divider/regulator failure.
"""
from math import sqrt

# Candidate assumptions inherited from the preceding startup/H-K screen.
HEATER_RMS_V = 6.3
CATHODE_MAX_V = 103.6979
CATHODE_STARTUP_MIN_V = 0.0
HK_CATHODE_POS_LIMIT_V = 120.0
HK_HEATER_POS_LIMIT_V = 60.0
VREF_NOMINAL_V = 21.84895
VREF_FAULT_HIGH_V = 60.0
VREF_FAULT_LOW_V = -15.0

# Each end of a balanced 6.3 V RMS winding is 3.15 V RMS from midpoint.
HEATER_END_PEAK_V = (HEATER_RMS_V / 2.0) * sqrt(2.0)


def stresses(vref):
    # Positive heater relative to cathode: worst at startup, Vk = 0.
    heater_positive_startup = vref + HEATER_END_PEAK_V - CATHODE_STARTUP_MIN_V
    # Positive cathode relative to heater: worst at maximum cathode and
    # negative heater peak.
    cathode_positive_signal = CATHODE_MAX_V - (vref - HEATER_END_PEAK_V)
    return {
        "heater_positive_startup_v": heater_positive_startup,
        "heater_positive_margin_v": HK_HEATER_POS_LIMIT_V - heater_positive_startup,
        "cathode_positive_signal_v": cathode_positive_signal,
        "cathode_positive_margin_v": HK_CATHODE_POS_LIMIT_V - cathode_positive_signal,
    }


def main():
    lower_ref = CATHODE_MAX_V + HEATER_END_PEAK_V - HK_CATHODE_POS_LIMIT_V
    upper_ref = HK_HEATER_POS_LIMIT_V - HEATER_END_PEAK_V
    print(f"heater_end_peak_v={HEATER_END_PEAK_V:.6f}")
    print(f"permissible_reference_interval_v=[{lower_ref:.6f}, {upper_ref:.6f}]")
    for label, vref in (
        ("nominal", VREF_NOMINAL_V),
        ("reference_lost_or_grounded", 0.0),
        ("illustrative_stuck_high", VREF_FAULT_HIGH_V),
        ("illustrative_stuck_low", VREF_FAULT_LOW_V),
    ):
        result = stresses(vref)
        print(label, f"vref={vref:.3f}", " ".join(
            f"{key}={value:.6f}" for key, value in result.items()
        ))


if __name__ == "__main__":
    main()
