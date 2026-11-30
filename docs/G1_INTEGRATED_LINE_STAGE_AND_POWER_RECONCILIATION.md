# G1 Integrated Line-Stage and Power Reconciliation

**Revision:** 1.6  
**Date:** 2026-11-30T18:48:27+02:00 (revision 1.6)  
**Status:** Current D-026 candidate and load schedule in Section 11; earlier D-023 line-stage circuit remains rejected  
**Gate:** G1 system architecture (OPEN)  
**Authority:** User-approved requirements baseline `docs/FINAL_REQUIREMENTS.md` revision 0.4. This note does not approve tube types, operating points, topology or transformer ratings.

## 1. Objective and affected requirements

Reconcile the current line-stage operating-point candidate, source/gain budget, candidate tube complement, output-stage proposal and heater/B+ studies into one auditable screening note.

Relevant requirements include PERF-001 (10 Hz–50 kHz response), PERF-002…004 (THD), PERF-005 (at least 5 V RMS output under its stated test condition), PERF-006/012 (S/N), PERF-007 (output impedance), PERF-011 (6–12 dB line-stage gain), IN-007 (LINE input impedance), OUT-001…010, PSU-001/002 and SAFE-001…004.

## 2. Evidence and source documents

Repository inputs reconciled:
- `docs/G1_LINE_STAGE_OPERATING_POINT_PRELIMINARY.md`, rev 0.2.
- `docs/G1_SOURCE_AND_GAIN_BUDGET.md`, rev 0.7.
- `docs/G1_CANDIDATE_TUBE_COMPLEMENT_AND_POWER_BUDGET.md`, rev 0.9.
- `docs/G1_SYSTEM_ARCHITECTURE.md`, rev 0.10.
- `docs/G3_PASSIVE_TONE_CONTROL_ANALYSIS.md`, rev 0.5.
- `docs/G4_OUTPUT_STAGE_COMPARISON.md`, rev 0.8.
- `docs/G5_HEATER_SUPPLY_ANALYSIS.md`, rev 0.2.
- `docs/G5_B_PLUS_RECTIFIER_COMPARISON.md`, rev 0.7.
- `docs/G3_6E5_INDICATOR_ANALYSIS.md`, rev 0.6.
- `project/DECISIONS.md` and `project/STATUS.md`.

Manufacturer sources recorded in those notes:
- JJ Electronic ECC83S, E88CC, ECC99 and EZ81 datasheets.
- RCA 6E5 receiving-tube data (1944 sheet; later RCA manual values differ).
- Lundahl LL1970 datasheet and line-output application information.

This is a reconciliation of existing analytical work, not independent manufacturer-curve validation. Datasheet revisions and exact tube production variants must be confirmed before design freeze.

## 3. Candidate tube allocation and current envelope

The current candidate allocation is 14 audio/indicator tubes plus one B+ rectifier (15 glass devices total with one rectifier). It remains a proposal.

| Function | Candidate complement | Quantity | Stereo B+ current basis |
|---|---|---:|---:|
| MM input gain + RIAA follower | E88CC | 2 | 2 × (1.65 + 12.01) mA = 27.32 mA |
| MM post-RIAA gain + output follower | ECC83S | 2 | 2 × (0.702 + 2.009) mA = 5.422 mA |
| Volume-control buffers | E88CC | 2 | 16–24 mA (8–12 mA per tube; exploratory) |
| LINE/tone gain + cathode follower | ECC83S | 2 | 2 × (0.829 + 2.009) mA = 5.676 mA |
| RCA output buffers | ECC99 | 2 | 36 mA (18 mA per tube; exploratory) |
| XLR push-pull driver | E88CC | 2 | 20–52 mA (two sections per tube, 5–13 mA/section; exploratory) |
| 6E5 indicators | 6E5 | 2 | 9.38–9.48 mA planning estimate |
| **Total** |  | **15 including rectifier** | **119.8–159.9 mA** |

The 5.676 mA stereo line-stage current is already included in the ECC83S MM-plus-line subtotal of approximately 11.10 mA. It must not be added again to the 119.8–159.9 mA system estimate.

The total is a screening sum of branch DC currents, not a complete rail-by-rail power budget. It includes exploratory current assumptions for the volume buffer, RCA stage and XLR stage. It excludes load margin for tube spread, ageing, mains tolerance, component tolerances and startup.

### 3.1 Line-stage operating point

