# G2 LL1941 MC Transformer Ratio — Engineering Recommendation

**Revision:** 0.1  
**Date:** 2026-12-01  
**Status:** Engineering recommendation only; no ratio or cartridge load approved  
**Gate:** G2 PHONO MM/MC — OPEN  
**Inputs:** `docs/G2_LL1941_LOADED_LM_REQUIREMENT_REV0_1.md`, `docs/G2_LL1941_LOADED_MC_SUT_SCREEN_REV0_2.md`, `docs/G2_LL1941_SUT_INTEGRATED_PARTIAL_NOISE_SCREEN_REV0_1.md`

## 1. Objective

Reconcile the LL1941 manufacturer's frequency-response condition with the project's loaded magnetizing-inductance requirement, and recommend a conservative ratio strategy for the DL-103 and Quintet Red candidate cartridges.

## 2. Manufacturer evidence

The Lundahl LL1941 datasheet specifies:
- two 0.8 Ω primary windings and two 105 Ω secondary windings;
- 1:16 series-primary / series-secondary and 1:32 parallel-primary / series-secondary connections;
- 10 Hz–100 kHz ±1 dB frequency response in the **1:16 serial connection**, with 10 Ω source and open secondaries.

The manufacturer does not state an equivalent low-frequency response condition or magnetizing inductance for the 1:32 parallel-primary connection. The datasheet's 1:16 open-secondary response therefore cannot be transferred directly to 1:32.

Source: Lundahl LL1941 datasheet, document R101123:
`https://www.lundahltransformers.com/wp-content/uploads/datasheets/1941.pdf`

## 3. Inferred 1:16 magnetizing-inductance lower bound

For a first-order shunt-Lm model, the −1 dB point at 10 Hz requires:

[
L_{m,min}=\frac{R_{source}+R_{primary}}{2\pi f\sqrt{10^{1/10}-1}}
]

Using 10 Ω source resistance and 1.6 Ω series-primary DCR gives approximately **0.363 H** primary-referred. This is an inference from the manufacturer's stated 1:16 test condition, not a measured Lm value and not a validated equivalent circuit.

For two identical primary windings in parallel, ideal uncoupled winding scaling gives (L_{m,1:32}=L_{m,1:16}/4), or approximately **0.09075 H**. This is a sensitivity assumption, not a manufacturer 1:32 specification or actual LL1941 measurement.

## 4. Loaded 20 Hz requirement comparison

The existing loaded-Lm calculation gives the following primary-referred inductance required for no more than 1 dB loss at 20 Hz:

| Cartridge | Ratio | 40 Ω load | 100 Ω load | 500 Ω load |
|---|---:|---:|---:|---:|
| DL-103 | 1:16 | 0.310750 H | 0.459896 H | 0.600576 H |
| DL-103 | 1:32 | 0.312730 H | 0.451833 H | 0.587276 H |
| Quintet Red | 1:16 | 0.109695 H | 0.123876 H | 0.132218 H |
| Quintet Red | 1:32 | 0.097505 H | 0.107858 H | 0.114142 H |

*The DL-103 40 Ω column values are characterization only and are not acceptable operating settings; the cartridge manufacturer's recommended minimum load is ≥100 Ω.

Comparing these requirements with the inferred 1:16 test lower bound of 0.363 H:
- The DL-103 40 Ω setting is not an acceptable operating load. Its corrected 1:16 100 Ω and 500 Ω settings require 0.459896 H and 0.600576 H respectively, both above the inferred 0.363 H scenario.
- 1:16 has substantial modeled margin for Quintet Red across all three loads.
- The ideal 1:32 Lm sensitivity of 0.09075 H falls below all valid 1:32 loaded requirements. The smallest shortfall is Quintet Red at 40 Ω (0.097505 H required versus 0.09075 H inferred), corresponding to approximately 1.14 dB predicted loss at 20 Hz. Quintet Red 100/500 Ω require 0.107858/0.114142 H; DL-103 100/500 Ω require 0.451833/0.587276 H.

