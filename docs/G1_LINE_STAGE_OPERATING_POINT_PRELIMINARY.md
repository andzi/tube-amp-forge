# G1 Line Stage — Preliminary Operating Point and Gain Allocation

**Revision:** 0.2  
**Status:** Proposed operating-point set for simulation; not approved or frozen  
**Gate:** G1 architecture / G3 tone-control and G4 output-stage dependencies  
**Date:** 2026-11-30T00:14:53+02:00 (initial Git commit; converted from GitHub UTC timestamp)

## 1. Objective and requirements

Translate the current system gain allocation into a plausible tube-only line-stage operating point. Relevant requirements: SYS-002, PERF-001 through PERF-009, PERF-011 through PERF-015, OUT-001/002/007/009 and CTRL-003.

## 2. Confirmed inputs and assumptions

- Approved line-stage connector gain range: +6 to +12 dB.
- Leading system target: approximately +10 dB from LINE input to output connector, with tone flat and volume maximum.
- Candidate 50 kΩ T-pad volume control insertion loss: approximately 6.02 dB at maximum setting.
- Candidate passive tone network flat insertion loss: approximately 6.0 dB. This remains a G3 proposal, not a selected topology.
- Candidate output-stage corrections from G4: RCA approximately −0.62 dB; XLR closed-loop gain plus mode-specific input pad is intended to be approximately 0 dB overall.
- The 50 kΩ output-stage input is a conservative stress load for this calculation. G4's current proposal is approximately 1 MΩ nominal and at least 100 kΩ minimum, subject to the actual balanced/single-ended topology; none is approved.
- ECC83S Koren model is used for analytical operating-point and small-signal calculations. The source library and validation limitations are recorded in `simulation/models/README.md`.

## 3. Proposed per-channel line-stage topology

1. Common volume control and passive tone network, driven by the E88CC volume buffer.
2. JJ ECC83S first triode: common-cathode voltage-gain stage.
3. JJ ECC83S second triode: cathode follower.
4. Output-mode relay routes the signal to the dedicated RCA or XLR tube output stage. The XLR branch includes a mode-specific input pad as required by the G4 gain analysis.

The physical DIRECT switch must preserve the matched reference attenuation assumed in the G3 tone-control gain budget. The bypass network must be verified for level match, source/load impedance and switching transients.

## 4. Candidate ECC83S gain-stage operating point

| Parameter | Candidate |
|---|---:|
| B+ | 250 V |
| Plate resistor | 47 kΩ |
| Cathode resistor | 2.26 kΩ, unbypassed |
| Ia | 0.829 mA |
| Plate voltage | 211.05 V |
| Cathode voltage | 1.873 V |
| Plate-to-cathode voltage | 209.18 V |
| gm | 1.428 mA/V |
| rp | 66.77 kΩ |
| μ (model local value) | 95.34 |
| Plate dissipation | 0.173 W |
| Small-signal gain at 1 kHz into 1 MΩ | +22.274 dB |
| Output resistance estimate | 40.34 kΩ |
| Miller input capacitance estimate | 35.9 pF |

The stage is deliberately unbypassed to set gain and reduce sensitivity to cathode-bypass component behavior. The output node drives the following ECC83S grid through a coupling capacitor; it does not directly drive the RCA/XLR connector.

## 5. Candidate ECC83S cathode follower

| Parameter | Candidate |
|---|---:|
| Plate rail | 250 V |
| Grid DC reference | 80 V |
| Cathode resistor | 40.2 kΩ |
| Load | 50 kΩ resistive stress case at output-stage input |
| Ia | 2.009 mA |
| Cathode voltage | 80.765 V |
| Vgk | −0.765 V |
| Plate-to-cathode voltage | 169.235 V |
| gm | 1.999 mA/V |
| rp | 49.02 kΩ |
| Plate dissipation | 0.340 W |
| Cathode-resistor dissipation | 0.162 W |
| Output resistance estimate | 500 Ω |
| Gain into 50 kΩ | −0.279 dB |

A 1 W cathode resistor is a preliminary rating class, subject to thermal derating and fault review. The actual output-stage input impedance must be confirmed at G4; the 50 kΩ case is retained as a conservative stress test.

## 6. Integrated line gain

| Block | Gain |
|---|---:|
| ECC83S common-cathode gain stage | +22.274 dB |
| ECC83S cathode follower into 50 kΩ | −0.279 dB |
| **Active line block** | **+21.995 dB** |
| 50 kΩ T-pad at maximum setting | −6.02 dB |
| Passive tone network, flat | −6.00 dB |
| **Gain before dedicated output stage** | **+9.975 dB** |

Including the G4 output-stage corrections:
- RCA: approximately +9.36 dB connector gain.
- XLR: approximately +9.98 dB connector gain, assuming the proposed feedback and mode-specific input pad achieve approximately unity net XLR output-stage transfer.

Both are within the approved +6 to +12 dB range. The small difference between RCA and XLR is not yet a requirement violation; exact matching may be adjusted after the complete output stages are simulated.