Per channel, the preliminary ECC83S candidate is:
- Common-cathode gain triode: (I_a=0.829\,\text{mA}), (V_{pk}=209.18\,\text{V}), (P_a=0.173\,\text{W}), model-derived small-signal gain +22.274 dB.
- Cathode follower: (I_a=2.009\,\text{mA}), (V_{pk}=169.235\,\text{V}), (P_a=0.340\,\text{W}), cathode-resistor dissipation 0.162 W, model-derived gain −0.279 dB into the 50 kΩ stress load.
- Stereo line-stage B+ current: (2(0.829+2.009)=5.676\,\text{mA}\approx5.68\,\text{mA}).
- Heater load: 0.60 A at 6.3 V, or 3.78 VA.

The 50 kΩ load is a conservative stress case in the line-stage note; the G4 candidate interface is 1 MΩ nominal and at least 100 kΩ minimum, neither approved. The operating point and gain are Koren-model analytical results, not a validated SPICE or physical result.

### 3.2 Volume-buffer candidate operating-point screen

The current tube-complement estimate assigns one E88CC per channel to terminate the 50 kΩ attenuator and drive the passive tone network. A candidate point can be screened by reusing the E88CC cathode-follower operating point already calculated for the MM RIAA driver; this is a proposal, not an approved shared rail or circuit.

| Parameter | Candidate per channel |
|---|---:|
| Plate/B+ rail | 180 V |
| Grid DC reference | 80 V |
| Cathode resistor | 6.8 kΩ |
| Anode current | 12.007 mA |
| Cathode voltage | 81.65 V |
| Grid-to-cathode voltage | −1.65 V |
| Anode-to-cathode voltage | 98.35 V |
| Model transconductance | 11.143 mA/V |
| Model plate resistance | 3.13 kΩ |
| Plate dissipation | 1.181 W |
| Cathode-resistor dissipation | 0.980 W |
| Small-signal output resistance estimate | 89.7 Ω |

The point is at the upper end of the existing 8–12 mA per-tube volume-buffer current assumption. It predicts less than the G3 tone-network source-impedance target of 150 Ω, but the result is model-derived and the actual tone-network load, wiring capacitance and frequency response must be included in the integrated model. A 3 W cathode resistor is only a preliminary rating class; thermal derating, startup and single-fault conditions remain open.

For stereo, this candidate contributes 24.014 mA on a 180 V branch and approximately 4.323 W DC input power. It uses one active triode per E88CC tube; the other triode's disposition is not defined here. An 80 V heater reference gives a nominal heater-to-cathode difference of −1.65 V at this point, but waveform, polarity, startup and fault checks are still required. The E88CC Koren model has a material mismatch against the JJ typical point, so these numbers are topology-screening estimates only.

## 4. Integrated LINE gain and headroom reconciliation

### 4.1 Gain accounting

The current candidate gain accounting is:

| Block | Gain |
|---|---:|
| ECC83S common-cathode stage | +22.274 dB |
| ECC83S cathode follower | −0.279 dB |
| **Active line block** | **+21.995 dB** |
| 50 kΩ T-pad at maximum setting | −6.02 dB |
| Passive tone network, flat | approximately −6.00 dB |
| **Before dedicated output stage** | **+9.975 dB** |

The DIRECT path is intended to remove the tone network and insert a matched approximately 6 dB reference pad. Therefore, the proposed flat-tone and DIRECT paths have the same nominal gain accounting:

[
G_{net}=21.995-6.02-6.00=+9.975\,\text{dB}
]

This resolves the apparent conflict between the +22 dB active block and PERF-011: PERF-011 applies to connector-to-connector net line gain, not the internal gain of the ECC83S stage. It does not prove that the actual circuit achieves the calculated net gain; pad impedance, loading, relay parasitics and the actual tone network must be included.

The output-stage corrections currently proposed in G4 are:
- RCA: approximately −0.62 dB, giving approximately +9.36 dB connector gain.
- XLR: closed-loop transformer-driver gain is proposed to be offset by a mode-specific input pad, for approximately 0 dB net output-stage correction; connector gain approximately +9.98 dB.

These remain G4 proposals. The XLR feedback/pad combination has not been simulated or measured.

### 4.2 Representative LINE levels

| LINE input | RCA output estimate (+9.36 dB) | XLR differential output estimate (+9.98 dB) |
|---:|---:|---:|
| 0.50 V RMS | 1.47 V RMS | 1.58 V RMS |
| 2.00 V RMS | 5.88 V RMS | 6.32 V RMS |
| 2.10 V RMS | 6.17 V RMS | 6.64 V RMS |

These are linear gain estimates at maximum volume and nominally flat/DIRECT gain match. The 2.0–2.1 V input case is a useful high-source stress scenario, not an approved universal source maximum. The volume control must provide usable attenuation; the design must separately establish overload margin at each internal node.