The 1:32 result is not a rejection based on measured hardware. It is a warning that the 1:16 manufacturer test does not substantiate the 1:32 low-frequency performance.

## 5. Engineering recommendation

**Preferred candidate pending measurement: use the LL1941 1:16 connection for both DL-103 and Quintet Red.**

Reasons:
1. It is the only LL1941 connection for which the manufacturer publishes a defined low-frequency response test.
2. It avoids the ideal 4:1 primary-Lm reduction associated with parallel primaries.
3. For Quintet Red, the 1:16 candidate has ample first-order loaded-Lm margin at 40–500 Ω.
4. For DL-103, 40 Ω is not an acceptable operating load. The corrected 1:16 100 Ω and 500 Ω networks require 0.459896 H and 0.600576 H respectively, both above the inferred 0.363 H scenario; no valid DL-103 setting is presently substantiated by that inference.
5. The 1:32 ratio increases output level and improves the modeled partial S/N, but it also increases phono-stage drive and leaves the low-frequency response unsubstantiated. The Quintet Red 1:32 case also requires separate overload/headroom review at the resulting higher level.

The 1:32 connection should remain an optional sensitivity case, not the baseline, unless actual connected-primary Lm and loaded complex response demonstrate the 20 Hz requirement with margin. If measured Lm is unavailable, the 1:16 choice is the more traceable engineering path.

## 6. Required evidence before ratio selection

For the actual LL1941 transformer and each connection:
1. Measure primary-referred magnetizing inductance at a stated test frequency, level, winding configuration and temperature.
2. Measure loaded complex frequency response with 7 Ω and 40 Ω cartridge source models and the actual 40/100/500 Ω secondary load networks.
3. Measure 20 Hz output versus input level to identify core nonlinearity and level-dependent low-frequency loss.
4. Measure loaded high-frequency response to characterize leakage/capacitance resonance.
5. Verify the complete MM chain's overload margin using the selected ratio and actual cartridge output envelope.

The 1:16 manufacturer's open-secondary 10 Hz specification is not a substitute for these loaded measurements.

## 7. Limitations

The Lm inference uses a one-pole model. It excludes leakage inductance, winding capacitance, core loss, nonlinear permeability, frequency-dependent winding resistance, cartridge inductance, cable capacitance, source impedance variation, level-dependent core behavior and transformer-to-transformer spread. Ideal Lm scaling from 1:16 to 1:32 is not validated for the physical LL1941.

No transformer measurement, SPICE simulation, physical listening test, circuit approval or G2 gate closure is claimed. No requirements or approved decisions are changed.


## Erratum — DL-103 minimum loading versus inferred 1:16 Lm scenario — 2026-12-01

The original Section 5, item 4, incorrectly described 1:16 at 40 Ω as the only DL-103 setting supported by the inferred 0.363 H magnetizing-inductance scenario without reconciling the cartridge manufacturer's minimum recommended load. The DL-103 minimum load is 100 Ω; the 40 Ω setting is therefore not an acceptable DL-103 operating candidate and must not be used to support the recommendation.

The 1:16 loaded-Lm calculation was independently re-evaluated using the E96 secondary-load arrangements, 210 Ω secondary DCR, 1.6 Ω primary DCR, 40 Ω cartridge source resistance, 20 Hz and the first-order shunt-Lm model. Results:

| DL-103 cartridge load target | Calculated cartridge load | Required primary Lm for ≤1 dB loss at 20 Hz | Calculated loss at Lm = 0.363 H |
|---:|---:|---:|---:|
| 40 Ω | 40.009 Ω | 0.3123 H | −0.7615 dB |
| 100 Ω | 100.240 Ω | 0.4576 H | −1.4966 dB |
| 500 Ω | 498.514 Ω | 0.6003 H | −2.3252 dB |

Accordingly, **none of the tested DL-103 load settings is presently substantiated as meeting both the ≥100 Ω cartridge loading recommendation and the ≤1 dB / 20 Hz first-order response criterion using the 0.363 H inferred scenario**. At the minimum acceptable 100 Ω load, actual primary-referred Lm would need to be at least 0.458 H in this model; engineering margin and physical loaded-response evidence are still required. The 500 Ω setting requires at least 0.600 H in the same model.

