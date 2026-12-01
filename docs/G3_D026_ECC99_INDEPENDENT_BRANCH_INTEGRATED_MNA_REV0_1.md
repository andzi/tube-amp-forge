# Integrated G3 + D-026 + Independent-Branch ECC99 RCA MNA Screen

**Revision:** 0.1  
**Date:** 2026-12-01  
**Status:** Analytical small-signal integration; independent-branch topology and bias network remain proposals  
**Affected requirements:** CTRL-003, PERF-001, PERF-007, PERF-011; G3/D-026/G4 interface  
**Calculation:** `analysis/line_stage/g3_tone_d026_ecc99_independent_branch_mna.py`

## 1. Objective

Integrate the proposed low-loss passive tone network, D-026 ECC83S global-feedback line stage and G4 independent-cathode ECC99 RCA output alternative in one complex MNA model. Replace the former common-cathode ECC99 output model with:
- separate 5.6 kΩ cathode resistors per section;
- separate 22 Ω / 470 µF AC-coupled output branches;
- two independent 3.9 MΩ grid-return resistors in parallel per grid (1.95 MΩ effective);
- the JJ ECC99 datasheet inter-electrode capacitances.

This checks the AC interface and D-026 loop stability after the single-open grid-return correction and independent-cathode proposal. It is not SPICE or physical validation.

## 2. Inputs and assumptions

### Passive tone network
- R1=10 kΩ, R2=R6=20 kΩ linear potentiometers, R3=10 kΩ;
- R4=680 Ω, R5=1.5 MΩ;
- C1=C2=51 nF; C3=C4=2.0 nF;
- assumed E88CC buffer source resistance: 150 Ω.

### D-026 line stage
- Q1/Q2: gm=1.40449 mS, gp=14.7018 µS;
- Q3: gm=1.99931 mS, gp=20.3985 µS;
- 68 kΩ plates, 2.26 kΩ gain cathodes, 40.2 kΩ follower cathode;
- 30 kΩ / 22 µF global feedback, 22 pF stage-2 grid-to-plate compensation;
- 1 MΩ grid returns, 0.47 µF coupling capacitors, 220 µF output coupling;
- grid stopper 1.0 kΩ nominal / 4.7 kΩ stress;
- internal-node stray capacitance 5 pF nominal / 15 pF stress.

### Independent ECC99 output stage
- two triode sections, each gm=9.667 mS and rp=2.345 kΩ from the third-party Koren model at the candidate Q point;
- JJ datasheet capacitances: Cg/k=5.8 pF, Cg/a=5.1 pF, Ca=0.91 pF / 0.81 pF for systems I/II;
- each section has a 5.6 kΩ cathode resistor;
- each cathode has its own 22 Ω + 470 µF series output branch to the 10 kΩ RCA load;
- each grid has two 3.9 MΩ return resistors to the bias reference (1.95 MΩ effective per grid);
- one 1 kΩ stopper per grid;
- 5 pF / 15 pF ECC99 input-bus stray capacitance nominal/stress.

The +96.41 V bias reference is treated as an ideal AC ground. Its actual output impedance, noise, ripple, startup behavior and protection are not included. The 150 Ω buffer source resistance is an assumption, not a measurement.

## 3. Flat response and gain

Gain is measured from the ideal source ahead of the assumed 150 Ω source resistance to the RCA connector, into 10 kΩ, with both tone controls centered.

| Result | Nominal | Stress |
|---|---:|---:|
| RCA gain at 1 kHz | +15.8547 dB | +15.8189 dB |
| Conditional system gain after −6.0206 dB T-pad and −0.3563 dB E88CC buffer | **+9.4778 dB** | **+9.4420 dB** |
| Relative response minimum, 10 Hz–50 kHz | −0.3940 dB at 50 kHz | −0.2074 dB at 50 kHz |
| Relative response maximum, 10 Hz–50 kHz | +0.00003 dB at 2.33 kHz | +0.00001 dB at 0.94 kHz |
| Peak-to-peak response variation | **0.3940 dB** | **0.2074 dB** |

Both deterministic cases remain within PERF-001's ±0.5 dB flat-response band in this linearized model. The nominal margin to the −0.5 dB boundary is only approximately 0.106 dB; component tolerances, tube spread, cable capacitance, layout parasitics and measurement uncertainty are not included. The conditional gain lies within PERF-011's +6 to +12 dB range, but this is not complete-system verification.

1 kHz RCA gains at the control corners:

| Tone setting | Nominal | Stress |
|---|---:|---:|
| Both boost | +15.9989 dB | +15.9631 dB |
| Both cut | +15.8498 dB | +15.8140 dB |
| Bass boost / treble cut | +16.2687 dB | +16.2329 dB |
| Bass cut / treble boost | +15.6140 dB | +15.5782 dB |

These are level results at the RCA connector, not boost relative to the flat response; the passive network itself does not provide absolute gain.

## 4. D-026 feedback stability

