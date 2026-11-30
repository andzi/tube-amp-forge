# G1 ECC83S Two-Stage Global-Feedback Line-Stage Candidate

**Created:** 2026-11-30T18:24:18+02:00
**Updated:** 2026-11-30T18:48:27+02:00  
**Revision:** 0.4  
**Status:** Engineering-selected candidate under delegated authority; analytical screening only; not a frozen or approved circuit  
**Gate:** G1 OPEN  
**Requirements:** SYS-002, PERF-001…PERF-007, PERF-011, OUT-006, OUT-007, SIM-001  
**Decision:** D-026  
**Calculation script:** `analysis/line_stage/ecc83_global_feedback_line_stage_screen.py`  
**Tube model:** `simulation/models/JJ_Triodes_Koren.lib`, JJ-ECC83S subcircuit  
**Model provenance:** Third-party Koren library; see `simulation/models/README.md`. Not supplied or endorsed by JJ Electronic.

## 1. Objective and disposition

Replace the D-023-rejected unbypassed ECC83S single-gain-stage/follower circuit with a tube-only line/tone recovery stage that has an explicit global-feedback boundary. Preserve the approved 6–12 dB line-stage gain range and develop toward the 1 kHz THD limits of 0.01% at 1 V RMS and 0.1% at 5 V RMS, both measured at the output connector into 10 kΩ.

**Engineering selection for further development:** two cascaded ECC83S common-cathode voltage-gain stages, followed by an ECC83S cathode follower, with global negative feedback from the AC-coupled output to the first gain-stage cathode. The two gain stages and follower are all inside the feedback loop. This is a different circuit from the D-023-rejected one-gain-stage/follower candidate.

The selection is based on the analytical screen below and the lower B+ current compared with an ECC88 output-follower alternative. It is not approval of a complete schematic, topology freeze, G1 closure or safety design.

## 2. Candidate circuit and calculation conditions

Per channel:

| Element | Candidate value / connection |
|---|---|
| Gain stage 1 | ECC83S, common cathode, 250 V B+, 68 kΩ plate resistor, 2.26 kΩ unbypassed cathode resistor |
| Gain stage 2 | ECC83S, same nominal operating point and values as stage 1 |
| Output follower | ECC83S cathode follower, 250 V plate, +80 V grid DC reference, 40.2 kΩ cathode resistor |
| Global feedback | 30.0 kΩ from the AC-coupled output node to stage-1 cathode; 2.26 kΩ cathode return |
| Feedback coupling | 22 µF series capacitor, DC-isolating the output from the first cathode |\n| Stage-2 compensation | 22 pF candidate capacitor across stage-2 grid and plate (local Miller compensation; sees approximately 197 V DC) |
| Interstage coupling | 0.47 µF nominal candidate at each interstage; 1 MΩ grid-return assumption |
| Output coupling | 220 µF nominal candidate |
| Output-stage input | 100 kΩ resistive calculation load; 1 MΩ nominal / ≥100 kΩ minimum remains an interface proposal, not an approved requirement |

The 30.0 kΩ feedback resistor is a standard-value implementation of the approximately 29.9 kΩ value that gives the target gain in the static model. The output node also drives the 100 kΩ output-stage input. The feedback network itself loads the follower; it is included in the calculation.

The analysis treats the 0.47 µF interstage, 22 µF feedback and 220 µF output capacitors as AC shorts at 1 kHz. Their actual impedance, ESR/ESL, leakage, dielectric behavior and interactions must be included in frequency-domain simulation.

## 3. DC operating-point calculation

The third-party JJ-ECC83S Koren equation was solved self-consistently at the stated resistor and supply values.

| Quantity | Each gain triode | Output follower |
|---|---:|---:|
| B+ | 250 V | 250 V |
| Plate resistor | 68 kΩ | — |
| Cathode resistor | 2.26 kΩ | 40.2 kΩ |
| Grid DC | 0 V | +80 V |
| Anode current | 0.77408 mA | 2.00907 mA |
| Cathode voltage | 1.74943 V | 80.76476 V |
| Plate voltage | 197.36242 V | 250 V |
| Plate-to-cathode voltage | 195.61299 V | 169.23524 V |
| Plate dissipation | 0.15142 W | 0.34000 W |
| Cathode-resistor dissipation | 0.00135 W | 0.16227 W |