### Representative line-source levels

| LINE input | RCA output estimate | XLR output estimate |
|---:|---:|---:|
| 0.50 V RMS | 1.47 V RMS | 1.58 V RMS |
| 2.00 V RMS | 5.88 V RMS | 6.32 V RMS |
| 2.10 V RMS | 6.17 V RMS | 6.64 V RMS |

These are small-signal gain calculations at maximum volume and tone flat. PERF-005 requires at least 5 V RMS differential XLR output at the stated distortion limit; it does not define a maximum output ceiling. The volume control must attenuate high-level sources as required. Actual clipping, THD, overload recovery and 10 kΩ connector-load behavior belong to G4 simulation and verification.

## 7. Heater, B+ and thermal contribution

Per channel:
- ECC83S gain-stage current: approximately 0.829 mA.
- ECC83S cathode-follower current: approximately 2.009 mA.
- Total line-stage ECC83S B+ current: approximately 2.838 mA.

Stereo line stage:
- B+ current: approximately **5.68 mA**.
- Heater current: 2 × 0.30 A = **0.60 A at 6.3 V**, or **3.78 VA**.
- Candidate heater reference: 80 V. Nominal heater-cathode difference is approximately +78.1 V at the gain triode and −0.76 V at the follower. Both are within the cited ECC83S nominal heater-cathode rating, but cold start, shutdown and single-fault conditions remain open.

The line-stage B+ rail is provisionally 250 V. Actual DC power must be included in the per-rail power budget, not combined with unrelated rails using a single nominal voltage.

## 8. Model and calculation limitations

The JJ ECC83S Koren model predicts approximately 1.261 mA at its published 250 V / −2 V typical point versus the 1.2 mA datasheet value, with gm and rp within roughly 8%. This is adequate for an initial analytical screen but not a manufacturer-validated model. The calculations use local gm/rp and a small-signal model; they do not establish THD, noise, microphonics, tube spread, aging or parasitic behavior.

The passive tone-network transfer and its output impedance must be checked with the actual G3 circuit. The 50 kΩ output-stage input load is a conservative stress scenario, not a nominal interface or approved minimum. G4's proposed nominal input is approximately 1 MΩ with a ≥100 kΩ minimum, subject to topology-specific verification. The common output-mode relay, DIRECT reference pad and XLR input pad must be included in the full model.

The gain-stage input is estimated at 35.9 pF Miller capacitance in parallel with its 1 MΩ grid return. The tone network therefore sees a complex load of approximately 405.3 kΩ ∠−66.09° at 10 kHz, 216.4 kΩ ∠−77.50° at 20 kHz and 88.32 kΩ ∠−84.93° at 50 kHz, rather than a purely resistive 1 MΩ. The corrected calculation is documented in `docs/G3_PASSIVE_TONE_CONTROL_ANALYSIS.md` revision 0.6. The G3 Figure 3 reference reports about 0.3 dB flat-position deviation with a 100 kΩ load versus 0.03 dB at 1 MΩ; the present load approaches 81 kΩ at 50 kHz. This could consume a significant part of PERF-001's 0.5 dB allowance and must be checked in the integrated AC simulation. The 35.9 pF estimate is model-dependent. Earlier rough load magnitudes in this document are superseded by the corrected complex values in G3 tone analysis revision 0.6.

## 9. Safety and verification plan

- 250 V B+ and 80 V elevated heater/grid reference are hazardous DC domains.
- Verify ECC83S heater-cathode stress at cold start, warm-up, shutdown, open heater, loss of reference and loss of B+.
- Check plate/cathode resistor dissipation at high mains, tube variation and no-signal conditions.
- Run the full line-stage and tone network in LTspice using the curated Koren model, then include the dedicated output stages and their actual loads.
- Verify 10 Hz–50 kHz response, 1 kHz gain, clipping/headroom, THD, overload recovery, noise and output-stage stability.
- Repeat with resistor/capacitor tolerances, tube model variation and realistic source/load capacitance.
- Measure gain, response, THD, noise and channel balance on a safely constructed prototype under competent supervision.

No LTspice simulation, physical measurement or qualified safety review has been performed.

## 10. Sources

- JJ Electronic ECC83S datasheet: https://www.jj-electronic.com/images/stories/product/preamplifying_tubes/pdf/ecc83s.pdf
- Koren triode model source and curated JJ model provenance: https://github.com/smalcolmbrown/Koren_Tubes
- Project gain and output-stage integration: `docs/G1_SOURCE_AND_GAIN_BUDGET.md`, `docs/G4_OUTPUT_STAGE_COMPARISON.md`, `docs/G3_PASSIVE_TONE_CONTROL_ANALYSIS.md`, `docs/G3_VOLUME_CONTROL_COMPARISON.md`

**Evidence classification:** Operating points, small-signal gain, Miller capacitance and heater/B+ current are analytical Koren-model calculations. No SPICE simulation, physical measurement or gate approval is claimed.