The return ratio is calculated with the complete passive tone network, D-026 input network and independent-branch ECC99 stage connected, while the D-026 30 kΩ / 22 µF feedback branch is opened.

| Scenario / control | Unity crossover | Phase margin | −180° crossover | Gain margin |
|---|---:|---:|---:|---:|
| Nominal, flat | 138.57 kHz | 85.40° | 1.588 MHz | 29.15 dB |
| Nominal, both boost | 138.94 kHz | 85.76° | 1.667 MHz | 28.80 dB |
| Nominal, both cut | 138.96 kHz | 85.78° | 1.673 MHz | 28.80 dB |
| Nominal, mixed controls | 138.96 kHz | 85.78° | 1.673 MHz | 28.80 dB |
| Stress, flat | 116.57 kHz | 72.99° | 613.6 kHz | 22.51 dB |
| Stress, both boost | 117.01 kHz | 73.44° | 618.0 kHz | 22.12 dB |
| Stress, both cut | 117.04 kHz | 73.46° | 618.5 kHz | 22.11 dB |
| Stress, mixed controls | 117.04 kHz | 73.46° | 618.5 kHz | 22.11 dB |

Only one unity-gain crossing and one descending −180° phase crossing were found in the 1 Hz–100 MHz scan for each tested scenario/control position. Tone control position does not materially change the D-026 loop margins in this model.

## 5. RCA output impedance

With the 10 kΩ load removed and the upstream line stage terminated:

| Frequency | Output impedance magnitude | Phase |
|---:|---:|---:|
| 20 Hz | 60.27 Ω | −8.07° |
| 1 kHz | 59.68 Ω | −0.16° |
| 20 kHz | 59.67 Ω | +0.02° |
| 50 kHz | 59.65 Ω | +0.08° |

These values are below PERF-007's 150 Ω limit in the stated linearized model. The single-branch-open output-impedance screen remains the separate result in `docs/G4_ECC99_SINGLE_FAULT_AND_ISOLATED_BRANCH_PROPOSAL_REV0_1.md`: approximately 120.4 Ω at 20 Hz. It is not recalculated here with the complete D-026 feedback loop.

## 6. Cross-checks

- The D-026 feedback return-ratio calculation uses the same rank-one feedback admittance stamp as the earlier integrated MNA.
- The determinant identity `det(Yclosed)/det(Yopen)=1+T` was evaluated at 1 kHz, unity crossover and phase crossover. The maximum residual in the flat nominal/stress cases was below 2.3e−11.
- The output impedance was calculated by removing the 10 kΩ load, grounding the ideal input source and applying a 1 A test current at the RCA connector.
- Both JJ ECC99 systems use the manufacturer capacitance values recorded in the existing Rev 0.2 integration report, not the third-party Koren capacitance values.

## 7. Engineering disposition

The independent-cathode alternative with the proposed redundant grid returns is analytically compatible with the G3 tone network and D-026 line stage under the stated assumptions:
- flat response: 0.394 dB p-p nominal / 0.207 dB p-p stress;
- conditional maximum-volume connector gain: +9.478 / +9.442 dB;
- D-026 stress phase margin: at least 72.99°;
- RCA output impedance: approximately 60 Ω in the two-branch nominal condition.

Carry this topology for the next integration stage, but do not replace the approved design baseline or close G4. The independent bias reference must be designed and included with its actual impedance, noise, ripple, tolerance, startup and fault states. Repeat nonlinear cascade/headroom, tube/section mismatch, output DC protection, per-section B+ protection and noise analysis using the independent-branch circuit.

## 8. Limitations

- Third-party Koren ECC99 gm/rp at one candidate point; no complete JJ curve validation or tube/section spread.
- JJ datasheet capacitances are typical values; socket and layout parasitics remain assumptions.
- Ideal linear potentiometer tracks; no wiper/contact resistance, tracking or ageing.
- Bias reference is ideal AC ground; no source impedance, noise, ripple or fault behavior.
- 150 Ω E88CC buffer source resistance is assumed.
- No output cable capacitance, relay/contact resistance, two-channel coupling, PSU impedance, heater coupling or layout parasitics.
- No nonlinear THD/headroom, startup, transient, grid-current, fuse coordination or safety behavior.
- No SPICE simulation, physical measurement or qualified safety review.

No requirements or approved decisions are changed. G3/G4 gates remain open.

## 9. Follow-on nonlinear cascade

The 1 kHz quasi-static nonlinear cascade using the same independent-branch topology and 975 kΩ per-channel grid-return load is recorded in `docs/G3_D026_ECC99_INDEPENDENT_BRANCH_NONLINEAR_CASCADE_REV0_1.md`. It calculates 0.003703% H2–H10 THD at 1 V RMS RCA output and 0.018595% at 5 V RMS, with peak ECC99 plate dissipation of 2.704 W and 2.785 W per section respectively. This is a separate phase-domain Koren calculation, not SPICE or physical verification; the bias reference remains idealized and tube spread/grid current remain omitted.
