# D-026 ECC83 + Parallel ECC99 RCA — Nonlinear Cascade and Headroom Screen

**Revision:** 0.1  
**Date:** 2026-12-01  
**Status:** Quasi-static nonlinear cascade calculation; candidate models only  
**Requirements:** PERF-002, PERF-003, PERF-004, PERF-005, PERF-011; G1/G4 output interface  
**Calculation:** analysis/line_stage/g3_d026_ecc99_nonlinear_cascade.py

## 1. Objective and method

Cascade the existing D-026 ECC83 global-feedback line-stage nonlinear phase solver into the G4 parallel-ECC99 RCA cathode-follower nonlinear solver. Unlike the earlier conservative THD magnitude sum, this calculation feeds the **actual distorted D-026 output waveform** into the ECC99 grid model and extracts H2–H10 at the RCA output.

The D-026 nonlinear model uses the proposed 1 MΩ ECC99 grid-return load instead of its earlier 100 kΩ calculation placeholder. The ECC99 output model retains the 10 kΩ load, 2.8 kΩ common cathode resistor, 22 Ω ballast per triode and +96.4099 V grid reference. The tone network, T-pad and E88CC buffer are linear at 1 kHz; their transfer is used to calculate the required external source level.

This is a quasi-static phase-domain calculation using third-party Koren models. It is not SPICE, a time-domain transient simulation or physical validation.

## 2. Interface and operating assumptions

- D-026 output load: proposed 1 MΩ common ECC99 grid return to +96.41 V reference.
- ECC99: two sections in parallel, each with its own 22 Ω cathode ballast, common 2.8 kΩ cathode resistor, 10 kΩ output load.
- ECC99 grid reference: +96.4099 V; treated as AC-stiff.
- Existing D-026 220 µF output coupling and ECC99 220 µF output coupling capacitors are treated as AC shorts at 1 kHz.
- ECC99 input grid stoppers (proposed 1 kΩ per section) have no signal drop in this no-grid-current calculation.
- The manufacturer Cg/k and Cg/a capacitances are omitted from the quasi-static nonlinear solver; at 1 kHz their effect on the 1 MΩ interface is small. They are included in the separate integrated AC MNA.
- T-pad maximum-volume gain = 0.5; E88CC buffer gain = 0.959813. The tone-network transfer to the D-026 input is taken from the integrated datasheet-capacitance MNA at 1 kHz, flat controls.

## 3. Cascade results

| RCA output | D-026 input | D-026 output / ECC99 grid drive | Source input, max volume / flat tone | D-026-only THD | Cascaded RCA THD |
|---:|---:|---:|---:|---:|---:|
| 1.000 V RMS | 0.079128 V RMS | 1.073017 V RMS | 0.349289 V RMS | 0.002494% | **0.003713%** |
| 5.000 V RMS | 0.395661 V RMS | 5.365246 V RMS | 1.746541 V RMS | 0.012631% | **0.018646%** |

The external source levels include the maximum-volume T-pad, E88CC buffer and flat tone-network transfer. They are model-derived levels, not a required source sensitivity specification.

### Numerical convergence

The root was solved at 1024 phase samples, then repeated at 2048 samples using the same input amplitude:

| RCA target | 1024-point cascade THD | 2048-point cascade THD | Difference |
|---:|---:|---:|---:|
| 1 V RMS | 0.003713260% | 0.003713230% | 0.000000030 percentage points |
| 5 V RMS | 0.018645638% | 0.018645884% | 0.000000246 percentage points |

Output RMS remained within approximately 11 nV of the target at the 2048-point repeat. This checks phase-sampling convergence only; it is not an independent model or simulator cross-check.

## 4. THD limit comparison

The approved connector limits used in the existing G1/G4 reports are 0.010% at 1 V RMS and 0.100% at 5 V RMS into 10 kΩ.

| RCA output | Direct nonlinear cascade | Limit | Margin to limit |
|---:|---:|---:|---:|
| 1 V RMS | **0.003713%** | 0.010% | 62.9% below limit |
| 5 V RMS | **0.018646%** | 0.100% | 81.4% below limit |

For comparison, a conservative sum of separate stage THD magnitudes (no harmonic cancellation credited) is:
- 1 V: 0.002494% D-026 + 0.00621% ECC99 = **0.008704%**.
- 5 V: 0.012631% D-026 + 0.03116% ECC99 = **0.043791%**.

Both conservative sums also remain below the limits. The direct cascade result is lower because it preserves the harmonic phase relationships between stages; do not treat that reduction as a production guarantee.

## 5. Signal headroom and operating-point ranges

### D-026 ECC83 stage

| Quantity | 1 V RCA | 5 V RCA |
|---|---:|---:|
| Q1 plate range | 197.276–197.448 V | 196.930–197.790 V |
| Q2 plate range | 195.786–198.938 V | 189.471–205.234 V |
| Q3 follower cathode range | 79.247–82.282 V | 73.175–88.350 V |
| Q3 current range | 1.923–2.095 mA | 1.578–2.440 mA |
| Q1 plate dissipation, average / peak | 0.1514 / 0.1515 W | 0.1514 / 0.1519 W |
| Q2 plate dissipation, average / peak | 0.1514 / 0.1547 W | 0.1510 / 0.1669 W |
| Q3 plate dissipation, average / peak | 0.3399 / 0.3514 W | 0.3384 / 0.3944 W |
| Q3 40.2 kΩ cathode-resistor power, average / peak | 0.1623 / 0.1684 W | 0.1630 / 0.1942 W |

The gain-stage plate voltages and follower current remain within the model's valid positive-current trajectory. No grid current is represented.