PERF-005 requires at least 5 V RMS at 1 kHz into 10 kΩ at no more than 0.1% THD. The gain table alone does not establish that the RCA or XLR stage can deliver this level at the required distortion. For true-balanced XLR, 5 V RMS is differential between pins 2 and 3; ideal symmetrical drive corresponds to 2.5 V RMS per leg relative to the reference, before common-mode and load details.

### 4.3 Source/gain note correction required

The current rev 0.7 source/gain note says its arithmetic assumes a unity maximum-volume factor, while the integrated candidate uses a 50 kΩ T-pad with approximately 6.02 dB insertion loss at maximum setting. Those statements describe different cases and should be explicitly distinguished in the next source/gain revision. This note uses the integrated −6.02 dB T-pad loss, not a unity maximum-volume factor.

## 5. Frequency-response loading risk

The ECC83S gain-stage input is estimated at 35.9 pF Miller capacitance in parallel with a 1 MΩ grid return. The resulting magnitude of the parallel input impedance is approximately:
- 0.31 MΩ at 10 kHz;
- 0.18 MΩ at 20 kHz;
- 0.081 MΩ at 50 kHz.

This is a model-dependent estimate. It is not a full transfer-function calculation of the passive tone network. Existing G3 analysis reports materially greater flat-position deviation when the network is loaded by 100 kΩ rather than 1 MΩ. The actual frequency-dependent source impedance, tone-network transfer, DIRECT path, wiring capacitance and tube input capacitance must be simulated together to demonstrate PERF-001 (+0/−0.5 dB, 10 Hz–50 kHz). No such integrated simulation has been run.

## 6. Heater load and winding partition

The nominal heater load from the candidate complement is:

| Domain | Tube allocation | Current at 6.3 V | Nominal VA |
|---|---|---:|---:|
| Phono | 2 ECC83S + 2 E88CC | 1.20 A | 7.56 VA |
| Line/tone + volume buffers | 2 ECC83S + 2 E88CC | 1.20 A | 7.56 VA |
| Output | 2 ECC99 + 2 E88CC | 2.20 A | 13.86 VA |
| Indicators | 2 × 6E5 | 0.60 A | 3.78 VA |
| **Audio + indicator total** | **14 tubes** | **5.20 A** | **32.76 VA** |

Rectifier alternative:
- EZ81: separate isolated 6.3 V / 1.0 A winding = 6.30 VA; combined nominal heater sum 39.06 VA.
- GZ34S: separate isolated 5.0 V / 1.9 A winding = 9.50 VA; combined nominal heater sum 42.26 VA.

The rectifier heater must remain on its own suitably insulated winding; do not share the GZ34S 5 V winding with 6.3 V audio heaters or casually share the EZ81 winding with low-voltage audio heaters because the rectifier cathode is at B+ potential.

These are nominal load sums, not transformer ratings. No allowance has yet been added for winding regulation, transformer temperature rise, cold-start behavior, rectifier/regulator waveform, heater-voltage tolerance or design margin. The proposed partition is not a finalized winding schedule. Heater reference/elevation must be checked separately for each tube family and polarity, including E88CC's asymmetric heater-cathode limits and the 6E5 limit.

## 7. B+ power-domain reconciliation

The current documents identify different candidate domains, including approximately 180 V for the MM E88CC phono buffer domain, 250 V for the ECC83S line stage, and a 270 V center-tap supply label in the LL1970/E88CC XLR candidate. Other rails, including the volume-buffer, RCA output and indicator supplies, are not fully specified.

The MM operating-point note specifies separate 250 V and 180 V domains within the E88CC pair. The current must therefore be split by function rather than multiplying the entire E88CC MM current by 180 V.

| Candidate branch | Voltage/current basis | Partial DC power |
|---|---:|---:|
| MM E88CC input gain triodes | 250 V × (2 × 1.647 mA) = 3.294 mA | 0.824 W |
| MM E88CC RIAA followers | 180 V × (2 × 12.007 mA) = 24.014 mA | 4.323 W |
| MM ECC83S post-RIAA gain + final followers | 250 V × (2 × (0.702 + 2.009) mA) = 5.422 mA | 1.356 W |
| ECC83S line gain + followers | 250 V × 5.676 mA | 1.419 W |
| ECC99 RCA output followers | 250 V × 36 mA | 9.00 W |
| XLR E88CC driver | 270 V × 20–52 mA | 5.40–14.04 W |
| E88CC volume buffers | 180 V × 24.014 mA | 4.323 W |
| Unregulated 6E5 target + plate branches | 250 V × 9.38–9.48 mA | 2.345–2.370 W |
| **Total candidate tube-load rail power** | — | **28.99–37.65 W** |

