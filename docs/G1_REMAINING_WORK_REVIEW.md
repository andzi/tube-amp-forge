# G1 Remaining-Work Engineering Review

**Revision:** 0.9  
**Recorded:** 2026-11-30T21:05:00+02:00 (revision 0.9; Europe/Vilnius)  
**Status:** Historical analytical review with current D-022/D-025/D-026 supersession addendum; proposals and unresolved items only  
**Gate:** G1 system architecture — OPEN  
**Authority:** `docs/FINAL_REQUIREMENTS.md` revision 0.4 and approved decisions D-017 through D-021  
**Evidence class:** Analytical arithmetic, manufacturer-data screening, and engineering judgment. No SPICE simulation, physical measurement, transformer design, or qualified safety review is claimed.

## 1. Objective and affected requirements

This note advances the five outstanding G1 work items without promoting a proposal to an approved decision.

Affected requirements include PERF-001 through PERF-007, PERF-011, OUT-001 through OUT-010, PSU-001/002, PH-005, SAFE-001 through SAFE-004, EMC-001 and SYS-002.

Repository inputs reviewed include the current requirements baseline, master prompt, engineering rules, decision register, status, G1 architecture, source/gain budget, integrated line-stage/power reconciliation, line-stage operating point, G3 passive tone analysis, G4 output-stage comparison, G5 heater analysis and G5 rectifier comparison.

## 2. Integrated AC response and headroom

### 2.1 Current nominal gain arithmetic

The candidate line path is:

- 50 kΩ T-pad at maximum setting: approximately -6.02 dB.
- Restricted-range passive tone network at flat: approximately -6.00 dB.
- ECC83S common-cathode stage plus cathode follower: +21.995 dB (Koren-model analytical estimate).
- Dedicated RCA ECC99 output follower: approximately -0.62 dB.
- LL1970 XLR candidate: feedback-dependent closed-loop gain plus a mode-specific input pad intended to yield approximately 0 dB net output-stage correction.

Therefore the current nominal connector gains are approximately:

\[
G_{RCA}=21.995-6.02-6.00-0.62=+9.355\;\mathrm{dB}
\]
\[
G_{XLR}\approx+9.98\;\mathrm{dB}
\]

At maximum volume and flat tone, the resulting small-signal estimates are:

| LINE input | RCA output | XLR differential output |
|---:|---:|---:|
| 0.50 V RMS | 1.47 V RMS | 1.58 V RMS |
| 2.00 V RMS | 5.88 V RMS | 6.32 V RMS |
| 2.10 V RMS | 6.17 V RMS | 6.64 V RMS |

These are arithmetic gain estimates, not clipping or THD predictions. The approved 5 V RMS output is a minimum capability at the specified 1 kHz/10 kΩ condition, not a maximum-output clamp.

### 2.2 50 kHz tone-network loading

The ECC83S gain-stage grid return is 1 MΩ, but the estimated Miller/input capacitance is 35.9 pF. A first-order load estimate is:

\[
Z_L(f)=\left(\frac{1}{1\,\mathrm{M\Omega}}+j2\pi f(35.9\,\mathrm{pF})\right)^{-1}
\]

| Frequency | Approx. |Z| of 1 MΩ || 35.9 pF |
|---:|---:|
| 1 kHz | 0.975 MΩ |
| 10 kHz | 0.405 MΩ |
| 20 kHz | 0.216 MΩ |
| 50 kHz | 88.4 kΩ |

The repository's earlier approximate values (0.82 MΩ, 0.31 MΩ, 0.18 MΩ, 0.081 MΩ) are conservative/rounded estimates and should be corrected to the exact complex-impedance magnitude above if the 35.9 pF || 1 MΩ model is used. At 50 kHz, the capacitive reactance alone is about 88.7 kΩ; in parallel with 1 MΩ the magnitude is about 88.4 kΩ.

**Critical limitation:** this is the load seen by the tone network, not the complete tone-network transfer function. The exact project tone-network component values and full loaded schematic/transfer function are not yet present in the controlled G3 note. Therefore no defensible numerical claim can yet be made for 10 Hz–50 kHz flatness, including the 50 kHz endpoint. The published reference network's reported flat-position deviation at 100 kΩ/1 MΩ cannot be interpolated as if it were the project circuit.

