# G3 Passive Tone Network + D-026 ECC83S Line Stage — Combined MNA Screen

**Revision:** 0.1  
**Date:** 2026-12-01  
**Status:** Combined analytical MNA screen; candidate topology not approved  
**Affected requirements:** CTRL-003, PERF-001, PERF-011; D-026 G1 input/stability interface  
**Calculation:** `analysis/line_stage/g3_tone_d026_combined_mna.py`

## 1. Objective

Replace the earlier constant-equivalent-capacitance tone-network load screen with a combined nodal model of the proposed G3 passive tone network driving the actual D-026 ECC83S input coupling/grid network. Recalculate closed-loop response, gain and return-ratio stability with the tone controls at their center and end positions.

This is the first full linearized MNA connection of the proposed passive network to the D-026 input model. It is not SPICE or physical validation.

## 2. Combined circuit and inputs

The tone network is the candidate recorded in `docs/G3_SYMMETRIC_JAMES_TONE_NETWORK_CANDIDATE_REV0_1.md`:
- R1=10 kΩ, R2=R6=20 kΩ linear potentiometers, R3=10 kΩ;
- R4=680 Ω, R5=1.5 MΩ;
- C1=C2=51 nF, C3=C4=2.0 nF;
- assumed buffer output resistance 150 Ω.

The tone-network output drives the D-026 external first-grid node through the actual 0.47 µF input coupling capacitor and grid stopper. The D-026 1 MΩ grid return, triode input capacitances and all remaining line-stage nodes are retained. The separate 1 MΩ // 18.661 pF equivalent-C load used in the previous screen is **not** added, avoiding double counting.

D-026 model:
- Q1/Q2: Ia=0.77408 mA, gm=1.40449 mS, gp=14.7018 µS;
- Q3 follower: Ia=2.00907 mA, gm=1.99931 mS, gp=20.3985 µS;
- 68 kΩ plate, 2.26 kΩ gain cathode, 40.2 kΩ follower cathode resistors;
- 30 kΩ / 22 µF global feedback, 22 pF external stage-2 grid-to-plate compensation;
- 1 MΩ grid returns, 0.47 µF coupling capacitors, 220 µF output coupling and 100 kΩ output load.

| Parameter | Nominal | Stress |
|---|---:|---:|
| Grid stopper | 1.0 kΩ | 4.7 kΩ |
| Internal-node stray capacitance | 5 pF | 15 pF |
| Output-stage input capacitance | 10 pF | 50 pF |
| Tone-network source resistance | 150 Ω | 150 Ω |

The D-026 input admittance is now represented by its actual MNA network, not an equivalent capacitor. The tone network is driven by an ideal 1 V source through 150 Ω; E88CC buffer gain is applied separately in the connector gain allocation.

## 3. Closed-loop gain and frequency response

At flat controls (50% bass / 50% treble), gain from the ideal tone-network input source to the internal D-026 output:

| Result | Nominal | Stress |
|---|---:|---:|
| 1 kHz gain | +16.0834 dB | +16.0475 dB |
| Relative response minimum, 10 Hz–50 kHz | −0.2376 dB at 50 kHz | −0.0369 dB at 50 kHz |
| Relative response maximum, 10 Hz–50 kHz | +0.1055 dB at 9.63 kHz | +0.1107 dB at 11.42 kHz |
| Peak-to-peak variation | 0.3430 dB | 0.1476 dB |

Both deterministic cases remain within PERF-001's ±0.5 dB response-shape target at the internal D-026 output with the tone controls flat. The nominal case is more limiting because of its lower node capacitance/output-load allowance interacting with the combined network response.

Conditional maximum-volume connector gain, applying the existing candidate −6.0206 dB T-pad, −0.3563 dB E88CC buffer gain and −0.620 dB RCA correction:
- Nominal: **+9.0865 dB**.
- Stress: **+9.0507 dB**.

Both lie within PERF-011's +6 to +12 dB range. This remains a conditional allocation; the RCA output stage frequency response, full two-channel system and physical DIRECT path are not included.

## 4. Return-ratio stability with tone controls

Return ratio is computed with the complete passive tone network and D-026 input network present, source resistance terminated, and the 30 kΩ / 22 µF global feedback branch opened. The rank-one feedback admittance is restored analytically for closed-loop response.