The branch-current reconciliation is:

| Candidate rail / unresolved group | Stereo current |
|---|---:|
| 250 V candidate domain: E88CC MM input + ECC83S MM + ECC83S line + ECC99 RCA + unregulated 6E5 | 59.772–59.872 mA |
| 180 V candidate domain: E88CC MM RIAA followers + volume buffers | 48.028 mA |
| 270 V CT candidate domain: E88CC XLR driver | 20–52 mA |
| **Base B+ current with 12.007 mA/channel volume-buffer candidate** | **127.8–159.9 mA** |

With the 12.007 mA/channel volume-buffer candidate and the unregulated 250 V 6E5 planning case, all candidate branch currents are assigned to the 250 V, 180 V and 270 V CT domains. The base current range is 127.8–159.9 mA. The earlier 119.8–159.9 mA screening range remains applicable when the volume buffer is allowed to vary from 8 to 12 mA per channel. The RCA ECC99 follower candidate is included on the 250 V domain at 18 mA per channel (36 mA stereo), consistent with G4 output-stage comparison revision 0.8. The 6E5 rail voltage and volume-buffer operating point remain proposals, not selections.

This is the sum of candidate tube-load rail powers for the unregulated 250 V indicator case, before any dropping-resistor, filter, regulator, rectifier or transformer losses. It includes the illustrative ECC99 RCA follower at 250 V and the conditional E88CC volume-buffer point at 180 V. If the volume buffer remains at the lower 8 mA/channel end of its range, the corresponding low-end rail-power estimate falls by approximately 1.44 W, to about 27.55 W; the high end remains about 37.65 W. The XLR 270 V value is an architecture label, not a finalized per-triode anode-to-cathode voltage; E88CC plate dissipation and heater-cathode limits must be checked in the actual push-pull bias circuit. The MM input-gain and post-RIAA stages share the 250 V domain in this candidate; the E88CC RIAA followers use the 180 V domain.

Do not convert the 119.8–159.9 mA mixed-rail current sum into a claimed total DC power by multiplying it by one nominal rail voltage. The existing 245 V equivalent (29.4–39.2 W) is only a rough current-screen illustration and is not the actual system DC power. The actual calculation must be:

[
P_{B+,DC}=\sum_i V_{rail,i} I_{rail,i}
]

with each branch's actual rail voltage and current, then separately add resistor, regulator and other losses. Transformer VA must be derived from winding RMS currents and rectifier/filter waveforms, not from DC output current alone.

### 7.1 Rectifier screen

The original broad base envelope is 119.8–159.9 mA when volume-buffer current is 8–12 mA per channel. With the proposed 12.007 mA/channel E88CC point, the corresponding base envelope is 127.8–159.9 mA. Replacing the 9.38–9.48 mA unregulated 6E5 allowance with the 16.19–39.37 mA 0D3/VR150 upstream branch gives 126.6–189.8 mA for the broad 8–12 mA volume-buffer range, or approximately 134.5–189.9 mA if the 12.007 mA/channel candidate is used. The regulator branch replaces, rather than adds to, the unregulated indicator allowance. Its upstream branch input-power screen is approximately 3.89–13.78 W from the stated 240–350 V upstream envelope; this includes the series-string input power, not just the 150 V indicator load. The regulator remains optional and unapproved; regulator current, resistor dissipation, startup and single-fault overvoltage behavior remain open.

The JJ EZ81 datasheet examples cited in the rectifier note include 150–160 mA capacitor-input operation only under specified transformer voltage, reservoir capacitance and effective series resistance. The upper end of the base estimate therefore has no demonstrated margin against those examples, and the optional regulated-indicator case is above those examples. The GZ34S examples offer more current capability but require a separate 5 V / 1.9 A heater winding and may produce excessive B+ if the transformer is not designed for the load.

**No rectifier is selected.** Final selection requires actual transformer secondary voltage/regulation/resistance, filter topology, first-capacitor value, effective series resistance, charging peak current, PIV, startup/no-load B+, loaded ripple and thermal calculations against the exact manufacturer datasheet conditions.

## 8. Safety and reliability implications

- All B+ rails and stored capacitor energy are potentially lethal. Require a competent person, appropriately rated equipment, an approved discharge procedure and voltage verification before service. Bleeders do not prove discharge.
- Protective earth must remain bonded to chassis; never disconnect PE to cure hum.
- Heater elevations must be checked against each tube's heater-cathode voltage rating at cold start, warm-up, shutdown and relevant single faults.
- The rectifier heater winding requires insulation for its actual cathode working voltage and the applicable standard/design conditions.
- Review single faults including open/shorted filter capacitors, failed bleeders, failed regulator/series resistors, rectifier faults, heater-to-cathode faults and transformer insulation faults.
- Do not set creepage/clearance values generically; derive them from the applicable standard and actual construction conditions with qualified review.

