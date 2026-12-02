# G2 — LL1941 Frequency-Dependent Cartridge-Load Sweep

**Revision:** 0.1  
**Recorded:** 2026-12-01  
**Status:** Analytical interface-impedance sensitivity; no transformer response validation  
**Gate:** G2 PHONO MM/MC — OPEN

## 1. Objective

Determine how the corrected complete MM input interface changes the cartridge-referred complex load with frequency for the six current E96 load candidates. This checks whether a nominal 40/100/500 Ω load at 1 kHz remains resistive across the audio band.

The transformer is represented by ideal turns ratio and nominal winding DCR only. This is an input-load calculation, not a loaded transformer transfer-function prediction.

## 2. Inputs

- LL1941 primary DCR: 1.6 Ω at 1:16; 0.4 Ω at 1:32.
- LL1941 secondary DCR: 210 Ω.
- 2.2 µF coupling capacitor to the MM grid.
- 1 MΩ grid return.
- 31.24 pF E88CC input Miller capacitance.
- 50 pF fixed shunt capacitance at the transformer secondary.
- Corrected E96 external load arrangements from `docs/G2_LL1941_COMPLETE_MM_INTERFACE_LOAD_RECONCILIATION_REV0_1.md`.

The current integrated model's nominal secondary-side total capacitance is approximately 81.24 pF (50 pF fixed plus 31.24 pF input Miller). The earlier 150–300 pF sweep is treated here as a separate stress envelope, representing additional cable/fixture/parasitic capacitance beyond the 81.24 pF baseline. It is not a measured value and is not automatically applicable to every MC cartridge installation.

## 3. Method

The complete MM interface impedance is calculated at each frequency using the external secondary resistor, fixed shunt capacitance, coupling capacitor, grid-return resistor and E88CC input capacitance. The resulting complex secondary impedance is reflected through the ideal turns ratio, with nominal primary and secondary DCR added:

`Zcart(f) = Rp + [Rs + Zsec(f)] / n²`

This calculation does not include transformer leakage/magnetizing inductance, distributed winding capacitance, core loss, cartridge coil inductance or frequency-dependent cartridge resistance.

## 4. Corrected nominal load at 20 Hz and 20 kHz

Values are cartridge-referred complex impedance; the 1 kHz values are in the load-reconciliation report.

| Ratio / nominal target | 20 Hz, 81.24 pF | 20 kHz, 81.24 pF |
|---|---:|---:|
| 1:16 / 40 Ω | 39.651 − j0.005 Ω | 39.301 − j3.589 Ω |
| 1:16 / 100 Ω | 102.004 − j0.035 Ω | 95.687 − j24.273 Ω |
| 1:16 / 500 Ω | 503.048 − j0.887 Ω | 187.028 − j241.536 Ω |
| 1:32 / 40 Ω | 40.040 − j0.022 Ω | 34.311 − j13.895 Ω |
| 1:32 / 100 Ω | 102.112 − j0.146 Ω | 48.350 − j50.664 Ω |
| 1:32 / 500 Ω | 541.183 − j4.137 Ω | 17.018 − j92.754 Ω |

The nominal resistor settings are therefore close to their intended resistive targets at 20 Hz/1 kHz, but some high-load settings become strongly capacitive by 20 kHz. In particular, 1:32 / 500 Ω is no longer remotely equivalent to a resistive 500 Ω load at the top of the band in this interface model.

## 5. Sensitivity to total secondary-side capacitance at 20 kHz

| Ratio / nominal target | 81.24 pF baseline | 150 pF total | 300 pF total |
|---|---:|---:|---:|
| 1:16 / 40 Ω | 39.301 − j3.589 Ω | 38.487 − j6.479 Ω | 35.394 − j11.848 Ω |
| 1:16 / 100 Ω | 95.687 − j24.273 Ω | 83.322 − j38.877 Ω | 54.188 − j49.753 Ω |
| 1:16 / 500 Ω | 187.028 − j241.536 Ω | 75.655 − j176.918 Ω | 22.985 − j99.360 Ω |
| 1:32 / 40 Ω | 34.311 − j13.895 Ω | 25.574 − j19.005 Ω | 12.492 − j18.096 Ω |
| 1:32 / 100 Ω | 48.350 − j50.664 Ω | 21.583 − j41.101 Ω | 6.812 − j24.320 Ω |
| 1:32 / 500 Ω | 17.018 − j92.754 Ω | 5.525 − j51.337 Ω | 1.843 − j25.845 Ω |

