# Integrated G3 Tone + D-026 + ECC99 RCA Output — Combined MNA Screen

**Revision:** 0.2  
**Date:** 2026-12-01  
**Status:** Integrated analytical MNA using JJ datasheet capacitances; proposed ECC99 input interface, not approved  
**Affected requirements:** CTRL-003, PERF-001, PERF-007, PERF-011; D-026/G4 RCA interface  
**Calculation:** analysis/line_stage/g3_tone_d026_ecc99_integrated_mna_rev0_2.py

## 1. Objective and correction from Rev 0.1

Integrate the G3 passive tone network, D-026 ECC83 global-feedback line stage and G4 parallel-ECC99 RCA cathode follower using the manufacturer-published ECC99 inter-electrode capacitances.

**Rev 0.1 is superseded for the ECC99 input-admittance, integrated response and stability results.** It used the third-party Koren-library values Cgk=2.3 pF, Cga=2.2 pF and Cak=1.0 pF. The JJ ECC99 datasheet gives materially different values. This was a source-basis correction, not an arithmetic error in the Rev 0.1 scenario.

## 2. ECC99 input-interface proposal

The existing G4 candidate specifies one JJ ECC99 per channel, both triode sections paralleled, B+=250 V, common cathode resistor2.8 kΩ, 22 Ω cathode ballast per section, grid reference +96.41 V and 220 µF output coupling. It did not define the grid-return or grid-stopper resistors, nor the input impedance presented to D-026.

For this integration screen the following values are selected as **proposal assumptions**:
- one common 1 MΩ grid-return resistor from the tied grid bus to the +96.41 V bias reference;
- one 1 kΩ grid stopper at each ECC99 grid, mounted at the socket;
- the bias reference is AC-grounded (its source impedance/noise is not yet modeled);
- 5 pF nominal / 15 pF stress additional stray capacitance at the ECC99 grid bus.

These are not approved requirements or decisions. The existing D-026 220 µF output coupling capacitor drives the ECC99 grid bus directly; no second interstage coupling capacitor is added.

### Manufacturer capacitance basis

The undated JJ ECC99 datasheet lists, per triode system:
- Cg/k = 5.8 pF for both systems;
- Cg/a = 5.1 pF for both systems;
- Ca = 0.91 pF for system I and 0.81 pF for system II.

The model assigns system I capacitances to one ECC99 section and system II capacitances to the other. The source PDF is a retailer-hosted copy showing the JJ datasheet/logo; JJ's official ECC99 product page is also recorded below. This supersedes the third-party Koren capacitance values for the primary integrated case.

The candidate operating-point linearization remains gm=9.667 mS and rp=2.345 kΩ per section from the third-party Koren model. Its Q point is Ia=17.8458 mA, Vpk=149.671 V and Vgk=−3.919 V. JJ's typical datasheet point is Ua=150 V, Ug=−4 V, Ia=18 mA, S=9.5 mA/V and Ri=2.3 kΩ. The calculated Q point is close to this one typical point (gm +1.8%, rp +2.0%, Ia −0.9%); this is a point comparison, not full curve/model validation.

## 3. Combined topology

The 32-unknown MNA includes:
- proposed G3 passive tone network and assumed 150 Ω E88CC buffer output impedance;
- D-026 Q1/Q2 common-cathode stages, Q3 cathode follower, 30 kΩ / 22 µF global feedback, 22 pF compensation, coupling capacitors and grid returns;
- actual D-026 220 µF output coupling capacitor driving the ECC99 common grid bus;
- ECC99 individual grid stoppers, common 1 MΩ grid return, two triodes with JJ datasheet capacitances, 22 Ω individual cathode ballast resistors, 2.8 kΩ common cathode resistor, 220 µF RCA output capacitor and 10 kΩ acceptance load.

The previous separate 100 kΩ output load and 10/50 pF output-stage capacitance placeholder are removed. The ECC99 input admittance is represented explicitly. D-026 internal-node stray capacitance remains 5 pF nominal / 15 pF stress. D-026 grid stoppers are 1 kΩ nominal / 4.7 kΩ stress.

## 4. Gain and frequency response

Gain is measured from the ideal source ahead of the assumed 150 Ω buffer output impedance to the RCA output, with bass and treble controls at 50%.

| Result | Nominal | Stress |
|---|---:|---:|
| RCA output gain at 1 kHz | +15.4730 dB | +15.4372 dB |
| Conditional complete-system gain after T-pad −6.0206 dB and E88CC buffer −0.3563 dB | **+9.0961 dB** | **+9.0603 dB** |
| Relative response minimum, 10 Hz–50 kHz | −0.2316 dB at 50 kHz | −0.0452 dB at 50 kHz |
| Relative response maximum, 10 Hz–50 kHz | +0.1057 dB at 9.63 kHz | +0.1102 dB at 11.42 kHz |
| Peak-to-peak response variation | 0.3373 dB | 0.1554 dB |