## 9. Options and current recommendations (not approvals)

1. Retain the current 50 kΩ T-pad + restricted-range passive tone + ECC83S gain/follower chain as a candidate, because the documented nominal gain accounting lands near +10 dB connector-to-connector.
2. Keep the dedicated RCA tube buffer and both active-differential and LL1970 transformer XLR implementations in comparison. The present candidate tube complement uses the LL1970 push-pull E88CC option only for its screening current budget; it does not eliminate the active differential alternative.
3. Carry the GZ34S as the higher-current rectifier candidate while retaining EZ81 only if the final rail/current design fits its exact datasheet conditions with adequate margin.
4. Retain separate heater domains as a planning partition, but do not choose AC/DC or finalize transformer windings until heater-cathode and hum/noise calculations are complete.
5. Do not add the optional 0D3/VR150 branch to the base current budget unless its 150 V target-rail need, branch current, regulator current and resistor dissipation are established.

## 10. Verification plan and G1 exit evidence

Required next engineering work:
1. Complete per-triode operating-point tables for every tube section, including (V_a), (V_k), (V_{ak}), (I_a), (P_a), grid bias, heater-cathode voltage and resistor dissipation.
2. Resolve volume-buffer and RCA operating points and actual rail voltages; calculate each branch's current and DC power.
3. Reconcile the MM ECC83S current/rail and 6E5 target/plate supply with the actual G2/G3 circuits.
4. Calculate full transformer winding RMS currents, VA, regulation and temperature rise for each heater and B+ winding.
5. Compare rectifier/filter cases using the actual transformer, first capacitor, effective series resistance, peak current, PIV, startup and no-load/high-mains voltage.
6. Build a single loaded small-signal model from LINE selector through volume, tone/DIRECT, ECC83S line stage and each output stage. Include source/load impedances, relay parasitics, tube input capacitance and cable capacitance.
7. Run AC, transient, distortion/headroom and tolerance analyses only after the complete candidate circuits and validated model limitations are documented. Preserve netlists, model provenance, simulator version, logs and raw data.
8. Resolve the 150 Ω XLR output-impedance definition (per leg or differential), load/cable envelope and minimum operating load.
9. Obtain explicit user approval for material architecture choices before recording any D-ID as Approved.

No LTspice simulation, physical measurement, hardware work or qualified safety review has been performed by this reconciliation.

## 11. Open decisions and limitations

- D-026 conditional RCA connector gain is +10.012 dB ideal-source quasi-static, +9.954 dB nominal MNA and +9.885 dB stress MNA. These are within the approved 6–12 dB range, but complete-system gain remains open pending exact tone/DIRECT losses, source levels and output-stage interaction. The former +9.36 dB RCA / +9.98 dB XLR figures are superseded.
- The 50 kΩ T-pad maximum-setting insertion loss and DIRECT reference-pad matching must be verified with actual impedances and component tolerances.
- Passive tone network values, loading, control range and upper-band response remain proposals.
- LINE/Bluetooth maximum source levels and the normal operating load/cable envelope remain incomplete.
- RCA buffer and volume-buffer operating points and rail voltages are not yet established.
- D-022 active ECC88 differential XLR is the current working candidate; LL1970 is the fallback comparison. The complete differential circuit, feedback network, per-leg output impedance and pad values remain unverified.
- XLR output impedance interpretation remains open.
- Heater AC/DC topology, winding partition, heater references and transformer rating remain open.
- B+ rail schedule, transformer, rectifier, filter and optional 0D3 branch remain open.
- Tube variation, ageing, noise and startup are not represented fully in the current screening figures.

## 12. Files and verification performed

**Created:** `docs/G1_INTEGRATED_LINE_STAGE_AND_POWER_RECONCILIATION.md`, revision 0.1.

**Inputs read:** the eight working notes listed in Section 2, plus the decision register and project status.

**Arithmetic cross-checks performed in this note:**
- Stereo line-stage current: (2(0.829+2.009)=5.676\,\text{mA}).
- Heater total: (5.20\,\text{A}\times6.3\,\text{V}=32.76\,\text{VA}).
- Rectifier heater totals: 32.76 + 6.30 = 39.06 VA (EZ81); 32.76 + 9.50 = 42.26 VA (GZ34S).
- Net line gain: 21.995 − 6.02 − 6.00 = 9.975 dB before output-stage correction.
- Partial branch power subtotal: 4.92 + 1.42 + (5.40–14.04) = 11.74–20.38 W.
- Tube allocation count: 4 ECC83S + 6 E88CC + 2 ECC99 + 2 6E5 + 1 rectifier = 15 glass devices.

