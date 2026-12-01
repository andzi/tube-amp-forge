# G3 James Passive Tone-Control Loaded MNA Screen

**Revision:** 0.1  
**Date:** 2026-12-01  
**Status:** Analytical candidate screen; topology and values not approved  
**Affected requirements:** CTRL-003, PERF-001, PERF-011; D-026 tone-network interface  
**Calculation:** `analysis/volume_control/james_tone_network_loaded_mna.py`

## 1. Objective and disposition

Recover a complete, traceable passive two-band topology and determine whether its published component set is suitable for the Tube Amp Forge gain and loading architecture. The James network in Ramón Vargas Patrón's 2004 analysis is sufficiently documented to model: the paper provides the complete circuit, component values, potentiometer connections and design equations [1].

**Disposition: reject this published James component set as the leading project candidate.** It produces approximately 21.03 dB insertion loss at its optimized flat setting. This is incompatible with the current G3 gain allocation unless the active line-stage gain architecture is substantially changed. This does not reject passive tone control or CTRL-003; it rejects this particular high-loss candidate for the current gain plan.

## 2. Inputs and evidence classification

| Input | Value | Classification |
|---|---:|---|
| R1 | 10 kΩ | Published design example |
| R2 bass potentiometer | 100 kΩ | Published design example |
| R3 | 1 kΩ | Published design example |
| C1 / C2 | 47 nF / 470 nF | Published standard-value version |
| R4 | 5 kΩ | Published design example |
| R5 | 500 kΩ | Published design example; output shunt |
| R6 treble potentiometer | 500 kΩ | Published design example |
| C3 / C4 | 820 pF / 8.2 nF | Published standard-value version |
| Source resistance | 150 Ω | Project screening assumption: proposed maximum buffer-source target |
| D-026 input | 1 MΩ // 18.661 pF | D-026 stress equivalent capacitance at 50 kHz; constant-C screening load |

The 150 Ω source resistance is an assumption, not a measured E88CC output impedance. The published article's design example uses 500 Ω source impedance and states that source resistance should be about 20 times smaller than R1. The project 150 Ω case therefore satisfies that source-to-R1 ratio with margin.

The 18.661 pF D-026 value is the stress-case equivalent capacitance at 50 kHz from the project's D-026 MNA report. Treating it as a constant capacitor across 10 Hz–50 kHz is a screening approximation, not the full D-026 input admittance.

## 3. Circuit model

The complete published James network is represented by nodal admittance analysis:
- Input source with finite series resistance; R1 connects the source node to the upper bass-pot terminal.
- R2 split into upper/lower pot sections; the wiper node connects to C1, C2 and R4.
- C1 and C2 connect the respective R2 end nodes to the wiper.
- R3 connects the lower bass-pot end to ground.
- R4 connects the bass wiper to the output.
- R5 connects the output to ground.
- The treble branch is C3 from the input source node to the upper R6 terminal, split R6 sections meeting at the output wiper, then C4 from the lower R6 terminal to ground.
- D-026's 1 MΩ grid return and equivalent input capacitance are connected at the output.

Both potentiometers are modeled as ideal linear tracks. Contact resistance, track taper, wiper noise, gang mismatch and parasitic capacitance/inductance are omitted. Endpoint positions use limiting near-zero resistance rather than ideal topology contraction; the numerical endpoint results should therefore be treated as screening values.

## 4. Flat-setting search and result

A deterministic two-variable minimax search selected the bass and treble wiper fractions that minimize peak-to-peak gain variation over 10 Hz–50 kHz, with the stress D-026 capacitance connected.

| Result | Value |
|---|---:|
| Bass wiper fraction, top-to-bottom | 0.90720 |
| Treble wiper fraction, top-to-bottom | 0.90337 |
| Mean insertion gain over log-spaced search points | −21.0263 dB |
| Peak-to-peak response variation, 10 Hz–50 kHz | 0.02322 dB |

The optimized flat response is essentially level, but its absolute insertion loss is approximately 21.03 dB. The optimum is near 90% of each potentiometer track, not at the electrical midpoint. These fractions are model results for ideal linear potentiometers, not recommended mechanical dial markings.

Flat-position response:

| Frequency | Gain |
|---:|---:|
| 10 Hz | −21.0418 dB |
| 20 Hz | −21.0361 dB |
| 100 Hz | −21.0190 dB |
| 1 kHz | −21.0301 dB |
| 10 kHz | −21.0186 dB |
| 20 kHz | −21.0189 dB |
| 50 kHz | −21.0222 dB |

The response-shape result is comfortably within PERF-001 by itself, but PERF-001 is a complete-system requirement. It does not compensate for the excessive insertion loss.

