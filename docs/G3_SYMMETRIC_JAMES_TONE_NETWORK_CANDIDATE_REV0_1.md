# G3 Low-Loss Passive Bass/Treble Network — Symmetric James-Family Candidate Screen

**Revision:** 0.1  
**Date:** 2026-12-01  
**Status:** New engineering candidate; not approved and not a reproduction of ESP Figure 3  
**Affected requirements:** CTRL-003, PERF-001, PERF-011; D-026 input interface  
**Calculation:** `analysis/volume_control/symmetric_james_tone_network_candidate.py`

## 1. Objective and disposition

Develop an explicit low-loss passive bass/treble candidate after the published standard James network was rejected for its approximately 21 dB flat-setting insertion loss. The candidate uses the James-family topology documented by Vargas Patrón [1], but a new component set is synthesized to give a center-flat response, approximately 6.5 dB insertion loss, separate bass and treble adjustment, and less than 6 dB maximum boost over the specified 10 Hz–50 kHz band.

**Disposition:** carry this as the preferred G3 passive tone-network candidate for complete interface integration and tolerance refinement. This is a proposal only. No requirements, decisions or approval gates are changed. It is not claimed to reproduce Rod Elliott's ESP Figure 3; that exact schematic remains unavailable in a verifiable form. ESP's text description of Figure 3 is only a qualitative reference for a restricted-range passive control [2].

## 2. Proposed topology and component values

The topology is the published James-family passive network, with two linear potentiometers and symmetrical capacitor pairs:

- Input source node feeds R1 to the upper bass-pot terminal and C3 to the upper treble-pot terminal.
- R2 is the bass potentiometer. C1 and C2 connect its upper and lower terminals to its wiper; R3 connects the lower terminal to ground.
- R4 connects the bass wiper to the output node; R5 shunts the output node to ground.
- R6 is the treble potentiometer. Its wiper is the output node; C4 connects its lower terminal to ground.
- D-026 input resistance and equivalent capacitance are connected at the output node.

| Component | Candidate value | Function |
|---|---:|---|
| R1 | 10 kΩ | Input-to-bass network |
| R2 | 20 kΩ linear potentiometer | Bass control |
| R3 | 10 kΩ | Bass-network ground leg |
| R4 | 680 Ω | Bass wiper to output |
| R5 | 1.5 MΩ | Output shunt |
| R6 | 20 kΩ linear potentiometer | Treble control |
| C1 = C2 | 51 nF | Bass control capacitors |
| C3 = C4 | 2.0 nF | Treble control capacitors |

Potentiometer position is modeled as a linear track fraction from 0 to 1, measured top-to-bottom. The 0 end is the boost end for both controls; 1 is the cut end. At 0.5/0.5 the network is nominally flat. Physical knob orientation and end-stop labeling must be established from the final wiring.

## 3. Inputs and assumptions

| Input | Value | Classification |
|---|---:|---|
| Source resistance | 150 Ω | Candidate design assumption; not a measured buffer output impedance |
| D-026 input resistance | 1 MΩ | Existing D-026 grid-return value |
| D-026 equivalent input capacitance | 18.661 pF | Existing D-026 stress equivalent at 50 kHz; treated as constant C for this screen |
| D-026 output load | 100 kΩ in D-026 line-stage model | Not used as tone-network load; tone network sees 1 MΩ D-026 input plus its own R5 |
| Response range | 10 Hz–50 kHz | PERF-001 |
| Source temperature | Not applicable | Transfer-only analysis |

The source resistance is low relative to R1 (150 Ω versus 10 kΩ). Sensitivity was also checked at 89.7 Ω, 500 Ω and 1 kΩ. The 89.7 Ω point is an illustrative lower candidate value, not a measured or approved value.

The constant 18.661 pF load is a screening approximation. The complete D-026 input admittance is frequency-dependent and must replace it in the final cascade MNA.

## 4. Loaded flat response

With both controls at 50% and the 150 Ω source, 1 MΩ // 18.661 pF D-026 load, and the proposed component values:

| Frequency | Gain |
|---:|---:|
| 10 Hz | −6.4240 dB |
| 20 Hz | −6.4239 dB |
| 50 Hz | −6.4235 dB |
| 100 Hz | −6.4224 dB |
| 200 Hz | −6.4228 dB |
| 500 Hz | −6.4594 dB |
| 1 kHz | −6.5127 dB |
| 10 kHz | −6.3972 dB |
| 20 kHz | −6.3904 dB |
| 50 kHz | −6.3912 dB |

A 301-point logarithmic sweep gives:
- minimum: −6.5234 dB at approximately 1.479 kHz;
- maximum: −6.3903 dB at approximately 24.588 kHz;
- peak-to-peak variation: **0.1331 dB** across 10 Hz–50 kHz.

This is within PERF-001's ±0.5 dB response-shape allocation for the tone network by itself. It is not a complete-system response result.

## 5. Control range

Gain at 10 Hz / 100 Hz / 1 kHz / 10 kHz / 20 kHz / 50 kHz:

| Bass / treble setting | 10 Hz | 100 Hz | 1 kHz | 10 kHz | 20 kHz | 50 kHz |
|---|---:|---:|---:|---:|---:|---:|
| Both boost ends | −2.879 | −3.151 | −6.439 | −4.893 | −2.412 | −0.729 |
| Bass boost / treble cut | −2.888 | −3.157 | −6.152 | −6.440 | −8.635 | −14.463 |
| Bass cut / treble boost | −12.390 | −11.254 | −6.782 | −4.771 | −2.370 | −0.722 |
| Both cut ends | −12.390 | −11.255 | −6.531 | −6.413 | −8.623 | −14.461 |