| Scenario / control | Unity crossover | Phase margin | −180° crossover | Gain margin |
|---|---:|---:|---:|---:|
| Nominal, flat | 137.97 kHz | 85.59° | 1.620 MHz | 29.64 dB |
| Nominal, both boost | 138.34 kHz | 85.95° | 1.62 MHz | 29.23 dB |
| Nominal, both cut | 138.37 kHz | 85.98° | 1.62 MHz | 29.24 dB |
| Nominal, mixed controls | 138.37 kHz | 85.98° | 1.62 MHz | 29.24 dB |
| Stress, flat | 116.08 kHz | 72.59° | 591.9 kHz | 21.80 dB |
| Stress, both boost | 116.51 kHz | 73.04° | 591.9 kHz | 21.44 dB |
| Stress, both cut | 116.53 kHz | 73.07° | 591.9 kHz | 21.43 dB |
| Stress, mixed controls | 116.53 kHz | 73.07° | 591.9 kHz | 21.43 dB |

Only one unity-gain crossing and one descending −180° phase crossing were found in the 1 Hz–100 MHz search interval for each stated scenario/control position. The stress case remains above 72.5° phase margin and 21.4 dB gain margin in this linearized model. The passive tone control positions do not materially degrade the D-026 return-ratio margins.

## 5. Independent algebraic cross-check

The return-ratio calculation uses the matrix determinant lemma. The identity

`det(Y_closed)/det(Y_open) = 1 + T`

was checked at 1 kHz, unity-gain crossover and −180° phase crossover.

| Scenario | 1 kHz residual | Unity-crossing residual | Phase-crossing residual |
|---|---:|---:|---:|
| Nominal | 5.19e−13 | 1.36e−11 | 4.21e−10 |
| Stress | 2.26e−13 | 2.04e−11 | 8.19e−11 |

Residuals are numerical floating-point errors for the evaluated matrices.

## 6. Engineering interpretation

1. The proposed tone network's true D-026 loading is represented by the complete grid/coupling/tube input network, not a 1 MΩ // constant-capacitance substitute.
2. The nominal and stress closed-loop responses remain within the PERF-001 ±0.5 dB shape target at flat tone settings in this combined model.
3. The conditional connector gain remains approximately +9.05 to +9.09 dB, inside PERF-011.
4. The D-026 stress return-ratio margins remain robust across the tested bass/treble control corners.
5. The combined MNA supports carrying this passive tone candidate forward, but does not approve its component values or close G1/G3.

## 7. Limitations and next stage

- Linearized third-party Koren model at nominal Q points; no tube spread, ageing or nonlinear behavior.
- Tone-network potentiometers are ideal linear tracks; contact resistance, wiper noise, gang tracking and parasitic capacitance/inductance omitted.
- Source resistance is assumed 150 Ω and is not a measured buffer output impedance.
- Tone-network resistor thermal noise and wiper noise are not included.
- The output-stage input is represented as 100 kΩ with 10/50 pF scenario capacitance; output-stage dynamics are not modeled.
- No two-channel cross-coupling, PSU impedance, heater coupling, wiring/layout parasitics or cable load.
- No LTspice/ngspice simulation, nonlinear transient analysis, physical measurement or safety review.

Next: propagate tube and resistor noise through this combined MNA, add the E88CC buffer and RCA/XLR output-stage transfer/noise, verify DIRECT-path level matching, then run component/tube corner and nonlinear headroom/THD checks. No requirements or approved decisions are changed; no gate is closed.

## 8. Sources

1. `docs/G1_ECC83S_GLOBAL_FEEDBACK_AC_MNA_REV0_3.md` and `analysis/line_stage/ecc83_global_feedback_ac_mna.py`, D-026 operating points, topology, compensation and model limitations.
2. `docs/G3_SYMMETRIC_JAMES_TONE_NETWORK_CANDIDATE_REV0_1.md` and `analysis/volume_control/symmetric_james_tone_network_candidate.py`, proposed passive network values and stand-alone loaded MNA.
3. Ramón Vargas Patrón, “The James-Baxandall Passive Tone-Control Network,” INICTEL, 23 July 2004, source topology reference.

No SPICE simulation, physical measurement, PERF-001/PERF-011 verification, design approval or G1/G3 gate closure is claimed.