**Required next calculation:** obtain/finalize the exact tone-network R/C/potentiometer values and derive its complex two-port transfer with the E88CC buffer source impedance (candidate approximately 89.7 Ω) and the ECC83S grid's full input admittance. Include grid Miller capacitance as a bias- and frequency-dependent tube-model quantity where practical, plus wiring and relay capacitance. Evaluate DIRECT/reference-pad path separately. Sweep 10 Hz–200 kHz, with explicit reporting at 10 Hz, 20 Hz, 20 kHz and 50 kHz, flat and control extremes.

### 2.3 Headroom screen

The current maximum-volume flat-tone case gives up to 6.64 V RMS differential XLR from a 2.1 V RMS source. The restricted-range tone proposal can approach 6 dB more level at maximum boost than at flat, so a first-order worst-case connector demand is approximately:

\[
6.64\times10^{6/20}=13.25\;\mathrm{V_{RMS,diff}}
\]

This is an operating-envelope screen, not an acceptance requirement. It shows why maximum tone boost and high LINE source level must be included in the internal-node headroom analysis. Since the T-pad and tone network are before the ECC83S gain block in the candidate architecture, calculate the actual peak signal at the ECC83S grid, plate, follower cathode and output-stage input. The output stage must also be checked for clipping and overload recovery; do not assume volume attenuation downstream can protect any stage located before the attenuator.

The 5 V RMS XLR acceptance point corresponds to 2.5 V RMS per leg (3.536 V peak per leg) for ideal symmetrical drive about the common-mode reference. Into 10 kΩ differential, the load current is 0.5 mA RMS and load power is 2.5 mW. These values do not include common-mode loads or output network losses.

**Disposition:** the gain arithmetic is reconciled, but integrated AC response and headroom are not closed. A complete loaded model and exact tone-network implementation are blockers.

## 3. Active differential XLR versus LL1970 transformer

### 3.1 Candidate A — active tube differential output

A valid active solution must create two actively driven tube output legs of equal amplitude and opposite phase. Two architectures remain credible:

1. A tube differential voltage stage followed by symmetrical tube output buffers.
2. A tube voltage-gain stage and active tube phase splitter feeding two tube output buffers.

Both comply with the tube-only output-stage requirement in principle. Neither has a complete project schematic, selected tube operating points, grid-drive/headroom calculation, output impedance calculation, or validated tube-model analysis in the current repository. It would be premature to assign numerical THD, CMRR, output impedance, or B+ current to either active topology.

**Engineering trade-off:** active differential drive avoids transformer core saturation, insertion loss, magnetic pickup and transformer bandwidth limitations. It adds tube sections, heater/B+ demand, coupling nodes and matching requirements. Amplitude/phase balance and CMRR depend on the complete differential circuit and component/tube spread. Output impedance and stability into cable capacitance must be demonstrated for both legs.

A useful screening benchmark is the E88CC JJ typical transconductance of approximately 12.5 mS, giving the crude cathode-follower estimate 1/gm ≈ 80 Ω before degeneration, source loading, frequency effects and feedback. This alone does not establish a ≤75 Ω per-leg target or a ≤150 Ω differential target. A complete design may need higher gm operating conditions, local/global feedback, or another output topology. The benchmark is not a guaranteed tube parameter.

### 3.2 Candidate B — E88CC push-pull plus Lundahl LL1970

The existing LL1970 analysis provides more concrete first-order data:

- Manufacturer specifies ECC88 push-pull drive and a 5.5:1 balanced 1+1 secondary connection (plus a tertiary feedback winding).
- Primary winding DCR: 660 Ω per winding; secondary DCR: 18 Ω per half.
- At 5.00 V RMS differential output, ideal primary signal is approximately 27.5 V RMS.
- At 1.00 V RMS differential output, ideal primary signal is approximately 5.5 V RMS.
- First-order open-loop output-impedance estimate from typical E88CC parameters and winding DCR: approximately 126 Ω per leg and 252 Ω differential.
- Simplified tertiary-feedback bounds in the existing G4 note estimate 64–102 Ω differential, depending on assumed feedback factor. These are not loop predictions or stability evidence.