**Not performed:** LTspice/SPICE simulation, physical measurement, transformer sizing, component selection, qualified safety review or gate approval.


**Revision 0.2 correction (2026-11-30T01:03:11+02:00; Git commit timestamp):** Split the MM E88CC stereo current between its 250 V input-gain rail (3.294 mA) and 180 V RIAA-follower rail (24.014 mA), and added the MM ECC83S 250 V branch. Corrected the documented partial DC power subtotal from 11.74–20.38 W to 13.32–21.96 W. The earlier combined-rail multiplication was not a valid rail-by-rail calculation. No circuit or rail choice is approved by this correction.


**Revision 0.3 correction (2026-11-30T01:03:47+02:00; Git commit timestamp):** Added the reconciled optional 0D3/VR150 current case from G3 indicator analysis revision 0.6. The 126.6–189.8 mA range replaces the unregulated 6E5 allowance and is not an extra load added on top of the base estimate.


**Revision 0.4 clarification (2026-11-30T01:04:36+02:00; Git commit timestamp):** Added a current reconciliation showing 61.38–69.48 mA remains on unresolved volume-buffer, RCA-buffer and indicator supply branches. Their rail voltages and resulting DC power are not specified, so the total rail-by-rail DC power and transformer rating remain open.


**Revision 0.5 update (2026-11-30T01:06:21+02:00; Git commit timestamp):** Integrated the G4 ECC99 RCA cathode-follower operating-point screen (18 mA per channel, approximately 250 V B+, 100–101 V cathode, 150 V anode-to-cathode). Added 36 mA stereo / 9.0 W nominal B+ load to the 250 V candidate domain. The partial known branch-power subtotal is now 22.32–30.96 W, and the unresolved volume/indicator current is 25.38–33.48 mA. The ECC99 operating point remains a proposal and is not simulated or measured.


**Revision 0.6 update (2026-11-30T01:07:05+02:00; Git commit timestamp):** Added a candidate E88CC volume-buffer cathode-follower point at 180 V / 12.007 mA per channel, based on the existing MM RIAA-follower model point. If adopted, it contributes 24.014 mA / 4.323 W to the 180 V branch and reduces the unresolved base current to the 6E5 indicator branch only (9.38–9.48 mA). This is an analytical proposal, not an approved circuit or rail.


**Revision 0.7 correction (2026-11-30T01:07:42+02:00; Git commit timestamp):** Separated the original 8–12 mA/channel volume-buffer screening range (119.8–159.9 mA base) from the proposed 12.007 mA/channel E88CC point (127.8–159.9 mA base). The corresponding optional 0D3 system range is 126.6–189.8 mA for the broad buffer range, or 134.5–189.9 mA at the proposed 12.007 mA/channel point. This prevents the upper-end buffer candidate from being combined with the lower-end current estimate.


**Revision 0.8 correction (2026-11-30T01:08:42+02:00; Git commit timestamp):** Assigned the unregulated 6E5 planning load to the 250 V candidate domain for a complete conditional rail-current/power sum. With the proposed 12.007 mA/channel volume buffer, the candidate branch currents sum to 127.8–159.9 mA and tube-load rail power is 28.99–37.65 W before PSU losses. If the volume buffer remains at 8 mA/channel, the low-end rail-power estimate is approximately 27.55 W. The optional 0D3 case is separately treated as an upstream 240–350 V branch.


## 9. Reconciliation update after RCA/XLR candidate selections — 2026-11-30T10:59:52+02:00

This section supersedes the earlier candidate output-stage current rows in Section 3. D-025 now carries the parallel-section ECC99 RCA output candidate, and D-022 carries the active ECC88 differential XLR candidate.

| Function | Current working candidate | Stereo B+ current |
|---|---|---:|
| MM input gain + RIAA follower | 2 E88CC, prior operating-point estimate | 27.31 mA |
| MM post-RIAA gain + buffer | 2 ECC83S, prior operating-point estimate | 5.42 mA |
| Volume buffers | 2 E88CC, exploratory 8–12 mA/tube | 16–24 mA |
| LINE/tone gain/recovery | Former ECC83S circuit rejected by D-023; replacement tube-only stage not selected | Excluded from current subtotal; replacement load TBD |
| RCA output | 2 ECC99, both sections paralleled per channel, D-025 | 71.38 mA |
| XLR output | 4 E88CC, active differential pair plus two cathode followers per channel | 66.8–78.2 mA over the modelled 5 V swing; 72.52 mA nominal |
| 6E5 indicators | 2 tubes, existing planning estimate | 9.38–9.48 mA |
| **Known-load subtotal excluding replacement line stage** | No load margin included | **196.29–215.79 mA** |