The two gain stages use one ECC83S dual-triode per channel. A second ECC83S per channel supplies the output follower; its unused triode section must be explicitly and safely terminated in the complete schematic.

Nominal stereo line-stage B+ current:
- Two gain triodes per channel: 4 × 0.77408 mA = 3.09633 mA on the 250 V domain.
- One follower per channel: 2 × 2.00907 mA = 4.01815 mA on the 250 V domain.
- **Total: 7.11448 mA stereo at the provisional 250 V domain.**
- Nominal line-stage B+ DC power: 250 V × 7.11448 mA = **1.77862 W**.

Nominal line-stage heater load:
- Four ECC83S tubes total × 6.3 V × 0.300 A = **7.56 VA**.
- This is a datasheet-current sum, not a transformer winding rating.

These are nominal model values. No tube spread, high/low mains, ageing, warm-up, startup or fault envelope is included.

## 4. Small-signal gain and input capacitance

At 1 kHz, finite-difference evaluation around the Q point with the 30.0 kΩ feedback resistor and 100 kΩ external load gives:

- Active line-stage gain: **13.558 V/V = +22.644 dB**.
- First-stage plate gain with feedback closed: **−0.771 V/V**.
- First-stage input capacitance estimate using Cgk = 1.6 pF and Cga = 1.7 pF:
  `Cin ≈ Cgk + Cga(1 − Av,plate) = 1.6 + 1.7(1 + 0.771) = 4.61 pF`.

For comparison, the same first-stage Q point without the global feedback action has a static plate gain of approximately −18.34 V/V and a first-order Miller estimate of approximately 34.48 pF. The feedback therefore materially reduces the first-stage Miller estimate in this idealized static calculation.

This 4.61 pF value is the intrinsic first-order Miller estimate only. The subsequent MNA screen, including the 22 pF stage-2 compensation and explicit stray/source/load cases, gives effective input capacitances of 8.162 pF nominal and 18.018 pF stress at 1 kHz. See Section 10 and `docs/G1_ECC83S_GLOBAL_FEEDBACK_AC_MNA_REV0_3.md`. The tone network must use the frequency-dependent input admittance from the integrated AC model, not the 4.61 pF estimate alone.

## 5. 1 kHz quasi-static nonlinear calculation

The script solves the nonlinear Koren current equations at 512 equally spaced phases of a 1 kHz sine, with the feedback loop closed. Input amplitude is iterated to produce the specified line-stage output RMS voltage. Harmonics 2 through 10 are extracted by FFT.

| Line-stage output | Required input | H2–H10 THD | Relevant node ranges |
|---:|---:|---:|---|
| 1.073 V RMS | 0.079140 V RMS | **0.002390%** | Gain-stage plates 197.276–197.449 V and 195.779–198.945 V; follower cathode 79.247–82.282 V |
| 5.365 V RMS | 0.395713 V RMS | **0.012093%** | Gain-stage plates 196.928–197.792 V and 189.435–205.266 V; follower cathode 73.176–88.350 V |

At the 5.365 V RMS condition:
- Gain-triode plate dissipation peaks at approximately 0.167 W in the modelled waveform.
- Follower current is approximately 1.510–2.508 mA.
- Follower plate dissipation peaks at approximately 0.4055 W.
- Follower cathode-resistor dissipation peaks at approximately 0.1942 W.

A 1024-phase repeat produced 0.002390025% and 0.012093002%, respectively, confirming numerical convergence against the 512-phase results to the shown precision. This is a numerical phase-sampling cross-check, not an independent model or simulator validation.

## 6. Connector gain allocation and output-stage distortion budget

