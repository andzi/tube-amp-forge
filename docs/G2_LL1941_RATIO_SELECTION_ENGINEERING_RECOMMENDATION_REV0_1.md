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
| DL-103 | 1:16 | 0.312 H | 0.458 H | 0.600 H |
| DL-103 | 1:32 | 0.313 H | 0.450 H | 0.585 H |
| Quintet Red | 1:16 | 0.110 H | 0.124 H | 0.132 H |
| Quintet Red | 1:32 | 0.098 H | 0.108 H | 0.114 H |

Comparing these requirements with the inferred 1:16 test lower bound of 0.363 H:
- 1:16 is conditionally adequate for DL-103 at 40 Ω in this first-order model, but 100 Ω and 500 Ω need more than the inferred lower bound.
- 1:16 has substantial modeled margin for Quintet Red across all three loads.
- The ideal 1:32 Lm sensitivity of 0.09075 H falls below all four 1:32 loaded requirements. The smallest shortfall is Quintet Red at 40 Ω (0.0975 H required versus 0.09075 H inferred), corresponding to approximately 1.14 dB predicted loss at 20 Hz. DL-103 1:32 is substantially worse.

The 1:32 result is not a rejection based on measured hardware. It is a warning that the 1:16 manufacturer test does not substantiate the 1:32 low-frequency performance.

## 5. Engineering recommendation

**Preferred candidate pending measurement: use the LL1941 1:16 connection for both DL-103 and Quintet Red.**

Reasons:
1. It is the only LL1941 connection for which the manufacturer publishes a defined low-frequency response test.
2. It avoids the ideal 4:1 primary-Lm reduction associated with parallel primaries.
3. For Quintet Red, the 1:16 candidate has ample first-order loaded-Lm margin at 40–500 Ω.
4. For DL-103, 1:16 at 40 Ω is the only one of the tested load settings supported by the inferred 0.363 H lower bound; 100 Ω and 500 Ω remain conditional on actual Lm.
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