The LL1970 manufacturer information has a 90 V RMS primary saturation statement at 50 Hz in its datasheet, while the Lundahl product-page table labels the figure at 30 Hz. This discrepancy must be clarified with Lundahl. It does not establish a 20 Hz saturation margin. The 5 V/1 kHz primary voltage arithmetic is below the cited level, but that is not proof of distortion, core linearity or low-frequency headroom.

**Engineering trade-off:** the LL1970 provides a defined balanced secondary, galvanic signal isolation and a tertiary feedback winding; it is a strong implementation candidate. It adds cost, size, magnetic-field/layout sensitivity, core/low-frequency constraints and a transformer model/measurement burden. Lundahl recommends low-impedance drive and mixed feedback for low output impedance/distortion; feedback must be derived from actual winding polarity and loop transfer, not inferred from the turns ratio.

### 3.3 Comparative disposition

| Criterion | Active differential tube stage | E88CC + LL1970 |
|---|---|---|
| True-balanced output | Yes, if both tube-driven legs are symmetrical | Yes, via balanced secondary |
| Tube-only audio stage | Yes | Yes |
| Transformer bandwidth/core limit | None | Present; requires LL1970 data/measurement |
| Galvanic signal isolation | No, absent additional isolation | Yes, secondary isolation |
| Output impedance | Not yet calculated; likely requires deliberate low-Z design | 252 Ω differential first-order open-loop estimate; feedback candidate 64–102 Ω |
| 5 V differential swing | 2.5 V RMS/leg | 27.5 V RMS primary ideal |
| Balance/CMRR | Depends on active circuit matching | Winding balance plus driver/feedback symmetry |
| Power/heat | More tube sections likely; not budgeted | 4 active E88CC triodes stereo; 20–52 mA B+ screening range |
| Evidence maturity | Conceptual only | More detailed analytical screen, still incomplete |

**Recommendation (proposal, not approval):** retain the LL1970 as the lead candidate for the next detailed XLR synthesis because it is purpose-designed for ECC88 push-pull drive and has a feedback winding, while carrying one active differential tube candidate as the no-transformer comparator. Do not select the LL1970 until low-frequency saturation, 10 Hz–50 kHz response, THD, output impedance, loop stability, CMRR, tube operating point and single-fault behavior are demonstrated. Do not discard active differential until a circuit-level comparison exists.

## 4. XLR output-impedance definition and feedback

PERF-007 states ≤150 Ω from 20 Hz to 20 kHz but does not state whether the XLR value is per leg or differential. The G4 first-order LL1970 estimate illustrates why this matters: 126 Ω per leg can coexist with 252 Ω differential.

**Recommended interface definition for approval:**
- RCA: source impedance measured from RCA signal pin to signal return, ≤150 Ω over 20 Hz–20 kHz.
- XLR: differential source impedance measured between pins 2 and 3, ≤150 Ω over 20 Hz–20 kHz.
- Additionally report each leg's impedance to signal reference and their mismatch; for a symmetrical design target each leg should be ≤75 Ω so the differential sum is ≤150 Ω. This per-leg value is a conservative derived design target, not a reinterpretation silently applied to the approved requirement.
- Measure/report common-mode output impedance separately.
- Define measurement with the opposite leg active, a stated common-mode termination, and the output-mode selector in its normal operating state.

This is the recommended engineering interpretation, not an approved change to PERF-007. User approval is required before it becomes the controlled test definition.

**Feedback recommendation:** do not mandate global feedback as an architecture requirement. For the LL1970 candidate, tertiary mixed/global feedback is the leading route to reducing differential source impedance below 150 Ω; the open-loop screen does not meet the recommended differential limit. For active differential, first optimize symmetrical local degeneration/follower drive, then evaluate modest global feedback only if required by output impedance/THD. Any feedback loop must be checked for gain/phase margin over 10 Hz–200 kHz, tube spread, transformer parasitics, output load/cable capacitance, startup, clipping recovery and single faults. A resistor-only beta estimate is not sufficient.

## 5. Heater winding partition and load schedule

Candidate heater loads from the provisional 14-tube audio/indicator complement:

| Proposed heater domain | Tubes | Current at 6.3 V | Nominal VA |
|---|---|---:|---:|
| Phono | 2 ECC83S + 2 E88CC | 1.20 A | 7.56 VA |
| Line/tone + volume | 2 ECC83S + 2 E88CC | 1.20 A | 7.56 VA |
| Output | 2 ECC99 + 2 E88CC | 2.20 A | 13.86 VA |
| Indicators | 2 × 6E5 | 0.60 A | 3.78 VA |
| **Audio + indicators** | **14 tubes** | **5.20 A** | **32.76 VA** |

Rectifier winding alternatives:
- EZ81: separate isolated 6.3 V / 1.0 A winding = 6.30 VA; combined nominal heater sum 39.06 VA.
- GZ34S: separate isolated 5.0 V / 1.9 A winding = 9.50 VA; combined nominal heater sum 42.26 VA.

**Proposed partition:** separate heater domains/windings for phono, line/volume, output, indicators and rectifier. This allows different heater references and physical routing, but the actual transformer may use separate isolated secondaries or suitably insulated split windings only after insulation and common-mode requirements are established. Do not parallel or share windings casually.

**AC/DC recommendation:** balanced/twisted AC is the initial candidate for line/tone and output groups. Compare balanced AC with dedicated filtered/regulator DC for the first phono gain heaters; DC is not automatically quieter once rectifier charging currents and regulator noise are included. Keep 6E5 heaters on their own low-coupling domain. Rectifier heater is always a separate isolated winding (EZ81 6.3 V/1 A or GZ34S 5 V/1.9 A).

This is a nominal load schedule, not a transformer winding rating. Actual winding RMS current, regulation, temperature rise, cold-start voltage, rectifier/regulator waveforms, fuse/inrush and design margin remain uncalculated. Check heater-to-cathode voltage by tube and polarity at warm-up, shutdown and relevant single faults. Notably E88CC has asymmetric H-K limits; 6E5's cited 1944 sheet gives 90 V maximum DC H-K.

## 6. B+ rail and rectifier calculation status

The current candidate load schedule in integrated reconciliation rev 0.8 is:

| Candidate rail | Current | DC power |
|---|---:|---:|
| 250 V domain | 59.772–59.872 mA | 14.943–14.968 W |
| 180 V domain | 48.028 mA | 8.645 W |
| 270 V CT XLR domain | 20–52 mA | 5.40–14.04 W |
| **Total** | **127.8–159.9 mA across different rails** | **28.99–37.65 W** |

Do not multiply the mixed-rail current by one nominal voltage. Total tube-load DC power is the sum of rail powers shown above; this excludes PSU losses, dropping resistors, regulator dissipation, rectifier losses and startup charging.

Rectifier screening:
- EZ81 capacitor-input examples include 150–160 mA under specified transformer/reservoir/effective-series-resistance conditions, with a 50 µF first capacitor limit. The current candidate upper load of 159.9 mA is already at the top of those example values and has no demonstrated design margin.
- GZ34S examples include 250 mA capacitor-input operation under specified conditions and a 60 µF reservoir limit. It is the more credible candidate for the present load envelope, but not selected.
- The optional 0D3/VR150 branch is not part of the base design. If adopted, its upstream branch replaces the unregulated 6E5 current allowance and raises the screening total to approximately 126.6–189.8 mA (or 134.5–189.9 mA with the 12.007 mA/channel volume-buffer point).

**No transformer secondary voltage, reservoir capacitor, choke, series resistance or winding VA is selected.** These cannot be calculated credibly until the exact rail-generation topology is defined, including whether the 250/180/270 V domains derive from one rectified source with dropping/filtering or separate secondaries/rectifier arrangements. The rectifier data must be checked against the actual winding RMS voltage, winding resistance, input-filter type, reservoir capacitance, peak charging current, PIV, startup and high/low mains.

**Preliminary recommendation:** retain one GZ34S rectifier as the leading common B+ source with separately filtered phono, line/output and indicator branches, subject to complete rectifier/transformer calculation. A separate phono transformer/rectifier remains an alternative only if ripple/noise calculations or later measurements justify its additional cost, field source and safety complexity. The 270 V CT XLR domain may require a different secondary arrangement; do not assume it is directly available from the proposed common rail.

## 7. Tube operating-point and dissipation checks

### Existing analytical screens