The range uses the low/high XLR current over its modelled output swing, the 16–24 mA volume-buffer envelope, and the 9.38–9.48 mA 6E5 planning range. It is not a guaranteed maximum or transformer/rectifier rating. It excludes tolerance, tube spread, ageing, mains variation, startup and all unmodelled loads.

The prior heater allocation of eight E88CC, four ECC83S, two ECC99 and two 6E5 totals 36.54 VA, but includes two ECC83S line-stage heaters (3.78 VA) belonging to the D-023-rejected circuit. The known audio/indicator heater subtotal excluding those two line-stage heaters is **32.76 VA**. Adding a separate 6.3 V / 1 A EZ81 winding (6.30 VA) or 5 V / 1.9 A GZ34S winding (9.50 VA) gives **39.06 VA** or **42.26 VA** respectively, before adding the replacement line-stage heater load.

The optional 0D3 regulator branch is not carried in the current baseline candidate: its previously estimated replacement load would raise the B+ envelope to 208.78–251.36 mA, brushing/exceeding the GZ34S 250 mA examples with no margin. GZ34S remains the leading rectifier candidate; no transformer voltage, reservoir capacitor, filter topology or PSU architecture is selected.


## 10. Current architecture supersession and corrected known-load subtotal — 2026-11-30T18:08:55+02:00

D-023 rejects the unbypassed ECC83S gain-stage/cathode-follower circuit used in Sections 3–5 for the previous connector-gain arithmetic. Therefore the +9.36 dB RCA and +9.98 dB XLR values in the historical calculations are not current architecture predictions. They are retained as a record of the rejected candidate only. A replacement tube-only line/tone recovery stage and the D-022 active ECC88 XLR differential feedback gain must be defined before connector gain, source levels and integrated headroom can be recalculated.

The 201.97–221.47 mA B+ total in the prior Section 9 update includes 5.676 mA from the rejected ECC83S line-stage candidate. Removing that allocation gives a **196.29–215.79 mA known-load subtotal**, excluding the replacement line/tone stage. The conditional rail split is:

| Candidate rail | Included branches | Current | Nominal DC power |
|---|---|---:|---:|
| 250 V | MM input gain 3.294 mA + MM post-RIAA 5.422 mA + ECC99 RCA 71.38 mA + 6E5 planning load 9.38–9.48 mA | 89.476–89.576 mA | 22.369–22.394 W |
| 180 V | MM RIAA followers 24.014 mA + volume buffers 16–24 mA + active ECC88 XLR 66.8–78.2 mA | 106.814–126.214 mA | 19.227–22.719 W |
| **Total** | **Replacement line stage excluded** | **196.290–215.790 mA** | **41.596–45.113 W** |

Cross-check: 89.476 + 106.814 = 196.290 mA; 89.576 + 126.214 = 215.790 mA. DC power is calculated rail by rail as \(P=\sum V_i I_i\), not by multiplying the mixed-rail current by one voltage. This schedule assumes the MM input and post-RIAA branches, RCA and indicator loads on 250 V, and the MM RIAA followers, volume buffers and active XLR stage on 180 V. These rail values are provisional operating assumptions, not selected supply voltages.

The previous 36.54 VA heater sum includes 3.78 VA for the rejected ECC83S line-stage tube allocation. The corrected known audio/indicator heater subtotal is **32.76 VA**, excluding the replacement stage. Adding the separate rectifier heater gives 39.06 VA (EZ81 option) or 42.26 VA (GZ34S option), still before the replacement line-stage heater load. Neither the DC-power figures nor heater sums are transformer ratings. No replacement-stage current/heater demand, winding RMS current, rectifier/filter waveform, startup margin, PSU losses or thermal allowance is included.

Current output candidates are D-025 (parallel-section ECC99 RCA follower) and D-022 (active ECC88 differential XLR stage). The detailed output stages remain unverified. The replacement line-stage candidate is unresolved. The 250 V / 180 V rail assignments are provisional domain assumptions, not approved rail specifications.

**Disposition:** This note is a historical reconciliation plus a corrected known-load subtotal. Its earlier line-stage gain and headroom conclusions are superseded. G1 remains OPEN. No SPICE simulation, physical measurement, transformer sizing, qualified safety review or gate approval is claimed.


## 11. D-026 line-stage candidate and updated G1 load budget — 2026-11-30T18:25:52+02:00

