# D-026 + Independent-Branch ECC99 RCA Nonlinear Cascade Screen

**Revision:** 0.1  
**Date:** 2026-12-01  
**Status:** Quasi-static phase-domain calculation; candidate topology only  
**Affected requirements:** PERF-002, PERF-005, PERF-011; G3/D-026/G4 interface  
**Calculation:** `analysis/line_stage/g3_d026_ecc99_independent_branch_nonlinear_cascade.py`

## 1. Objective

Extend the integrated independent-branch small-signal MNA with a nonlinear 1 kHz cascade calculation. The D-026 ECC83S output waveform, including its harmonics, drives two independent ECC99 cathode-follower branches. Determine the source input required for 1 V RMS and 5 V RMS at the RCA connector into 10 kΩ, the cascaded H2–H10 THD and device dissipation.

This is a quasi-static phase-domain Koren calculation, not SPICE or physical validation.

## 2. Model and signal allocation

- D-026 nonlinear model: existing project two-gain-stage/global-feedback ECC83S solver, with output load set to **975 kΩ**, matching two 1.95 MΩ grid returns in parallel for the two ECC99 grids.
- ECC99: third-party JJ Koren model; one section per branch, each with 5.6 kΩ cathode resistor and 22 Ω / 470 µF output branch.
- Both branches are driven in phase and have equal candidate Q points. Each branch is solved against an equivalent 20 kΩ load because two equal branches share the 10 kΩ RCA load.
- The 220 µF D-026 output coupling capacitor removes the D-026 waveform's DC component before ECC99 grid drive.
- At 1 kHz, the 470 µF output capacitor reactance is approximately 0.339 Ω and is treated as an AC short in the nonlinear solver.
- Tone controls are centered. The tone network is linear and included in the 1 kHz source-to-D-026-grid gain using the integrated independent-branch MNA.
- Maximum-volume T-pad gain = 0.5; E88CC buffer gain = 0.959813; assumed buffer source resistance = 150 Ω.
- Integrated MNA source-to-D-026-grid gain at 1 kHz = 0.491631 V/V (−6.1672 dB). This is the tone network and D-026 input coupling/grid network, excluding the T-pad and E88CC gain.

The source input quoted below is upstream of the T-pad and E88CC buffer. The D-026 waveform solver takes its input at the first grid after the tone network and coupling/stopper network.

## 3. Calculated performance

| Quantity | 1 V RMS RCA output | 5 V RMS RCA output |
|---|---:|---:|
| Required preamp source input, maximum volume / flat tone | **0.3341 V RMS** | **1.6705 V RMS** |
| D-026 first-grid input | 0.07882 V RMS | 0.39414 V RMS |
| D-026 output / ECC99 grid drive | 1.06889 V RMS | 5.34461 V RMS |
| D-026-only H2–H10 THD | 0.002485% | 0.012580% |
| Cascaded RCA H2–H10 THD | **0.003703%** | **0.018595%** |
| ECC99 average plate dissipation / section | 2.6812 W | 2.6757 W |
| ECC99 peak plate dissipation / section | 2.7040 W | 2.7853 W |
| ECC99 cathode-resistor average / peak power | 1.7974 / 1.8483 W | 1.8018 / 2.0600 W |

At 1 V RMS, the calculated cascaded THD is below PERF-002's 0.01% target by a factor of approximately 2.70. At 5 V RMS, it is below PERF-005's 0.1% target by a factor of approximately 5.38. These are model margins only; no requirement is verified.

## 4. ECC99 operating envelope during the cascade

| Quantity | 1 V RMS | 5 V RMS |
|---|---:|---:|
| Grid-to-cathode voltage | −4.009 to −3.817 V | −4.397 to −3.437 V |
| Section current | 17.591 to 18.238 mA | 16.298 to 19.533 mA |
| Plate-to-cathode voltage | 148.262 to 151.093 V | 142.595 to 156.753 V |
| Maximum average plate dissipation in the phase sweep | 2.704 W | 2.785 W |
| Maximum cathode-resistor instantaneous power | 1.848 W | 2.060 W |

The model keeps Vgk negative over the full 5 V RMS waveform, so it predicts no positive-grid conduction. The third-party Koren model does not model grid current; this is not proof that real JJ ECC99 sections remain free of grid current under all production and temperature conditions.

The D-026 maximum plate dissipation at 5 V RMS RCA output is 0.1519 W (stage 1), 0.1668 W (stage 2) and 0.3943 W (follower). The D-026 follower cathode-resistor peak dissipation is 0.1941 W.

## 5. Numerical sampling cross-check

The output level was solved using 1,024 phase samples, then repeated at the same input peak with 2,048 samples:

| Target | 1,024-point RMS | 2,048-point RMS | 1,024-point THD | 2,048-point THD |
|---|---:|---:|---:|---:|
| 1 V | 1.000000001 V | 1.000000001 V | 0.003703020% | 0.003703066% |
| 5 V | 5.000000013 V | 5.000000006 V | 0.018594629% | 0.018594758% |

The sampling repeat changes THD by less than 1.3e−7 percentage points. This checks numerical sampling convergence only, not model accuracy.

## 6. Engineering disposition

The independent-branch ECC99 alternative has adequate calculated 1 kHz distortion and plate-dissipation margin at 1 V RMS and 5 V RMS into 10 kΩ in the stated quasi-static model. The required maximum-volume source input for 5 V RMS RCA output is approximately 1.67 V RMS with flat tone.

Carry the result as a candidate engineering screen, not as design approval. Next nonlinear work should include the worst tone-control positions, input-source level envelope, section mismatch and reference/bias-source interactions. The bias reference, per-section B+ protection and output DC disconnect must be integrated before a final output-stage recommendation.

## 7. Limitations

- Third-party Koren models for ECC83S and ECC99; no manufacturer curve validation across the full signal trajectory.
- No tube/section spread, ageing, temperature, grid current, microphonics or heater coupling.
- The two ECC99 sections are identical in the nonlinear solver; section mismatch is omitted.
- Tone controls are centered; boost/cut settings are not included in this nonlinear cascade.
- Linear tone/E88CC/T-pad transfer is represented by 1 kHz MNA allocation; no wideband nonlinear interaction is modeled.
- 470 µF output coupling capacitors are treated as AC shorts at 1 kHz; ESR/ESL/leakage and transients are omitted.
- No output cable, relay/contact, PSU impedance, bias-reference noise/ripple, startup or fault state.
- No SPICE simulation, physical measurement or qualified safety review.

No requirements or approved decisions are changed. G3/G4 gates remain open.