The higher-capacitance cases are stress scenarios, not measured system loads. They show that a simple resistive load label is insufficient for the high-frequency cartridge/transformer interface, especially at 1:32 and at high nominal resistance.

## 6. Engineering interpretation

1. The corrected 1 kHz resistor networks do not guarantee the same cartridge-referred impedance over 20 Hz–20 kHz.
2. The 1:32 connection magnifies secondary capacitance by n² = 1024 when referred to the primary, versus 256 at 1:16.
3. High nominal resistance settings are particularly sensitive because the secondary shunt capacitance increasingly dominates the external resistor at high frequency.
4. The 1:32 / 500 Ω case must not be described as a broadband 500 Ω cartridge load under the present MM interface assumptions.
5. The calculation does not predict actual SUT frequency response: transformer leakage/magnetizing inductance and distributed winding capacitance may create additional resonances or damping.

## 7. Required next evidence

1. Measure or establish the actual MM input capacitance and wiring/cable capacitance at the transformer secondary.
2. Obtain LL1941 loaded complex response or measure it using the low-voltage protocol with the complete MM interface and all candidate resistor settings.
3. Include cartridge impedance versus frequency and cable capacitance in the primary-side model.
4. Re-run noise and overload analysis with the corrected E96 settings after the load network is frozen.
5. Do not select 1:32 high-load settings until measured complex response and overload evidence are available.

No SPICE simulation, transformer measurement, physical test, requirement change or G2 gate closure is claimed.


## 8. Reproducibility and corrected-load follow-on — 2026-12-02

Added `analysis/phono/ll1941_frequency_dependent_load_sweep.py` to reproduce the six corrected E96 networks at 20 Hz and 20 kHz, including the 150 pF and 300 pF total-capacitance stress envelopes at 20 kHz. The calculation was independently re-evaluated in the analysis runtime using the complete complex network. All twelve baseline endpoint impedances in Section 4 agree with the independent calculation to the displayed 0.001 Ω precision; the capacitance-stress endpoint values in Section 5 are also reproduced by the same model formulation.

The following previously identified follow-on calculations have now been recorded:
- Corrected selectable-load MC partial-noise calculation at the 100 kΩ maximum-volume output load: `docs/G2_LL1941_E96_SELECTABLE_LOAD_PARTIAL_NOISE_REV0_1.md`.
- Corrected E96-load Q1/Q2 1 kHz overload screen: `docs/G2_LL1941_E96_SELECTABLE_LOAD_Q1_Q2_HEADROOM_REV0_1.md`.
- Corrected E96-load four-triode 1 kHz overload screen: `docs/G2_MM_FULL_CHAIN_SELECTABLE_LOAD_1KHZ_SCREEN_REV0_1.md`.

These follow-ons address only the stated first-order analytical scopes. They do not provide measured LL1941 response, full-band nonlinear overload, a complete noise floor, grid-current behavior, or approval of any load/ratio. The original Sections 1–7 remain valid for the defined ideal-ratio + nominal-DCR interface-impedance model.


## 9. Correction — actual 49.3 kΩ connector resistor (2026-12-02)

**Supersession:** The low-load network values in Sections 2–5 used 47 kΩ as the external MM termination while also including the 1 MΩ grid-return branch. The actual MM candidate uses 49.3 kΩ at the common input node; the 1 MΩ branch behind 2.2 µF brings its effective resistive load to approximately 47 kΩ at 1 kHz. The corrected resistor networks are:
- 1:16: 12.1 kΩ ∥ 49.3 kΩ (40 Ω label); 59 kΩ ∥ 49.3 kΩ (100 Ω label); 147 kΩ with 49.3 kΩ removed (500 Ω label).
- 1:32: 287 kΩ ∥ 49.3 kΩ (40 Ω label); 116 kΩ with 49.3 kΩ removed (100 Ω label); 1.24 MΩ with 49.3 kΩ removed (500 Ω label).

