# G2 Passive RIAA Network Synthesis — Candidate Topologies

**Revision:** 0.3  
**Status:** Preliminary network study; no RIAA circuit or values approved  
**Gate:** G2 phono  
**Date:** 2026-11-29T22:54:08+02:00 (initial Git commit)

## 1. Objective

Develop a passive three-time-constant RIAA network suitable for a tube MM stage, including the interaction between network insertion loss, tube-stage source impedance, grid loading, Miller capacitance and output buffering.

Affected requirements: PH-001/002/005, IN-002/003, SYS-002 and EMC-001.

## 2. Confirmed transfer function

The approved RIAA playback characteristic uses:
- 3180 µs (50.05 Hz)
- 318 µs (500.5 Hz)
- 75 µs (2122 Hz)

The ideal unnormalized transfer function is:

\[
H(s)=K\frac{1+s(318\,\mu s)}{[1+s(3180\,\mu s)][1+s(75\,\mu s)]}
\]

The response must be normalized at 1 kHz for reporting. Any additional subsonic/warp filter is separate and is not included in PH-001.

## 3. Candidate A — Conventional split passive RIAA

John Broskie's tube-phono analysis describes a conventional split arrangement:
1. A passive 3180/318 µs shelving network between tube gain stages.
2. A passive 75 µs low-pass section before the final tube buffer.

The article estimates approximately 20 dB insertion loss in the shelving network above 500 Hz; the 75 µs pole adds about 0.9 dB attenuation at 1 kHz if treated as a first-order low-pass at 2122 Hz. This gives a first-order total network loss near 20.9 dB at 1 kHz. Actual loss depends on the tube-stage impedances and exact network termination.

For the provisional 2M Red case from G2:
- Required net phono gain to the phono output: 41.2 dB at 1 kHz.
- Approximate passive RIAA loss: 20.9 dB.
- Required aggregate gain from the active tube gain stages: approximately **62.1 dB at 1 kHz**.
- A practical topology therefore uses two tube gain sections plus a separate output buffer.

This is the leading architecture because it keeps the high-frequency pole ahead of the output buffer and has lower insertion loss than Candidate B.

## 4. Candidate B — Alternative split: 3180 µs pole, then 318/75 µs shelf

The same article discusses an alternative split:
- A separate 3180 µs / 50 Hz low-pass section.
- A passive 318/75 µs shelving section.

It reports approximately 32.55 dB insertion loss for this arrangement, about 12.5 dB more loss than the conventional split. This increases the gain requirement and makes the topology less attractive for a low-noise tube MM stage.

The alternative remains useful as a comparison because its shelving section can be adapted to a low-frequency tone-control function, but that is not required for this phono input.

**Disposition:** Do not use as the baseline unless a full noise/headroom analysis shows a clear advantage.

## 5. Candidate C — TubeCAD reference schematic for a three-triode-per-channel stage

The published TubeCAD schematic provides a useful starting topology:
- First ECC83/12AX7 gain stage.
- Second ECC83/12AX7 gain stage.
- Conventional passive 3180/318 shelving network between the second gain stage and final stage.
- 75 µs low-pass network before the final cathode-follower/buffer stage.
- Output coupling to the following source selector.

The published schematic includes example values:
- 94.4 kΩ series resistor.
- 9.64 kΩ resistor.
- 33 nF capacitor in the shelving network.
- 100 nF coupling capacitor and 1 MΩ grid return.
- 707 kΩ series resistor and 100 pF shunt capacitor in the 75 µs section.
- 300 Ω grid-stopper resistors.
- 1.1 kΩ cathode resistors in the shown stages.

Simple products from the example values:
- 94.4 kΩ × 33 nF = 3115 µs (about 2.0% below 3180 µs).
- 9.64 kΩ × 33 nF = 318.1 µs (approximately 318 µs).
- 707 kΩ × 100 pF = 70.7 µs (about 5.7% below 75 µs).

These products are not the complete network time constants. The article's circuit includes the preceding tube output impedance, following grid return, coupling capacitor, grid-stopper and tube input capacitance. The final response must be calculated from the complete loaded network, not by treating each RC product independently.

**Critical source limitation:** The article explicitly states that its displayed circuit values were derived from the author's calculations/estimates and had not been tested in hardware or SPICE at the time of publication. Treat this as a topology reference only, not a validated design.

## 6. Candidate tube allocation

For a stereo implementation of the three-triode-per-channel arrangement:
- One ECC83S per channel supplies the two voltage-gain triodes.
- One E88CC per channel supplies the final buffer triode (the unused section may be left unused or evaluated for a parallel buffer only after current sharing and thermal behavior are calculated).