Section 10 records the corrected known-load subtotal before a replacement line stage was selected. D-026 now carries a two-stage ECC83S common-cathode amplifier plus ECC83S cathode follower inside global negative feedback. The supporting report is `docs/G1_ECC83S_GLOBAL_FEEDBACK_LINE_STAGE_CANDIDATE_REV0_4.md`; the calculation script is `analysis/line_stage/ecc83_global_feedback_line_stage_screen.py`.

The D-026 line-stage candidate adds **7.114 mA stereo** on the provisional 250 V domain and **7.56 VA** heater load. Its ideal-source quasi-static 1 kHz active gain is +22.644 dB into 100 kΩ; MNA with explicit source/grid-stopper cases gives +22.586 dB nominal and +22.517 dB stress. The preferred compensation candidate is 22 pF across the second-stage grid and plate. The conditional connector-gain allocation is +10.012 dB ideal-source quasi-static, +9.954 dB nominal MNA and +9.885 dB stress MNA. It uses the provisional 6.02 dB T-pad loss, 6.00 dB tone-flat / matched DIRECT loss and D-025 RCA transfer of −0.612 dB; carry −0.612 dB as the D-022 XLR closed-loop transfer target. The tone-network loss and XLR feedback target remain unverified.

Updated conditional system load schedule including D-026:

| Candidate rail | Current | Nominal DC power |
|---|---:|---:|
| 250 V | 96.590–96.690 mA | 24.148–24.173 W |
| 180 V | 106.814–126.214 mA | 19.227–22.719 W |
| **Total** | **203.404–222.904 mA** | **43.374–46.891 W** |

The 250 V total includes MM input gain 3.294 mA, MM post-RIAA stage 5.422 mA, D-025 RCA stage 71.38 mA, 6E5 planning load 9.38–9.48 mA, and D-026 line-stage gain/follower 7.114 mA. The 180 V total includes MM RIAA followers 24.014 mA, volume buffers 16–24 mA, and D-022 active ECC88 XLR stage 66.8–78.2 mA. Cross-check: 96.590 + 106.814 = 203.404 mA; 96.690 + 126.214 = 222.904 mA. Power is summed rail by rail; the mixed-rail current is not multiplied by a single voltage.

The updated audio/indicator heater load is **40.32 VA**: eight E88CC, six ECC83S (two MM post-RIAA plus four line-stage tubes), two ECC99 and two 6E5. Adding a separate rectifier heater gives **46.62 VA** for the EZ81 winding option or **49.82 VA** for the GZ34S winding option. These are nominal current × voltage sums only. No transformer VA, secondary RMS current, rectifier/filter waveform, startup margin, mains tolerance, tube variation, PSU loss or thermal allowance is established.

The D-026 nonlinear screen remains quasi-static. A separate small-signal MNA stability screen is now recorded in Section 12, but no LTspice/SPICE simulation, JJ curve validation throughout the trajectory, physical measurement or qualified safety review has occurred. G1/G3 remain open.


## 12. D-026 small-signal MNA AC and stability update — 2026-11-30T18:41:45+02:00

The separate MNA report is `docs/G1_ECC83S_GLOBAL_FEEDBACK_AC_MNA_REV0_3.md`; its calculation script is `analysis/line_stage/ecc83_global_feedback_ac_mna.py`. The model includes tube inter-electrode capacitances, 0.47 µF input/interstage coupling, 220 µF output coupling, 30 kΩ / 22 µF global feedback, 22 pF stage-2 grid-to-plate compensation, 1 MΩ grid returns, grid stoppers, source resistance, 100 kΩ output-stage input and explicit nominal/stress stray-capacitance assumptions.

| MNA result | Nominal | Stress |
|---|---:|---:|
| Active gain at 1 kHz | +22.586 dB | +22.517 dB |
| Response at 50 kHz relative to 1 kHz | −0.368 dB | −0.155 dB |
| Phase margin | 85.80° | 72.29° |
| Gain margin | 29.24 dB | 22.26 dB |
| Effective input capacitance at 1 kHz | 8.162 pF | 18.018 pF |

The 22 pF compensation gives a useful margin improvement in the linearized MNA screen. It is not a released component choice or a physical stability result. The D-026 input load for G3 screening is now 1 MΩ || 8.16 pF nominal and 1 MΩ || 18.02 pF stress; 35.9 pF remains a historical stress case for the rejected D-023 stage. Full LTspice with exact layout parasitics, actual D-022/D-025 input networks, tone/DIRECT network, cable/load envelope and tube/component corners remains open. No SPICE simulation or physical measurement is claimed.