Relative to the 50%/50% flat setting, the maximum simultaneous boost over 10 Hz–50 kHz is **+5.662 dB**, at 50 kHz; the maximum simultaneous cut is **−8.070 dB**, also at 50 kHz. At 100 Hz, bass boost is approximately +3.27 dB and bass cut approximately −4.83 dB. At 10 kHz, treble boost is approximately +1.50 dB and treble cut approximately −0.02 dB; the treble action is stronger by 20 kHz and 50 kHz.

The boost/cut values are model transfer ratios relative to the center-flat setting, not active gain. A passive network never provides absolute voltage gain above its input.

## 6. Output impedance and D-026 loading

With the ideal source zeroed, D-026 load removed and R5 retained, flat-position output impedance is:

| Frequency | Magnitude | Phase |
|---:|---:|---:|
| 20 Hz | 10.86 kΩ | −1.97° |
| 1 kHz | 6.13 kΩ | −20.68° |
| 20 kHz | 2.90 kΩ | −11.56° |
| 50 kHz | 2.77 kΩ | −4.94° |

At 50 kHz the D-026 18.661 pF stress capacitance changes gain by:
- flat controls: approximately −0.0717 dB;
- both boost: approximately −0.0717 dB;
- both cut: approximately −0.0717 dB;
- mixed settings: within the same approximately −0.072 dB worst case.

This is below the provisional 0.10 dB D-026 loading allocation, with approximately 0.028 dB nominal margin. The exact complex input admittance of D-026 has not yet been connected to the tone-network MNA. Output impedance at low frequency is higher, but the D-026 input is predominantly 1 MΩ there; the full cascade must confirm the complete response.

## 7. Source-impedance sensitivity and gain budget

At flat controls:

| Source resistance | 1 kHz gain | 10 Hz–50 kHz ripple |
|---:|---:|---:|
| 89.7 Ω | −6.4905 dB | 0.1585 dB |
| 150 Ω | −6.5127 dB | 0.1331 dB |
| 500 Ω | −6.6404 dB | 0.1781 dB |
| 1.0 kΩ | −6.8200 dB | 0.4647 dB |

The 150 Ω candidate source is comfortably below the 1 kΩ sensitivity point. This does not replace a measured E88CC buffer output impedance.

Conditional maximum-volume connector gain allocation using the current candidate chain:
- T-pad: −6.0206 dB;
- E88CC buffer: (20log_{10}(0.959813)=-0.3563) dB;
- tone network flat loss: −6.5127 dB;
- D-026 line stage: +22.586 dB;
- candidate RCA correction: −0.620 dB.

Result: **+9.076 dB**, within PERF-011's +6 to +12 dB range. This is a conditional calculation, not a complete system gain verification. DIRECT-path level matching remains to be synthesized; a bypass that removes this network must be reviewed for level change.

## 8. Preliminary tolerance Monte Carlo

A 2,000-sample screening run used seed 20261201 and these assumed distributions:
- fixed resistors R1/R3/R4/R5: independent uniform ±5%;
- bass/treble pot total resistance R2/R6: independent uniform ±20%;
- capacitors C1/C2/C3/C4: independent uniform ±10%;
- nominal center settings: each wiper uniformly 0.48–0.52;
- source resistance 150 Ω and D-026 stress load held fixed;
- 31 logarithmically spaced frequencies from 10 Hz to 50 kHz.

Peak-to-peak response-ripple percentiles were approximately:
- 50th: 0.276 dB;
- 90th: 0.405 dB;
- 95th: 0.438 dB;
- 99th: 0.494 dB;
- maximum observed: 0.615 dB.

About 0.85% of these samples exceeded 0.5 dB. A second run with C1/C2 and C3/C4 each treated as matched pairs (same common tolerance per pair) gave a 95th-percentile ripple of 0.369 dB and a 99th-percentile ripple of 0.432 dB; 0.05% exceeded 0.5 dB. This supports specifying/selection-matching each capacitor pair, but does not prove production yield. The assumed distributions are not supplier specifications and no tube variation is included.

## 9. Engineering conclusion and next stage

This candidate is substantially better than the 21 dB-loss James standard-value example:
- flat insertion loss approximately 6.51 dB;
- center-flat ripple approximately 0.133 dB;
- maximum boost approximately 5.66 dB;
- worst D-026 capacitive-load increment approximately 0.072 dB;
- conditional connector gain approximately +9.08 dB.

Carry it forward as the preferred passive tone-network candidate for the next engineering stage. Before schematic approval:
1. connect the exact complex D-026 input admittance to the tone-network MNA rather than using a constant equivalent capacitor;
2. verify full-system response and gain across the source/load envelope;
3. calculate resistor thermal noise and potentiometer/wiper noise;
4. verify pot law, center-flat repeatability, dual-gang tracking, channel matching and component tolerance corners;
5. synthesize and check the physical DIRECT bypass level-matching path;
6. integrate with the RCA/XLR output-stage noise, headroom and stability models.

No requirement is marked verified, no decision is approved, and no G3 gate is closed.

## 10. Sources

[1] Ramón Vargas Patrón, “The James-Baxandall Passive Tone-Control Network,” INICTEL, 23 July 2004. Used as a traceable source for the network topology; this report uses a newly synthesized component set, not the paper's standard-value example: https://www.cieri.net/Documenti/Documenti%20audio/The%20James-Baxandall%20Passive%20Tone-Control%20Network.pdf

[2] Rod Elliott, “Equalisers, The Various Types And How They Work,” ESP, Figure 3 qualitative description of a restricted-range passive bass/treble control. The original figure image and exact component values were not recovered, so this candidate is not represented as a reproduction: https://sound-au.com/articles/eq.htm

No SPICE simulation, nonlinear transient analysis, physical measurement, requirement verification, design approval or G3 gate closure is claimed.