## 5. Control-corner response

Gain at 10 Hz / 100 Hz / 1 kHz / 10 kHz / 50 kHz:

| Bass / treble setting | 10 Hz | 100 Hz | 1 kHz | 10 kHz | 50 kHz |
|---|---:|---:|---:|---:|---:|
| Both boost ends | −1.572 dB | −10.747 dB | −20.993 dB | −10.795 dB | −2.004 dB |
| Both cut ends | −40.641 dB | −30.717 dB | −20.998 dB | −30.055 dB | −43.579 dB |
| Bass boost / treble cut | −1.572 dB | −10.725 dB | −20.413 dB | −30.058 dB | −43.578 dB |
| Bass cut / treble boost | −40.654 dB | −30.865 dB | −20.425 dB | −10.649 dB | −1.995 dB |

The boost/cut labels refer to the end positions of the respective control as described by the source topology. The network has a deep midband insertion loss even when its low/high shelves are boosted. It is not a low-loss restricted-range control.

## 6. Output-impedance interface

With the D-026 load removed and the source shorted, the flat-position output impedance is:

| Frequency | (|Z_{out}|) | Phase |
|---:|---:|---:|
| 20 Hz | 12.518 kΩ | −16.337° |
| 1 kHz | 5.240 kΩ | −5.021° |
| 20 kHz | 5.152 kΩ | −0.267° |
| 50 kHz | 5.152 kΩ | −0.107° |

At 50 kHz, the 5.152 kΩ magnitude is below the project's provisional 9.91 kΩ real-resistance screen for a 0.10 dB D-026 loading allocation. Applying the D-026 stress equivalent capacitance changes the flat-position gain at 50 kHz by about 0.0044 dB relative to the same network with zero D-026 capacitance. The full D-026 input admittance is not represented.

## 7. Gain-budget consequence

Using the existing candidate chain:
- 50 kΩ T-pad maximum-volume loss: −6.0206 dB;
- E88CC buffer gain: (20log_{10}(0.959813)=-0.3563) dB;
- James flat-position loss at 1 kHz: −21.0301 dB;
- D-026 line-stage gain: +22.586 dB;
- candidate RCA correction: −0.620 dB.

The resulting conditional connector gain is approximately **−5.44 dB**, not within PERF-011's +6 to +12 dB target. To reach +10 dB net gain with all other terms unchanged, the active gain after the volume control would need to be about **+38.03 dB**, approximately 15.44 dB more than the current D-026 candidate. This is a material architecture penalty and would require a new headroom, noise, distortion and stability analysis.

A 21 dB tone-flat loss also makes DIRECT gain matching and the existing approximately 6 dB reference-pad strategy inapplicable without redesign.

## 8. Cross-checks and limitations

- The component values match the published standard-value example: 10 kΩ / 100 kΩ / 1 kΩ / 47 nF / 470 nF / 5 kΩ / 500 kΩ / 500 kΩ / 820 pF / 8.2 nF.
- The MNA includes finite source resistance at the common input node feeding both the bass R1 branch and treble C3 branch. The output-impedance solve uses the same source node with the ideal source zeroed and source resistance retained.
- The optimized flat-setting transfer was checked at 10 Hz, 20 Hz, 100 Hz, 1 kHz, 10 kHz, 20 kHz and 50 kHz.
- The D-026 stress capacitance is a constant equivalent-C approximation, not the full frequency-dependent input admittance.
- Potentiometers are ideal linear tracks; real track law, wiper contact, dual-gang tracking and ageing are excluded.
- No resistor-noise integration, component tolerance analysis, SPICE simulation, nonlinear transient analysis, physical measurement or safety review is included.

## 9. Engineering conclusion / next stage

Do not carry this 21 dB-loss James network into the project schematic. Keep it as a traceable rejected comparison candidate. Continue the G3 design around the lower-loss restricted-range passive topology already identified in the project analysis. The next calculation must synthesize an explicit, independently defined low-loss two-shelf network (or recover ESP Figure 3's exact circuit) and prove its complete loaded transfer, output impedance and flat-position insertion loss before any values are proposed for approval.

## 10. Source

[1] Ramón Vargas Patrón, “The James-Baxandall Passive Tone-Control Network,” INICTEL, 23 July 2004. The article provides the full James topology, design equations and standard-value example; the published example uses a 500 Ω source and describes the output load assumptions. Accessed 2026-12-01: https://www.cieri.net/Documenti/Documenti%20audio/The%20James-Baxandall%20Passive%20Tone-Control%20Network.pdf

No approval, requirements change, SPICE validation, physical validation or G3 gate closure is claimed.