Candidate tube types remain proposals. The E88CC buffer operating point must satisfy:
- 1.5 W maximum anode dissipation per triode;
- 20 mA maximum cathode current;
- heater-cathode limits of +120 V / −60 V polarity-dependent;
- sufficient linear output swing and acceptable output impedance.

A cathode follower's approximate small-signal output impedance is related to 1/gm, but the actual value must be derived from its bias, load, cathode resistor, tube spread and wiring.

## 7. Network synthesis and component strategy

For the selected topology:
1. Obtain the actual small-signal output impedance of the preceding tube stage over frequency.
2. Include the following tube's grid-return resistance and input capacitance (including Miller effect where applicable).
3. Include coupling capacitor impedance and any grid-stopper resistor.
4. Derive the full complex transfer function for the actual network.
5. Solve component values to realize the three approved time constants and desired 1 kHz insertion loss.
6. Choose capacitors first from stable film/C0G values, then solve resistor values and use series/parallel combinations only where necessary.
7. Use precision metal-film resistors and stable film capacitors; avoid high-K ceramic capacitors in the RIAA network.
8. Calculate tolerance sensitivity and temperature coefficient effects.

The network must be designed as part of the tube-stage chain. It is not acceptable to calculate the RC time constants in isolation and then attach arbitrary tube stages.

## 8. Required simulation and verification

Create a dedicated LTspice project containing:
- Exact tube model source and provenance for ECC83S and E88CC.
- Full stage schematics and parasitics.
- RIAA network component values and tolerance definitions.
- AC response and gain normalized at 1 kHz.
- Source impedance and grid-return loading.
- Tube operating points, plate dissipation and heater-cathode voltages.
- Noise analysis with explicit model limitations.
- Overload/transient analysis using representative MM cartridge source models.
- Monte Carlo for R/C tolerance and tube parameter variation; list omitted tube ageing, microphonics and noise effects.

Verification:
- Compare simulated RIAA error over the full relevant frequency range with the ideal 3180/318/75 µs response.
- Confirm 1 kHz gain and phono output level for the 2M Red reference.
- Confirm maximum groove-signal headroom and clipping recovery.
- Measure RIAA response, noise, hum and overload on a physical prototype.

No LTspice/ngspice simulation or physical measurement has been performed for this note.

## 9. Preliminary recommendation

The direct-plate Candidate D remains a useful comparison, but the preferred circuit for the next design iteration is now **the low-impedance N1 network driven by an E88CC interstage cathode follower**. Its values, response, tolerance study, operating-point assumptions and power consequences are documented in `docs/G2_MM_INTERSTAGE_BUFFER_COMPARISON.md`. The direct-plate Candidate D's 20.504 dB loss / 0.0316 dB nominal error remains valid only for its own high-source-impedance model; its tolerance sensitivity is materially worse.

Do not copy the published component values directly into a production schematic. First build the complete transfer function, solve the component values, then verify in LTspice and on a prototype.

## 10. Sources

- John Broskie, “Phono Preamps at Last” (2007), split passive RIAA discussion, topology and example schematic; the article notes the displayed designs had not been tested in hardware or SPICE: https://www.tubecad.com/2007/09/blog0118.htm
- Analog Devices, “Equalization Networks for RIAA Equalizers”, Op Amp Applications Handbook, Section 6 (two exact three-time-constant passive networks): https://www.analog.com/media/en/training-seminars/design-handbooks/Op-Amp-Applications/Section6.pdf
- JJ Electronic ECC83S datasheet: https://www.jj-electronic.com/images/stories/product/preamplifying_tubes/pdf/ecc83s.pdf
- JJ Electronic E88CC datasheet: https://www.jj-electronic.com/images/stories/product/preamplifying_tubes/pdf/e88cc.pdf

**Evidence classification:** RIAA time constants are approved requirements. Insertion-loss comparison and reference topology are source-based. The 1 kHz gain recovery is analytical. Candidate component values are not validated; no simulation or measurement is claimed.


## 11. Re-synthesized N1 network for the candidate ECC83S stage impedances

The Analog Devices *Op Amp Applications Handbook*, Section 6-1, Figure 6-9, presents passive three-terminal RIAA networks N1 and N2 and states that they realize the 3180/318/75 µs characteristic. The same section describes passive use between two wideband gain blocks. Its published N1 values assume their intended source/load conditions; copying those values directly into a high-output-impedance tube stage is not justified.

A tube-compatible N1 candidate was numerically re-synthesized for this small-signal interface:

| Parameter | Candidate model |
|---|---:|
| Preceding ECC83S source resistance | 38.5 kΩ |
| Preceding plate-node capacitance | 5 pF (assumption) |
| Input coupling capacitor | 22 µF |
| Following grid return | 1 MΩ |
| Following grid/wiring capacitance | 100 pF (assumption) |
| Output coupling capacitor | 2.2 µF |

The 38.5 kΩ source resistance is the first-order value (100\,k\Omega\parallel62.5\,k\Omega), using a proposed 100 kΩ plate resistor and the JJ ECC83S typical plate resistance of 62.5 kΩ at its published 250 V / 1.2 mA characteristic point. This is a source model, not a selected or solved tube operating point. The 100 pF following-stage capacitance is a conservative allowance for grid-to-cathode capacitance, Miller effect, wiring and socket parasitics; it must be replaced by the actual second-stage gain and layout estimate.

**Candidate N1 component values:**

| Component | Value |
|---|---:|
| R1 (series arm) | 32.4 kΩ |
| R2 (shunt-branch resistor) | 5.36 kΩ |
| C1 (series-to-ground capacitor) | 44.2 nF |
| C2 (capacitor in parallel with R2) | 15.0 nF |

Topology: R1 is in series from the first-stage coupling capacitor to the RIAA output node. From that output node, R2 is in parallel with C2; the resulting impedance is in series with C1 to signal reference. The output node is coupled to the second ECC83S grid through 2.2 µF. The exact node order is shown in `simulation/riaa/passive_riaa_candidate.cir`.

**Analytical result for the stated model:**
- Calculated insertion loss at 1 kHz: **20.504 dB**.
- Maximum normalized magnitude error relative to ideal 3180/318/75 µs RIAA from 10 Hz to 50 kHz: **0.0316 dB**, occurring at 50 kHz.
- Selected points: 10 Hz −0.017 dB; 20 Hz −0.014 dB; 100 Hz +0.004 dB; 1 kHz 0 dB; 20 kHz +0.021 dB; 50 kHz +0.032 dB.

This is a numerical linear-network calculation using the assumptions above. It is not a SPICE result, tube-stage simulation, measured RIAA response or proof of tolerance compliance. The calculation is reproducible with `analysis/riaa/passive_riaa_ac_check.py`; an LTspice-compatible passive-network netlist is supplied separately. The netlist has not been run in LTspice in this environment.

### Sensitivity and next checks

The assumed plate-node capacitance materially affects the upper-band error. With the same component values, increasing this assumed capacitance from 5 pF to 10 pF increases the maximum normalized error to approximately 0.068 dB; at 20 pF it rises to approximately 0.21 dB. The actual first-stage plate capacitance and wiring must therefore be estimated from the selected tube, gain, socket, layout and interconnect. The network must be re-optimized if the source impedance, coupling capacitors, second-stage grid load or parasitics change.

The candidate also requires:
1. A solved first ECC83S operating point and actual small-signal output impedance.
2. Actual second-stage gain, grid input capacitance (including Miller effect), grid stopper and grid-return arrangement.
3. Coupling-capacitor leakage, tolerance, dielectric absorption and low-frequency response review.
4. Resistor/capacitor tolerance and temperature-coefficient analysis.
5. Full tube-model AC/transient simulation after validating the exact JJ ECC83S model against its datasheet curves.
6. Physical RIAA, noise, hum and overload measurements on a safely constructed prototype.

For the 2M Red reference case, the provisional 41.2 dB net phono gain plus this candidate's 20.50 dB insertion loss implies approximately **61.7 dB aggregate gain** from the active tube gain stages at 1 kHz, before any small correction from the final buffer. This replaces the earlier 62.1 dB estimate only for this re-synthesized candidate; it is not a new approved requirement. A first-stage gain near 29.5 dB would leave about 32.2 dB for the second gain stage. The actual gain and headroom must be calculated from the complete loaded tube stages.

**Sources:**
- Analog Devices, Walt Jung, *Op Amp Applications Handbook*, Section 6-1, “Equalization Networks for RIAA Equalizers”, Figure 6-9 and discussion of passive three-terminal use: https://www.analog.com/media/en/training-seminars/design-handbooks/Op-Amp-Applications/Section6.pdf
- JJ Electronic, ECC83S manufacturer datasheet (typical operating parameters and inter-electrode capacitances): https://www.jj-electronic.com/images/stories/product/preamplifying_tubes/pdf/ecc83s.pdf

**Evidence classification:** Tube parameters and network topology are sourced manufacturer/technical-reference data. Component values and response figures are analytical numerical results for explicitly stated assumptions. No LTspice run, tube simulation, physical measurement or gate approval is claimed.