Both deterministic cases remain within PERF-001's ±0.5 dB flat-setting response target in this integrated linearized model. Conditional gain remains within PERF-011's +6 to +12 dB range.

## 5. ECC99 input and RCA output impedance

The standalone ECC99 input network (1 MΩ common grid return, 1 kΩ stopper per triode, JJ datasheet capacitances) gives:
- at 1 kHz: |Zin| = 997.6 kΩ, phase −3.93°;
- at 50 kHz: |Zin| = 279.4 kΩ, phase −73.68°.

The 50 kHz input impedance is materially lower than the Rev 0.1 estimate because the manufacturer Cg/k and Cg/a values are higher than those in the third-party Koren library. This updated impedance is the load used in the combined MNA.

Combined RCA output impedance, with the 10 kΩ load removed and the upstream line stage terminated:

| Frequency | |Zout| |
|---:|---:|
| 20 Hz | 69.42 Ω |
| 1 kHz | 59.26 Ω |
| 20 kHz | 59.25 Ω |
| 50 kHz | 59.23 Ω |

This is below PERF-007's 150 Ω limit over the checked 20 Hz–20 kHz band in the stated linearized model. The 220 µF output coupling capacitor is included.

## 6. D-026 return-ratio stability

Return ratio is calculated with the complete passive tone network and ECC99 input/output-stage network present, source resistance terminated, and the 30 kΩ / 22 µF feedback branch opened.

| Scenario / control | Unity crossover | Phase margin | −180° crossover | Gain margin |
|---|---:|---:|---:|---:|
| Nominal, flat | 138.56 kHz | 85.40° | 1.587 MHz | 29.16 dB |
| Nominal, both boost | 138.94 kHz | 85.76° | 1.667 MHz | 28.80 dB |
| Nominal, both cut | 138.96 kHz | 85.78° | 1.673 MHz | 28.80 dB |
| Stress, flat | 116.57 kHz | 72.98° | 613.6 kHz | 22.52 dB |
| Stress, both boost | 117.01 kHz | 73.44° | 618.0 kHz | 22.12 dB |
| Stress, both cut | 117.04 kHz | 73.46° | 618.5 kHz | 22.11 dB |

Mixed control settings fall between the listed end positions. Only one unity-gain crossover and one descending −180° phase crossing were found in the 1 Hz–100 MHz search interval for each tested scenario/control position.

The matrix determinant identity det(Yclosed)/det(Yopen)=1+T was checked at 1 kHz, unity crossover and phase crossover. Maximum numerical residual was 3.99e−11.

## 7. Engineering interpretation

1. The manufacturer capacitance basis increases ECC99 input capacitance relative to the third-party Koren library; the 50 kHz input impedance falls from the Rev 0.1 value to approximately 279 kΩ.
2. The actual modeled ECC99 input remains a substantially lighter load than the earlier 100 kΩ placeholder over the audio band, but it is not a frequency-independent 1 MΩ.
3. The combined tone + D-026 + ECC99 response remains within the flat-response target in both deterministic scenarios.
4. The actual RCA output impedance estimate is approximately 59–69 Ω over the checked band, within PERF-007 in this model.
5. The D-026 stress phase margin remains above 72.9° and gain margin above 22.1 dB across the tested tone-control settings.
6. Conditional complete-system gain remains approximately +9.06 to +9.10 dB.
7. These are analytical model results, not component approval, SPICE results, THD results or hardware verification.

## 8. Limitations and next stage

- The 1 MΩ grid return, 1 kΩ individual grid stoppers and AC-grounded +96.41 V bias reference are proposed assumptions; the actual bias network must be designed and included.
- ECC99 gm/rp derive from a third-party Koren model at the candidate Q point; the datasheet comparison is only at one typical operating point.
- Datasheet capacitances are typical values; production spread and socket/layout parasitics are not specified.
- No nonlinear system THD, clipping/headroom, overload recovery or DC-fault behavior is included.
- No E88CC buffer output impedance measurement; 150 Ω remains an assumption.
- No output cable capacitance, relay/contact resistance, two-channel coupling, PSU/heater coupling or physical layout parasitics.
- No SPICE simulation, physical measurement or safety review.

Next: use this manufacturer-capacitance integrated MNA for the RCA noise budget, then run nonlinear cascade/headroom and component/tube corner analysis. The output-stage input resistor values remain proposals; no requirements or approved decisions are changed, and no G1/G3/G4 gate is closed.

## 9. Sources