The 0.363 H value remains an inference from the manufacturer's 1:16, 10 Hz, 10 Ω-source, open-secondary response condition. It is not a measured Lm value, does not establish a lower or upper bound for every physical transformer under loaded conditions, and does not prove that the LL1941 fails. The actual loaded complex response and Lm must be measured with the intended cartridge-source model and load network.

For Quintet Red (7 Ω source), the same 1:16 calculation gives required Lm of 0.1099 / 0.1237 / 0.1322 H at 40 / 100 / 500 Ω respectively, with corresponding losses of −0.1018 / −0.1287 / −0.1467 dB at 0.363 H. This is a first-order analytical screen only.

**Corrected engineering disposition:** retain 1:16 as the more traceable LL1941 connection for further investigation because it is the only connection with a published manufacturer low-frequency response condition. Do not claim that a DL-103 load has been substantiated. For DL-103, proceed only with ≥100 Ω loading and require measured Lm / loaded response to demonstrate the 20 Hz target with margin. Keep 1:32 as an unsubstantiated alternative pending its own measurements. No ratio or cartridge load is selected or approved.

**Cross-check:** the cartridge-load calculation was independently checked from the reflected secondary load and winding DCR; the attenuation was independently evaluated from |H| = f / sqrt(f² + fc²), fc = Req/(2πLm). No transformer measurement, SPICE simulation or physical test was performed. The committed calculation scripts were inspected but not executed from a project checkout.

This erratum supersedes Section 5, item 4, and any implication elsewhere in this recommendation that the DL-103 40 Ω setting is acceptable. No requirements or approved decisions are changed; G2 remains OPEN.


## Corrected complete-interface E96 reconciliation — 2026-12-02

The Section 4 table and comparisons above now use the corrected complete-MM-interface E96 networks. They supersede the 2026-12-01 erratum's earlier resistive-only thresholds and its older 1:16 calculated cartridge-load values.

| Cartridge | Ratio | Load target | Corrected external network | Cartridge-referred real impedance at 1 kHz | Required primary Lm at 20 Hz |
|---|---:|---:|---|---:|---:|
| DL-103 | 1:16 | 100 Ω | 59 kΩ ∥ 47 kΩ | 101.987 Ω | 0.459896 H |
| DL-103 | 1:16 | 500 Ω | 147 kΩ; 47 kΩ removed | 500.915 Ω | 0.600576 H |
| DL-103 | 1:32 | 100 Ω | 116 kΩ; 47 kΩ removed | 101.827 Ω | 0.451833 H |
| DL-103 | 1:32 | 500 Ω | 1.24 MΩ; 47 kΩ removed | 501.226 Ω | 0.587276 H |
| Quintet Red | 1:16 | 40 Ω | 12.1 kΩ ∥ 47 kΩ | 39.650 Ω | 0.109695 H |
| Quintet Red | 1:16 | 100 Ω | 59 kΩ ∥ 47 kΩ | 101.987 Ω | 0.123876 H |
| Quintet Red | 1:16 | 500 Ω | 147 kΩ; 47 kΩ removed | 500.915 Ω | 0.132218 H |
| Quintet Red | 1:32 | 40 Ω | 402 kΩ ∥ 47 kΩ | 40.023 Ω | 0.097505 H |
| Quintet Red | 1:32 | 100 Ω | 116 kΩ; 47 kΩ removed | 101.827 Ω | 0.107858 H |
| Quintet Red | 1:32 | 500 Ω | 1.24 MΩ; 47 kΩ removed | 501.226 Ω | 0.114142 H |

The corrected 1:32 DL-103 100 Ω/500 Ω settings are above 100 Ω real part at 1 kHz; therefore the older fixed-47-kΩ conclusion that 1:32 DL-103 is categorically below 100 Ω is withdrawn. This does not establish broadband resistive loading: the nominal 20 kHz cartridge-referred magnitude is approximately 70 Ω for 1:32/100 Ω and 94 Ω for 1:32/500 Ω due to the complete interface capacitance. The complex-load sweep and tolerance extension remain controlling for frequency-dependent interpretation.