### Corrected baseline complex loads

| Ratio / label | 20 Hz, 81.24 pF | 20 kHz, 81.24 pF |
|---|---:|---:|
| 1:16 / 40 Ω | 40.006 − j0.005 Ω | 39.647 − j3.657 Ω |
| 1:16 / 100 Ω | 104.590 − j0.037 Ω | 97.790 − j25.465 Ω |
| 1:16 / 500 Ω | 503.048 − j0.887 Ω | 187.028 − j241.536 Ω |
| 1:32 / 40 Ω | 40.033 − j0.022 Ω | 34.307 − j13.891 Ω |
| 1:32 / 100 Ω | 102.112 − j0.146 Ω | 48.350 − j50.664 Ω |
| 1:32 / 500 Ω | 541.183 − j4.137 Ω | 17.018 − j92.754 Ω |

### Corrected 20 kHz capacitance stress values

| Ratio / label | 81.24 pF | 150 pF total | 300 pF total |
|---|---:|---:|---:|
| 1:16 / 40 Ω | 39.647 − j3.657 Ω | 38.809 − j6.600 Ω | 35.636 − j12.049 Ω |
| 1:16 / 100 Ω | 97.790 − j25.465 Ω | 84.612 − j40.522 Ω | 54.224 − j51.080 Ω |
| 1:16 / 500 Ω | 187.028 − j241.536 Ω | 75.655 − j176.918 Ω | 22.985 − j99.360 Ω |
| 1:32 / 40 Ω | 34.307 − j13.891 Ω | 25.573 − j19.001 Ω | 12.493 − j18.094 Ω |
| 1:32 / 100 Ω | 48.350 − j50.664 Ω | 21.583 − j41.101 Ω | 6.812 − j24.320 Ω |
| 1:32 / 500 Ω | 17.018 − j92.754 Ω | 5.525 − j51.337 Ω | 1.843 − j25.845 Ω |

The corrected calculations confirm that the high-load settings remain strongly capacitive at high frequency. The 100 Ω and 500 Ω labels are nominal 1 kHz loading targets, not broadband real-impedance guarantees. Actual transformer parasitics and real cable/MM capacitance remain unmeasured.

The corrected script is analysis/phono/ll1941_frequency_dependent_load_sweep.py. No transformer measurement, SPICE simulation or G2 gate closure is claimed.


## 10. PH-002 proposed 100 pF input-capacitance point (2026-12-02)

PH-002 records 47 kΩ // proposed 100 pF. The present baseline complex-load model includes 50 pF fixed shunt plus 31.24 pF estimated E88CC input capacitance, i.e. 81.24 pF total before actual cable, PCB and relay parasitics. To expose the effect of the proposed 100 pF total input capacitance, the reproducible sweep now includes a 100 pF point in addition to the 81.24 pF baseline and 150/300 pF stress points.

Corrected 20 kHz cartridge-referred impedance at 100 pF total:

| Ratio / label | 81.24 pF baseline | 100 pF total |
|---|---:|---:|
| 1:16 / 40 Ω | 39.647 − j3.657 Ω | 39.465 − j4.479 Ω |
| 1:16 / 100 Ω | 97.790 − j25.465 Ω | 94.629 − j30.307 Ω |
| 1:16 / 500 Ω | 187.028 − j241.536 Ω | 141.726 − j224.353 Ω |
| 1:32 / 40 Ω | 34.307 − j13.891 Ω | 31.962 − j15.909 Ω |
| 1:32 / 100 Ω | 48.350 − j50.664 Ω | 38.115 − j48.995 Ω |
| 1:32 / 500 Ω | 17.018 − j92.754 Ω | 11.550 − j76.139 Ω |

This is a capacitance sensitivity calculation, not a finding that the actual input is 100 pF. The 100 pF value remains proposed; actual total capacitance must include the cartridge cable, connectors, relay contacts, PCB and tube input contribution. The 1:16 / 100 Ω state remains the most reasonable shared loading candidate, but its high-frequency complex loading should be verified against the actual cartridge and measured transformer response. The updated calculation script is analysis/phono/ll1941_frequency_dependent_load_sweep.py.