The project working gain definition is connector-to-connector gain at maximum volume with the tone network at its defined flat condition or a matched DIRECT reference path. D-017 approves a 6–12 dB line-stage gain range but does not define every measurement routing detail; this working definition remains subject to interface closure.

Using provisional losses:
- 50 kΩ T-pad at maximum setting: −6.02 dB.
- Passive tone network flat loss / matched DIRECT reference pad: −6.00 dB (not synthesized or verified).
- D-025 parallel ECC99 RCA stage: approximately −0.612 dB (1.000 V output / 1.073 V input; 5.000 V output / 5.365 V input).
- Ideal-source quasi-static active line-stage gain: +22.644 dB. The MNA with explicit source/grid-stopper cases gives +22.586 dB nominal and +22.517 dB stress.

Conditional net RCA gain: **+10.012 dB ideal-source quasi-static, +9.954 dB nominal MNA and +9.885 dB stress MNA.**

For matched XLR gain, carry a D-022 closed-loop differential-stage target of approximately −0.612 dB, so the common line-stage gain allocation can remain the same. The D-022 feedback network is not yet designed; this is a target, not a result.

For 1 V RMS RCA connector output, the line stage must deliver approximately 1.073 V RMS to the D-025 stage. For 5 V RMS connector output, it must deliver approximately 5.365 V RMS. The line-stage THD values above are evaluated at those internal levels.

D-025 separately reports 0.00621% at 1 V RMS and 0.03116% at 5 V RMS. A conservative upper bound on the combined H2–H10 THD magnitude is the sum of the two stage THD magnitudes (no beneficial harmonic phase cancellation credited):

| Connector output | Line-stage THD | D-025 RCA-stage THD | Conservative sum | Approved limit |
|---:|---:|---:|---:|---:|
| 1 V RMS | 0.002390% | 0.00621% | **0.008600%** | 0.010% |
| 5 V RMS | 0.012093% | 0.03116% | **0.043253%** | 0.100% |

This gives approximately 14.0% relative margin to the 1 V limit and 56.7% to the 5 V limit in the separate-model magnitude-sum screen. The 1 V margin is not generous. The output-stage figures come from a separate model calculation; this is not a cascaded system simulation and does not include tube mismatch or tolerance.

For XLR, the earlier D-022 no-feedback ideal-symmetry model reports 0.000269% at 1 V and 0.006727% at 5 V. Adding these magnitudes to the line-stage values gives 0.002659% and 0.018820%, respectively, but the XLR feedback circuit, balance and mismatch behavior remain open. Do not treat these sums as an XLR compliance prediction.

## 7. System power-budget update if this candidate is retained

The previously corrected known-load subtotal (excluding the rejected line stage) was:
- 250 V domain: 89.476–89.576 mA.
- 180 V domain: 106.814–126.214 mA.
- Audio/indicator heater load: 32.76 VA.

Adding this candidate line stage:
- 250 V current: +7.114 mA.
- 250 V power: +1.779 W.
- Heater load: +7.56 VA.

Conditional updated system totals:
- 250 V domain: **96.590–96.690 mA**, or **24.148–24.173 W**.
- 180 V domain: **106.814–126.214 mA**, or **19.227–22.719 W**.
- Total B+ current (mixed rails): **203.404–222.904 mA**.
- Total nominal tube-load B+ DC power: **43.374–46.891 W**.
- Audio/indicator heater load: **40.32 VA**.
- With separate rectifier heater: **46.62 VA (EZ81)** or **49.82 VA (GZ34S)**.

These are conditional sums across provisional 250 V and 180 V domains, not transformer ratings. They exclude PSU losses, winding RMS-current waveform, regulation, startup, rectifier peak-current limits, high/low mains, tube variation and thermal margin. G5 must revisit rectifier capability; the upper current case is close enough to a 250 mA GZ34S example that no margin should be assumed without full rectifier/transformer analysis.

## 8. Safety, reliability and verification dependencies