### Parallel ECC99 RCA output stage

| Quantity | 1 V RCA | 5 V RCA |
|---|---:|---:|
| Grid-to-cathode voltage range | −4.016 to −3.823 V | −4.405 to −3.443 V |
| Plate-to-cathode voltage range | 148.249–151.092 V | 142.561–156.774 V |
| Current per triode | 17.523–18.169 mA | 16.230–19.463 mA |
| Plate dissipation per triode, average / peak | 2.671 / 2.694 W | 2.665 / 2.775 W |
| Common cathode-node range | 98.523–101.351 V | 92.869–107.011 V |
| 2.8 kΩ common cathode-resistor power, average / peak | 3.567 / 3.669 W | 3.576 / 4.090 W |
| 22 Ω ballast power per triode, average / peak | 7.01 / 7.26 mW | 7.04 / 8.33 mW |

The grid-to-cathode voltage remains at least 3.44 V negative at the 5 V output condition, so the model does not approach positive-grid operation. The ECC99 average plate dissipation is 2.665 W/section at 5 V output, below the conservative 3.5 W/section working limit by 0.835 W. Peak instantaneous dissipation is 2.775 W/section.

**Thermal consequence:** the 2.8 kΩ common cathode resistor dissipates 3.576 W average and reaches 4.090 W instantaneous peak in the 5 V output waveform. Resistor thermal rating is governed by average power; the peak is an instantaneous electrical/thermal-stress indicator. Retain a 10 W resistor rating class as the minimum candidate starting point, with actual chassis temperature, ventilation, mounting and manufacturer derating reviewed before component release.

## 6. ECC99 plate-dissipation source note

JJ datasheet copies are inconsistent in the accessible sources: several JJ-branded copies/specification transcriptions state Wa=3.5 W, while one JJ-branded PDF mirror states Wa=5 W without a per-section qualifier. The conservative 3.5 W per-triode value is retained for this screen until the exact current manufacturer datasheet revision and interpretation are confirmed. The 5 V waveform average is 2.665 W/section (2.775 W instantaneous peak), below the conservative 3.5 W/section working interpretation.

This rating ambiguity does not change the calculated capacitance values used in the Rev 0.2 integrated AC MNA.

## 7. Engineering interpretation and next stage

1. The proposed 1 MΩ ECC99 input load produces a D-026 input requirement of approximately 0.396 V RMS for 5 V RMS RCA output.
2. The complete modeled source requirement is approximately 1.747 V RMS at maximum volume and flat tone for 5 V RCA output. A 2 V RMS source therefore has a modest nominal input-level margin in this model.
3. Direct nonlinear cascade THD is below the 1 V and 5 V limits; the conservative separate-stage magnitude sums are also below the limits.
4. The ECC99 grid remains negative throughout the modeled output waveform; the output stage does not enter positive-grid operation in the quasi-static model.
5. The common 2.8 kΩ cathode resistor is the dominant thermal component (3.576 W average, 4.090 W instantaneous peak at 5 V); 10 W rating class and thermal derating are required starting assumptions.
6. The 1 V THD limit retains less margin under the conservative stage-sum method than the direct cascade result suggests. Keep tube spread, section mismatch, aging and physical measurement as open verification items.

Next: perform nonlinear corner analysis for ECC83/ECC99 parameter spread and resistor tolerances, then verify the exact bias-reference impedance and output-stage thermal design. No requirements or approved decisions are changed; no G1/G4 gate is closed.

## 8. Limitations

- Third-party Koren models are used; neither model is manufacturer-supplied or validated across the complete signal trajectory.
- No grid-current model, tube/section mismatch, production spread, aging or microphonics.
- No inter-electrode capacitances, coupling-capacitor ESR/ESL, cable capacitance or layout parasitics in the nonlinear phase-domain solver.
- Tone network and T-pad/buffer are treated as linear; only their 1 kHz transfer is used for source-level allocation.
- No PSU/heater coupling, bias-reference noise/impedance, thermal coupling, relay/contact behavior or two-channel interaction.
- No SPICE simulation, physical measurement or safety review.

## 9. Sources

1. docs/G1_ECC83S_GLOBAL_FEEDBACK_LINE_STAGE_CANDIDATE_REV0_4.md and analysis/line_stage/ecc83_global_feedback_line_stage_screen.py.
2. docs/G4_RCA_ECC99_PARALLEL_CATHODE_FOLLOWER_SCREEN_REV0_1.md and analysis/rca/ecc99_parallel_cathode_follower_screen.py.
3. docs/G3_D026_ECC99_INTEGRATED_RCA_MNA_REV0_2.md and analysis/line_stage/g3_tone_d026_ecc99_integrated_mna_rev0_2.py.
4. JJ ECC99 datasheet copies: R-Type, https://www.r-type.org/pdfs/ecc99-jj.pdf (Wa=3.5 W; Ca=0.91/0.81 pF); The Tube Store, https://www.thetubestore.com/lib/thetubestore/JJ-ECC99.pdf (Wa=5 W; Ca=0.91/0.81 pF); JJtubes.eu, https://www.jjtubes.eu/image/data/preamplifying/ECC99.pdf (Wa=5 W; Ca=0.91/0.91 pF); JJ official product page, https://www.jj-electronic.com/en/ecc99. Secondary interpretations of the 3.5 W value as per-section include https://tubemaze.biz/tube-reference/ecc99/ and https://valvelibrary.net/types/ecc99. Use 3.5 W/section as the conservative working limit pending exact current manufacturer revision confirmation.

No SPICE simulation, physical measurement, requirement verification, design approval or G1/G4 gate closure is claimed.
