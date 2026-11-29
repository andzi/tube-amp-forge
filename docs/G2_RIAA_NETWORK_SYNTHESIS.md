# G2 Passive RIAA Network Synthesis — Candidate Topologies

**Revision:** 0.1  
**Status:** Preliminary network study; no RIAA circuit or values approved  
**Gate:** G2 phono  
**Date:** 2026-11-29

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

Proceed with **Candidate A/C: conventional split passive RIAA, using two ECC83S gain sections per channel and a separate E88CC buffer** as the first circuit to synthesize. Use the TubeCAD schematic only as a topology reference; rederive all values using the actual JJ tube models/datasheets, source impedance, grid loading and parasitics.

Do not copy the published component values directly into a production schematic. First build the complete transfer function, solve the component values, then verify in LTspice and on a prototype.

## 10. Sources

- John Broskie, “Phono Preamps at Last” (2007), split passive RIAA discussion, topology and example schematic; the article notes the displayed designs had not been tested in hardware or SPICE: https://www.tubecad.com/2007/09/blog0118.htm
- Analog Devices, “Equalization Networks for RIAA Equalizers”, Op Amp Applications Handbook, Section 6 (two exact three-time-constant passive networks): https://www.analog.com/media/en/training-seminars/design-handbooks/Op-Amp-Applications/Section6.pdf
- JJ Electronic ECC83S datasheet: https://www.jj-electronic.com/images/stories/product/preamplifying_tubes/pdf/ecc83s.pdf
- JJ Electronic E88CC datasheet: https://www.jj-electronic.com/images/stories/product/preamplifying_tubes/pdf/e88cc.pdf

**Evidence classification:** RIAA time constants are approved requirements. Insertion-loss comparison and reference topology are source-based. The 1 kHz gain recovery is analytical. Candidate component values are not validated; no simulation or measurement is claimed.