The 1:16 connection remains the preferred candidate because it is the only LL1941 connection with a published manufacturer low-frequency response condition. The corrected 5× four-triode screen additionally finds the 1:32 Quintet Red cases outside the current D-026 phase solver's solution domain at maximum volume; this is a model-domain warning, not a physical transformer failure. See `docs/G2_MM_FULL_CHAIN_SELECTABLE_LOAD_1KHZ_SCREEN_REV0_1.md` and `docs/G2_G3_D026_PHONO_STRESS_FEASIBILITY_REV0_1.md`.

**Disposition unchanged:** 1:16 remains the conservative default candidate; no ratio or cartridge load is approved. The 0.363 H and 0.09075 H values remain inferred/sensitivity scenarios, not measurements. G2 remains OPEN.


## 8. Correction — actual compensated 49.3 kΩ MM input termination (2026-12-02)

**Supersession:** The 2026-12-02 complete-interface table immediately above still used a 47 kΩ external shunt resistor while also including the 1 MΩ grid-return branch. The actual MM input candidate uses 49.3 kΩ at the common input node; together with the coupled 1 MΩ grid return this gives approximately 47 kΩ effective resistive termination at 1 kHz. The current LL1941 load, Lm and tolerance calculations use the corrected physical resistor and E96 branches.

| Cartridge | Ratio | Load target | Corrected external network | Zcart at 1 kHz | Required primary Lm at 20 Hz |
|---|---:|---:|---|---:|---:|
| DL-103 | 1:16 | 100 Ω | 59 kΩ ∥ 49.3 kΩ | 104.571 − j1.364 Ω | 0.463302 H |
| DL-103 | 1:16 | 500 Ω | 147 kΩ; 49.3 kΩ removed | 500.915 − j32.616 Ω | 0.600576 H |
| DL-103 | 1:32 | 100 Ω | 116 kΩ; 49.3 kΩ removed | 101.827 − j5.371 Ω | 0.451833 H |
| DL-103 | 1:32 | 500 Ω | 1.24 MΩ; 49.3 kΩ removed | 501.226 − j141.481 Ω | 0.587276 H |
| Quintet Red | 1:16 | 40 Ω | 12.1 kΩ ∥ 49.3 kΩ | 40.005 − j0.185 Ω | 0.109882 H |
| Quintet Red | 1:16 | 100 Ω | 59 kΩ ∥ 49.3 kΩ | 104.571 − j1.364 Ω | 0.124122 H |
| Quintet Red | 1:16 | 500 Ω | 147 kΩ; 49.3 kΩ removed | 500.915 − j32.616 Ω | 0.132218 H |
| Quintet Red | 1:32 | 40 Ω | 287 kΩ ∥ 49.3 kΩ | 40.016 − j0.812 Ω | 0.097502 H |
| Quintet Red | 1:32 | 100 Ω | 116 kΩ; 49.3 kΩ removed | 101.827 − j5.371 Ω | 0.107858 H |
| Quintet Red | 1:32 | 500 Ω | 1.24 MΩ; 49.3 kΩ removed | 501.226 − j141.481 Ω | 0.114142 H |

The DL-103 40 Ω setting remains excluded from normal operation. The corrected 1:16 / 100 Ω candidate is 104.571 Ω real at 1 kHz and requires 0.463302 H for the stated ≤1 dB incremental-Lm-loss screen. At the hypothetical 0.363 H scenario, its modeled additional loss is −1.5284 dB. The 500 Ω threshold remains 0.600576 H.

This correction does not change the ratio recommendation: 1:16 remains the more traceable working candidate because Lundahl publishes its low-frequency response condition only for 1:16. The loaded response of the actual LL1941 remains unmeasured; the 0.363 H scenario remains an inference, not a component specification. No ratio/load approval or G2 gate closure is implied.
