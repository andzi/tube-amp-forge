# G2 — LL1941 Complete MM-Interface Load Resistor Tolerance Screen

**Revision:** 0.1  
**Recorded:** 2026-12-01  
**Status:** Deterministic analytical tolerance screen; resistor choices remain proposals  
**Gate:** G2 PHONO MM/MC — OPEN  
**Calculation:** `analysis/phono/ll1941_complete_interface_load_tolerance.py`

## 1. Objective

Calculate how ±1% and ±5% external secondary-load resistor tolerances affect the actual 1 kHz cartridge-referred impedance when the complete MM input interface is included. This replaces the earlier resistive-only tolerance screen for the corrected E96 arrangements.

## 2. Inputs

- LL1941 primary DCR: 1.6 Ω at 1:16; 0.4 Ω at 1:32.
- LL1941 secondary DCR: 210 Ω.
- Fixed secondary shunt: 50 pF.
- Coupling to the MM grid: 2.2 µF.
- MM grid return: 1 MΩ.
- E88CC input Miller capacitance: 31.24 pF.
- Evaluation frequency: 1 kHz.

The capacitance and MM input values are current candidate assumptions, not measurements or approved requirements. Winding DCR is held at nominal because manufacturer tolerance is not established in this screen.

The calculation applies the same tolerance factor simultaneously to all external secondary-load resistors in each selected network. Fixed grid return and capacitance values are not varied.

## 3. Corrected nominal E96 arrangements and complex loads

| Ratio / target | External resistor arrangement | Nominal cartridge-referred impedance at 1 kHz |
|---|---|---:|
| 1:16 / 40 Ω | 12.1 kΩ ∥ 47 kΩ | 39.650 − j0.181 Ω |
| 1:16 / 100 Ω | 59 kΩ ∥ 47 kΩ | 101.987 − j1.296 Ω |
| 1:16 / 500 Ω | 147 kΩ; 47 kΩ removed | 500.915 − j32.616 Ω |
| 1:32 / 40 Ω | 402 kΩ ∥ 47 kΩ | 40.023 − j0.813 Ω |
| 1:32 / 100 Ω | 116 kΩ; 47 kΩ removed | 101.827 − j5.371 Ω |
| 1:32 / 500 Ω | 1.24 MΩ; 47 kΩ removed | 501.226 − j141.481 Ω |

The 1:32 / 500 Ω case has significant capacitive reactance at 1 kHz and must not be represented as a purely resistive 500 Ω load.

## 4. Deterministic resistor-only tolerance corners

| Ratio / target | Nominal real(Z) | Real(Z), ±1% resistors | Real(Z), ±5% resistors |
|---|---:|---:|---:|
| 1:16 / 40 Ω | 39.650 Ω | 39.281–40.018 Ω | 37.805–41.493 Ω |
| 1:16 / 100 Ω | 101.987 Ω | 101.017–102.957 Ω | 97.131–106.831 Ω |
| 1:16 / 500 Ω | 500.915 Ω | 496.600–505.218 Ω | 479.219–522.311 Ω |
| 1:32 / 40 Ω | 40.023 Ω | 39.645–40.401 Ω | 38.129–41.909 Ω |
| 1:32 / 100 Ω | 101.827 Ω | 100.924–102.728 Ω | 97.292–106.311 Ω |
| 1:32 / 500 Ω | 501.226 Ω | 499.310–503.118 Ω | 491.381–510.444 Ω |

These are deterministic common-corner results for external load resistors only. The table reports the real part of the cartridge-referred impedance; the imaginary component is frequency-dependent and is not included in the percentage tolerance figure.

For the 1:32 / 500 Ω case, the magnitude ranges differ materially from the real-part ranges because of the −j141 Ω nominal component. A final load specification must define whether cartridge loading is controlled by real part, magnitude, or a complex impedance envelope over frequency.

## 5. Cross-check

The results were independently evaluated using:
1. Direct series/parallel complex impedance reduction.
2. A two-node nodal-admittance solution at the transformer-secondary and MM-grid nodes.

The two methods agreed within 2.5 × 10⁻⁷ Ω for the nominal E96 cases. The resistor-tolerance corner results were calculated by applying common low/high resistor factors and recomputing the complex network.

## 6. Limitations

Not varied:
- LL1941 primary and secondary DCR tolerances;
- relay contact resistance and wiring resistance;
- capacitor tolerance, temperature coefficient and dielectric loss;
- actual E88CC Miller-capacitance spread;
- cartridge complex impedance and cable capacitance;
- transformer leakage/magnetizing inductance and distributed capacitance;
- temperature, aging and measurement uncertainty.

This is not a statistical yield estimate, transformer response simulation, noise result or overload result.

## 7. Engineering disposition

- The corrected 59 kΩ / 47 kΩ (1:16) and 116 kΩ (1:32) 100 Ω settings produce nominal real loads above the DL-103's ≥100 Ω minimum; the resistor-only ±1% corners remain above 100 Ω. Winding DCR, relay-contact and layout tolerances remain unassessed.
- The 1:32 / 100 Ω network's ±1% real-load range remains above 100 Ω in this model, but its capacitive component and omitted winding/contact tolerances still require review.
- The 40 Ω settings remain invalid for DL-103 but are above the Quintet Red >20 Ω minimum.
- The 500 Ω settings are nominally close in real part, but especially the 1:32 configuration is significantly complex at 1 kHz.
- No resistor value, tolerance grade, ratio or load is approved.

## 8. Next work

1. Reconcile the DL-103 ≥100 Ω requirement with a robust worst-case load including resistor, DCR, relay-contact and temperature tolerances.
2. Sweep complex cartridge-referred impedance over 20 Hz–20 kHz and the actual MM input/cable capacitance envelope.
3. Re-run the integrated SUT noise and overload analysis using the corrected E96 networks.
4. Include measured LL1941 loaded response and actual winding DCR when available.

No SPICE simulation, physical transformer measurement, hardware test, requirements change or G2 gate closure is claimed.