- B+ domains are hazardous. No live probing or unqualified servicing is implied.
- Check ECC83 heater-to-cathode stress for all gain and follower sections, including startup, shutdown, heater-reference loss and single faults.
- Define unused triode termination, grid returns, grid stoppers, coupling-capacitor discharge paths, feedback-capacitor failure behavior and fail-safe output mute.
- The global loop includes two voltage-gain stages and a cathode follower. A 22 pF stage-2 grid-to-plate compensation candidate gives small-signal MNA estimates of 85.80° / 72.29° phase margin and 29.24 / 22.26 dB gain margin in the stated nominal/stress cases. This is not SPICE or physical stability verification; exact tube capacitances, layout parasitics, output-stage input admittance, cable/load envelope, tube spread and component tolerances must still be simulated.
- The 22 pF capacitor sees approximately 197 V DC and needs a suitably rated high-voltage C0G/NP0 part; check open/short failure behavior. No part is selected.
- Verify 10 Hz–50 kHz response, THD at 20 Hz / 1 kHz / 20 kHz using the approved analyzer method, maximum output, noise, crosstalk, channel balance and overload recovery.
- Validate the ECC83S model against JJ manufacturer curves over both gain-stage and follower trajectories before relying on its THD prediction.
- Run a complete two-channel LTspice model including volume buffer, exact passive tone/DIRECT network, this line stage, D-025 RCA stage or D-022 XLR stage, output load and power-supply impedance.
- Physical measurements and qualified safety review remain later requirements.

## 9. Limitations and engineering disposition

The nonlinear THD result is a quasi-static Koren-model calculation. The separate frequency-domain result is a custom small-signal MNA calculation. Neither is LTspice/SPICE, a nonlinear transient simulation, Monte Carlo, measured performance, tube-production guarantee, physical stability proof or safety assessment. The Koren model is a third-party fit and has not been validated against JJ curves throughout the operating trajectory. The calculation omits noise, hum, microphonics, heater effects, tube spread, ageing, section mismatch, grid current and all capacitor parasitics.

**Disposition:** Carry this two-stage ECC83S global-feedback topology as the preferred replacement line-stage candidate for the next design iteration. Keep the 68 kΩ / 2.26 kΩ gain-stage values, 40.2 kΩ follower cathode resistor, +80 V follower grid reference, 30.0 kΩ / 22 µF global feedback path and 22 pF stage-2 grid-to-plate compensation as provisional values. Do not freeze the schematic or close G1/G3 until the full AC/stability, tone-network loading, tolerance and system-level verification work is completed.


## 10. Small-signal MNA AC and stability update — 2026-11-30T18:41:45+02:00

The companion MNA analysis is recorded in `docs/G1_ECC83S_GLOBAL_FEEDBACK_AC_MNA_REV0_3.md`, with reproducible code in `analysis/line_stage/ecc83_global_feedback_ac_mna.py`. It includes the three linearized ECC83 triodes, inter-electrode capacitances, 0.47 µF coupling capacitors, 220 µF output capacitor, 30 kΩ / 22 µF global feedback, 100 kΩ output-stage input, grid stoppers, source resistance, node-stray capacitances and a **22 pF capacitor across the second-stage grid and plate**.

For the stated nominal/stress cases, the MNA gives:
- Phase margin: **85.80° nominal / 72.29° stress**.
- Gain margin: **29.24 dB nominal / 22.26 dB stress**.
- 10 Hz–50 kHz response relative to 1 kHz: **0 to −0.368 dB nominal / 0 to −0.155 dB stress**.
- Effective input capacitance at 1 kHz: **8.162 pF nominal / 18.018 pF stress**.
- Active gain at 1 kHz: **+22.586 dB nominal / +22.517 dB stress**, versus +22.644 dB in the ideal-source quasi-static calculation.

The 22 pF local Miller-compensation capacitor is now the preferred compensation candidate for the next schematic iteration. It is not a released component choice. The full two-channel LTspice model, exact layout parasitics, output-stage dynamic input impedance, tube/component corners, physical measurement and qualified safety review remain mandatory. G1/G3 remain OPEN.