- ECC83S line gain triode: 0.829 mA, 209.18 V plate-to-cathode, 0.173 W plate dissipation.
- ECC83S line cathode follower: 2.009 mA, 169.235 V plate-to-cathode, 0.340 W plate dissipation; cathode resistor dissipation 0.162 W.
- E88CC volume buffer candidate: 12.007 mA, 98.35 V plate-to-cathode, 1.181 W plate dissipation; cathode resistor dissipation 0.980 W. This is a screening point; JJ typical-point/model mismatch is material.
- ECC99 RCA follower: 18 mA, approximately 150 V plate-to-cathode, 2.70 W plate dissipation; 0.80 W below the 3.5 W maximum rating. The proposed 5.6 kΩ cathode resistor dissipates approximately 1.82 W at 101 V/18 mA and needs thermal derating; the existing G4 note should confirm this arithmetic and resistor sizing.
- E88CC LL1970 driver upper-current screen: 13 mA/triode and 100 V anode-to-cathode gives 1.30 W per triode, below the 1.5 W maximum, but grid bias/current sharing and actual plate/cathode voltages are not solved.
- MM and phono operating points are controlled in their G2 notes; they still require model/curve verification and do not close G1 power design.

### Remaining gaps

The XLR driver needs a full per-triode DC solution; the active differential alternative has no operating point. The ECC99 resistor power, coupling-capacitor fault exposure and output mute architecture need a complete single-fault review. Every tube section, including unused triode sections, must be accounted for. Calculate heater-to-cathode voltages for all selected sections, not only nominal operating points.

## 8. Safety, reliability and verification

- All mains and B+ domains are potentially lethal; construction, live measurement and service require a competent person, rated equipment, an approved discharge procedure and voltage verification.
- Bleeders do not prove capacitors are discharged. Protective earth remains bonded and must never be disconnected to cure hum.
- Do not provide generic creepage/clearance numbers; use the applicable standard and actual working/transient voltage, pollution degree, material group, altitude, insulation class and construction with qualified review.
- Review single faults: open/short bleeders, failed rectifier, open/short filter capacitor, failed heater reference, heater-to-cathode fault, transformer insulation failure, coupling-capacitor short, feedback component open/short and mute relay failure.
- No safety review or energized hardware work has been performed.

## 9. G1 exit evidence versus downstream engineering

The controlling gate definition in `docs/ARCHITECTURE_AND_WORKFLOW.md` is: **system block diagram, source/load interfaces, and gain/power budget, with approved decisions**. The current G1 architecture document's Section 14 scope boundary further states that detailed G2–G6 subsystem design is not a G1 exit condition. Accordingly, the earlier list of eight items is reclassified below; it must not be used to hold G1 open for work assigned to later gates.

### 9.1 G1 exit evidence still required

1. **Coherent functional architecture:** reconcile all confirmed inputs, relay source selection, volume, passive tone/DIRECT function, channel indicators, output selection, RCA/XLR outputs, mute/protection interfaces and power domains in one consistent block diagram.
2. **Interface schedule:** state signal reference levels, source impedances/levels used for design cases, line-input impedance, output voltage definitions, approved 10 kΩ performance-test load, provisional amplifier/cable cases, and every unresolved operating-load assumption. Distinguish acceptance-test loads from normal-use limits.
3. **Evidence-based gain budget:** use D-026/D-025/D-022 only as conditional working candidates; calculate the path by source and mode, show volume/tone assumptions, and do not claim a fixed connector gain while the exact tone and XLR feedback transfers remain unresolved. Keep all superseded D-023-dependent figures excluded.
4. **Domain-level power budget:** reconcile candidate DC current and power separately for each provisional rail and nominal heater VA by function. Explicitly exclude transformer VA, rectifier compliance and winding ratings until G5.
5. **Architecture decision package:** present the candidate block choices, alternatives, trade-offs, evidence and residual risks for explicit user review. Engineering delegation permits development recommendations; it does not itself pass a gate.
6. **Cross-document consistency:** reconcile the architecture, source/gain note, integrated power reconciliation, requirements matrix, decision register and status. Mark every later-gate dependency with its owner gate and do not present it as a G1 blocker.

### 9.2 Reclassified downstream work — not G1 exit blockers