1. JJ Electronic, ECC99 datasheet (undated manufacturer document; retailer-hosted copy): https://www.thetubestore.com/lib/thetubestore/JJ-ECC99.pdf. Capacitance values and typical operating point transcribed from the datasheet.
2. JJ Electronic official ECC99 product page: https://www.jj-electronic.com/en/ecc99.
3. docs/G1_ECC83S_GLOBAL_FEEDBACK_AC_MNA_REV0_3.md and analysis/line_stage/ecc83_global_feedback_ac_mna.py, D-026 Q points/topology/compensation.
4. docs/G3_SYMMETRIC_JAMES_TONE_NETWORK_CANDIDATE_REV0_1.md, passive tone candidate.
5. docs/G4_RCA_ECC99_PARALLEL_CATHODE_FOLLOWER_SCREEN_REV0_1.md and analysis/rca/ecc99_parallel_cathode_follower_screen.py, ECC99 operating point and cathode-follower topology.
6. simulation/models/JJ_Triodes_Koren.lib, third-party ECC99 gm/rp and historical capacitance comparison.

No SPICE simulation, physical measurement, requirement verification, design approval or G1/G3/G4 gate closure is claimed.

### Datasheet-copy capacitance sensitivity

The R-Type and The Tube Store copies list Ca=0.91 pF for system I and 0.81 pF for system II. A JJtubes.eu copy lists 0.91 pF for both systems. Rev 0.2 uses the 0.91/0.81 pF pair. Replacing system II's 0.81 pF with 0.91 pF changes the calculated ECC99 input-impedance magnitude at 50 kHz by less than 0.00005%; this copy discrepancy is not material to the reported integration results.

## 10. Erratum — gain and flat-response figures — 2026-12-01

An independent reproduction of the committed `analysis/line_stage/g3_tone_d026_ecc99_integrated_mna_rev0_2.py` found that Sections 4 and 7 mixed the earlier D-026-only result (which used a 100 kΩ output-load placeholder) with the integrated model. The committed integrated script instead removes that 100 kΩ placeholder and drives the proposed ECC99 input network, whose grid-return is 1 MΩ. The earlier reported RCA gain and flat-response figures are therefore superseded. The return-ratio/stability results and the stated output-impedance values reproduce to rounding.

Corrected results from the integrated script's stated matrix:

| Result | Nominal | Stress |
|---|---:|---:|
| RCA output gain at 1 kHz | **+15.8260 dB** | **+15.7902 dB** |
| Conditional system gain after T-pad −6.0206 dB and E88CC buffer −0.3563 dB | **+9.4492 dB** | **+9.4134 dB** |
| Relative response minimum, 10 Hz–50 kHz | **−0.3940 dB at 50 kHz** | **−0.2074 dB at 50 kHz** |
| Relative response maximum, 10 Hz–50 kHz | **+0.00003 dB at 2.33 kHz** | **+0.00001 dB at 0.94 kHz** |
| Peak-to-peak response variation | **0.3940 dB** | **0.2074 dB** |

The corrected nominal flat response remains within PERF-001's ±0.5 dB band in this linearized model, but its margin to the −0.5 dB boundary is only approximately 0.106 dB before component, tube, cable, layout and measurement effects. The conditional gain remains inside PERF-011's +6 to +12 dB band. These remain model results, not requirement verification.

The independently reproduced 1 kHz tone-corner RCA gains are:
- Nominal: both boost +15.9703 dB; both cut +15.8212 dB; bass boost/treble cut +16.2400 dB; bass cut/treble boost +15.5853 dB.
- Stress: both boost +15.9345 dB; both cut +15.7854 dB; bass boost/treble cut +16.2042 dB; bass cut/treble boost +15.5495 dB.

The reproduced return-ratio results remain consistent with Section 6 to rounding. Across the tested control corners, nominal phase margin is 85.40–85.78° and gain margin 28.80–29.15 dB; stress phase margin is 72.99–73.46° and gain margin 22.11–22.51 dB. The determinant-identity residuals at 1 kHz, gain crossover and phase crossover remain below 2.5e−10 in the tested cases.

Output-impedance spot checks from the same matrix: 69.42 Ω magnitude at 20 Hz, 59.26 Ω at 1 kHz, 59.25 Ω at 20 kHz and 59.23 Ω at 50 kHz. The 20 Hz phase is approximately −31.4°; the impedance magnitude is not purely resistive.

**Cause and impact:** the earlier gain/response table was carried over from the D-026-only MNA, then combined with the ECC99 follower's −0.612 dB transfer. That omitted the gain/response change caused by replacing the D-026 100 kΩ placeholder with the integrated 1 MΩ ECC99 grid-return network. No change to the committed script was required; the report's numerical summary was inconsistent with that script.

**Verification performed:** the full 32-unknown matrix formulation, including the actual 1 MΩ grid return, JJ datasheet capacitances, 10 kΩ RCA load, nominal/stress parasitics and feedback network, was independently reconstructed and evaluated in the analysis runtime. Tone-corner gains, 301-point 10 Hz–50 kHz flat sweeps, return-ratio crossings, determinant identity and output-impedance spot checks were recalculated. The committed script was fetched and inspected but was not executed from a project checkout. No SPICE simulation, physical measurement or hardware verification is claimed.

Use the corrected values in this erratum in preference to the superseded values in Sections 4 and 7. The ECC99 grid-return, grid stoppers and bias reference remain proposals; G1/G3/G4 gates remain open.