| Work item formerly listed as a G1 blocker | Responsible stage | Required later evidence |
|---|---|---|
| Exact passive tone-network R/C/potentiometer synthesis, loaded response, boost/cut, DIRECT matching and tone-extrema headroom | G3 | Exact two-port transfer and loading calculations; tolerance/channel tracking; simulation and prototype verification |
| Detailed active ECC88 versus LL1970 XLR implementation, output-impedance convention, feedback, CMRR, balance, THD and cable-load stability | G4 | Comparable complete circuits, operating points, loop/stability and load analyses, then explicit design review |
| Exact rail-generation topology, transformer, rectifier, reservoir/filter, winding RMS current and startup | G5 | Datasheet-condition calculations for loaded/unloaded/high-low mains and rectifier peak-current/PIV/inrush limits |
| Heater-domain partition, AC/DC choice, winding regulation/thermal behavior and full H-K transient/fault checks | G5, with G6 safety review | Per-tube H-K envelope, heater waveform/reference and fault analysis; transformer winding/insulation review |
| Full per-triode operating-point, dissipation and heater-cathode verification for each subsystem | Owning subsystem gate (G2/G3/G4/G5) | Complete circuit operating points, ratings/tolerances and startup/fault checks |
| Qualified safety/EMC assessment and applicable jurisdiction | G6 | Applicable standards and construction-specific qualified review |
| Full integrated LTspice model, model validation, tolerance corners and reproducible verification package | G7/G8, supported by G2–G6 designs | Complete schematic/netlist/model provenance, simulator version, logs, raw data, plots and review |

The 10 kΩ load remains an approved performance-test condition; it is not automatically a minimum normal operating load. The representative amplifier input/cable envelope must be completed for G4 output design. G1 must carry this dependency explicitly rather than invent a minimum-load requirement.

### 9.3 G1 disposition

G1 is **OPEN** until Sections 9.1.1–9.1.6 have evidence in the controlled documents and the user explicitly approves the architecture gate. This reclassification does not relax any approved performance requirement, approve a circuit, or authorize construction.

## 10. Verification and source register

**Repository sources:** current controlled project documents listed in Section 1.  
**Manufacturer sources already recorded in the source documents:**
- JJ Electronic ECC83S datasheet: https://www.jj-electronic.com/images/stories/product/preamplifying_tubes/pdf/ecc83s.pdf
- JJ Electronic E88CC datasheet: https://www.jj-electronic.com/images/stories/product/preamplifying_tubes/pdf/e88cc.pdf
- JJ Electronic ECC99 datasheet: https://www.jj-electronic.com/images/stories/product/preamplifying_tubes/pdf/ecc99.pdf
- JJ Electronic EZ81 datasheet: https://www.jj-electronic.com/images/stories/product/rectifying_tubes/pdf/ez81.pdf
- JJ Electronic GZ34S datasheet: https://www.jj-electronic.com/images/stories/product/rectifying_tubes/pdf/gz34s.pdf
- Lundahl LL1970 datasheet: https://www.lundahltransformers.com/wp-content/uploads/datasheets/1970.pdf
- Lundahl line-output application information: https://www.lundahltransformers.com/line-output/
- RCA 6E5 sheet (1944): https://rtellason.com/tubedata/6E5.PDF

**Calculation note:** impedance values in Section 2.2 are recalculated from the stated 1 MΩ parallel 35.9 pF first-order model. All other figures are reconciliations of existing repository analytical estimates or direct arithmetic shown in this note. Datasheet revisions must be confirmed against the exact parts purchased. No simulation, measurement or safety certification is claimed.


## 11. Current architecture supersession after D-022 through D-026 — 2026-11-30T18:27:22+02:00

This review's Sections 2–7 are a 01:17 snapshot and contain earlier candidate descriptions. The current controlled architecture is `docs/G1_SYSTEM_ARCHITECTURE.md` revision 0.33. Apply the following supersession when using this review:

- **Line stage:** D-023 rejects the former one-gain-stage ECC83S/follower circuit. D-026 now carries two ECC83S common-cathode gain stages plus ECC83S cathode follower inside global negative feedback, with 22 pF local compensation across the second-stage grid and plate. Candidate values are in `docs/G1_ECC83S_GLOBAL_FEEDBACK_LINE_STAGE_CANDIDATE_REV0_4.md`; the small-signal MNA screen is `docs/G1_ECC83S_GLOBAL_FEEDBACK_AC_MNA_REV0_3.md`.
- **Line-stage gain:** D-026 ideal-source quasi-static active gain is +22.644 dB into 100 kΩ; MNA with explicit source/grid-stopper cases gives +22.586 dB nominal and +22.517 dB stress. With provisional 6.02 dB T-pad loss, 6.00 dB tone-flat / matched DIRECT loss and D-025 RCA transfer of −0.612 dB, conditional RCA connector gain is +10.012 dB ideal-source, +9.954 dB nominal MNA and +9.885 dB stress MNA. Carry −0.612 dB as the D-022 XLR closed-loop transfer target for gain matching. Tone loss, DIRECT matching and XLR feedback remain unverified. The earlier +9.36/+9.98 dB figures in this review are superseded.
- **Tone-network input load:** the 35.9 pF / 1 MΩ estimate in Section 2.2 belongs to the rejected line-stage candidate. D-026's intrinsic static Miller estimate is 4.61 pF, but the MNA including the 22 pF compensation and stray/source/load cases gives effective input capacitances of 8.162 pF nominal and 18.018 pF stress at 1 kHz. G3 should use 1 MΩ || 8.16 pF nominal and 1 MΩ || 18.02 pF stress, retaining 35.9 pF as a historical stress/reference case until the full AC loop is simulated. See `docs/G3_PASSIVE_TONE_CONTROL_ANALYSIS.md` revision 0.12.
- **Output architecture:** D-025 parallel-section ECC99 is the RCA working candidate. D-022 active ECC88 differential output is the XLR working candidate; LL1970 is a fallback comparison, not the current lead candidate. Detailed circuits and feedback remain G4 work.
- **Power:** including D-026, conditional B+ current is 203.404–222.904 mA across 250 V / 180 V domains, with nominal tube-load DC power 43.374–46.891 W. Audio/indicator heater load is 40.32 VA; separate rectifier-heater alternatives give 46.62 VA (EZ81) or 49.82 VA (GZ34S). These are load sums, not transformer ratings.

**Current next work:** finish the G1-only evidence package in Section 9.1: reconcile the block diagram and interface schedule; rebuild the conditional source-to-output gain budget without relying on unverified tone/XLR transfers; reconcile rail-separated B+ and heater loads; and prepare the architecture alternatives/decision package for explicit user review. Exact tone synthesis is G3, detailed XLR output design is G4, transformer/heater design is G5, qualified safety review is G6, and integrated simulation/verification is G7/G8. G1 remains OPEN. No SPICE simulation, physical measurement, transformer sizing or qualified safety review is claimed by this addendum.


## 11. G1 architecture package evidence map — 2026-11-30T21:05:00+02:00

The consolidated review artifact `docs/G1_ARCHITECTURE_DECISION_PACKAGE.md` revision 0.1 has been created and indexed in README. Its coverage against Section 9.1 exit evidence is:

| G1 exit evidence | Package location | Current disposition |
|---|---|---|
| 9.1.1 Functional architecture | Sections 2 and 2.2 | Draft functional signal/control architecture present; candidate implementation details remain proposals |
| 9.1.2 Source/load interface schedule | Section 3 | Approved test conditions separated from normal operating-load/cable definitions; G4 owns remaining load envelope |
| 9.1.3 Evidence-based gain budget | Section 4 | Conditional RCA source cases and phono references included; XLR gain and exact tone transfer explicitly unresolved |
| 9.1.4 Domain-level power budget | Section 5 | Candidate rail-separated B+ and heater load sums included; transformer/rectifier/winding ratings excluded |
| 9.1.5 Architecture decision package | Sections 6–8 | Alternatives, recommendations, risks and explicit G1 review scope included; user approval pending |
| 9.1.6 Cross-document consistency | Sections 9–11 and linked artifacts | Major controlled references reconciled; remaining interface/decision review and user approval still required |

The user's instruction for a **separate supply architecture** is interpreted at G1 as a dedicated preamplifier PSU, not shared with a power amplifier. The PHONO-specific requirement remains a separate filtered branch; whether that branch receives a dedicated rectifier/transformer is an internal G2/G5 comparison and has not been decided by this clarification.

**Current disposition:** G1 review evidence is assembled, but G1 remains OPEN. This report does not constitute user approval or gate closure. No simulation, measurement, transformer sizing or qualified safety review is claimed.
