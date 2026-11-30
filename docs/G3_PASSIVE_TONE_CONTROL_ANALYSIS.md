# G3 Passive Tone-Control Architecture — Preliminary Analysis

**Revision:** 0.12  
**Status:** Engineering proposal; no topology or values approved  
**Gate:** G3 line/control/tone (preliminary analysis)  
**Date:** 2026-11-30T18:48:27+02:00 (revision 0.11)

## 1. Objective and affected requirements

Develop a passive bass/treble network with a physical DIRECT bypass while preserving the approved line-stage performance and gain range.

Affected requirements: CTRL-003, PERF-001 through PERF-008, PERF-011 through PERF-015, EMC-001 and SYS-002.

## 2. Confirmed requirement and design boundary

- Bass and treble tone controls shall be passive.
- A physical DIRECT bypass shall remove the tone network from the signal path.
- Main analog audio stages remain tube-based; auxiliary semiconductor control is allowed.
- The line-stage net gain shall ultimately be selected within 6–12 dB.
- The frequency-response and THD requirements apply under their approved test conditions; tone-control response must be reported with controls at the defined flat reference setting and DIRECT engaged separately.

The requirements do not yet define the amount of bass/treble adjustment, turnover frequencies, control taper, flat-position loss or whether tone-control boost/cut must be symmetric. Those are design parameters to propose and close in G3.

## 3. Topology clarification

The term “Baxandall” is used for two related but distinct circuits:
- Peter Baxandall's original 1952 circuit uses a tube amplifier and frequency-dependent negative feedback. It is an active feedback tone control, not a passive network.
- The James network is a passive bass/treble tone-control network and is sometimes informally called a “passive Baxandall”.

Because CTRL-003 explicitly requires passive tone controls, the active feedback Baxandall circuit is not the baseline candidate. A passive James-type network or another fully passive two-band shelving network is the relevant comparison.

## 4. Insertion-loss consequence

A passive tone network can only produce relative boost by attenuating other frequencies; it cannot provide absolute power/voltage gain. Its flat or mid-position insertion loss must be recovered by a separate amplifier stage if the overall response is to be restored to the required level.

Published examples of passive James/Baxandall-style networks commonly show approximately 20 dB midband attenuation, with the exact result depending strongly on topology, source impedance, load impedance and component values. This is not a universal constant and must not be used as the design value without circuit-specific analysis.

For a provisional 20 dB flat-position insertion loss:
- Passive network voltage ratio: \(10^{-20/20}=0.1\).
- To achieve +10 dB net line gain from input connector to output connector, the active tube gain blocks must provide +30 dB in aggregate, before accounting for any other losses.
- If the tone network loss is instead 10 dB, the active blocks must provide +20 dB for the same +10 dB net gain.
- DIRECT bypass removes the passive network loss; the bypass path must therefore be gain-matched or the output level will change by the network's insertion loss.

The gain budget must therefore distinguish:
1. connector-to-connector net line gain with DIRECT engaged;
2. connector-to-connector gain with tone controls in the defined flat position;
3. internal gain before/after the passive network;
4. maximum boost/cut response and output headroom at the extremes.

A design that recovers a 20 dB loss using a high-gain stage can still be technically possible, but it raises the internal signal level, noise, overload and headroom burden. It must be evaluated against the 2.0–2.1 V RMS representative LINE source scenario and the 5 V RMS output acceptance point. The volume control location and the gain distribution are therefore coupled to the tone-network design.

## 5. Candidate architectures

### A. Passive James-type bass/treble network, with tube gain recovery

**Advantages**
- Meets the passive tone-control requirement.
- Simple R/C network with no active device inside the tone-control function.
- Provides independent bass and treble adjustment and can be designed for symmetric or asymmetric shelving behavior.
- Can be completely removed by a physical DIRECT switch/relay.

**Disadvantages**
- Insertion loss can be substantial (often around 15–20 dB in common examples).
- Requires a low source impedance and a sufficiently high load impedance; real tube-stage impedances affect the response.
- Gain recovery increases internal signal swing and can affect noise, distortion, overload and output headroom.
- Control interaction and flat-position accuracy depend on component tolerances and potentiometer tracking.

**Disposition:** Retain as the leading passive candidate, but do not freeze until a complete circuit is synthesized and the gain/noise/headroom budget is closed.

### B. Lower-loss passive shelving network

**Advantages**
- May reduce the gain recovery burden and make PERF-011 easier to satisfy.
- Potentially lower internal signal swing and improved overload margin.

**Disadvantages**
- Reduced available boost/cut range or increased interaction may result.
- Must still satisfy the user's expectation of meaningful bass and treble adjustment; that range is not yet numerically specified.
- No performance claim can be made until exact transfer functions and source/load conditions are calculated.

**Disposition:** Evaluate as an alternative to the classic James network. A lower-loss network is preferable if it provides a useful adjustment range without excessive interaction or response error.

### C. Active feedback Baxandall

**Disposition:** Not selected for the baseline because the requirement explicitly says passive tone controls. It may be used only as a comparison reference, not as a substitute without an approved requirements change.

## 6. DIRECT bypass architecture

The bypass must physically remove the tone network from the audio path. Candidate implementation is a high-quality signal relay or mechanically switched multi-pole contact arrangement that:
- connects the pre-tone signal directly to the post-tone node in DIRECT;
- isolates both tone-network input and output to avoid residual loading/stub capacitance;
- has a defined power-loss default state;
- switches under a controlled mute or zero-crossing strategy to prevent pops;
- maintains left/right symmetry and channel isolation.

The relay/contact type must be suitable for low-level audio signals. Contact material, minimum load, insulation, capacitance, contact resistance, life and failure modes must be taken from the selected manufacturer's datasheet. No specific relay has been selected.

## 7. Recommended G3 design targets for analysis (proposals)

For initial circuit synthesis, compare:
- a conventional passive James network with approximately ±10 dB asymptotic shelving capability;
- a lower-loss passive network with approximately ±6 dB capability;
- at least three turnover-frequency sets spanning useful bass and treble adjustment without compromising 10 Hz–50 kHz response in DIRECT.

These are proposed exploration points only. The user has not approved any boost/cut range or turnover frequency. The exact target should be chosen after plots show the effect on representative loudspeaker/room compensation use cases, gain recovery, noise and headroom.

## 8. Required calculations and verification

For each candidate, derive and record:
- Full complex transfer function for source impedance, network components/potentiometers and following-stage input impedance.
- Flat-position insertion loss and its tolerance.
- Maximum bass/treble boost and cut, including interaction between controls.
- Turnover frequencies, shelving slopes and response at 10 Hz, 20 Hz, 20 kHz and 50 kHz.
- Component tolerance and potentiometer tracking effects.
- DIRECT path insertion loss, loading and parasitic capacitance.
- Required active gain recovery and the resulting internal peak voltages at 2.1 V RMS LINE input.
- Noise contribution from resistors and active tube gain blocks.
- THD/headroom impact at maximum output and maximum boost settings.
- Switching transients and failure behavior.

SPICE plan:
- AC sweeps across all relevant control positions and DIRECT.
- Tolerance/worst-case analysis of R/C values and dual-gang control tracking.
- Transient analysis for DIRECT switching and control movement.
- Noise and headroom analysis using validated tube models after a candidate active gain stage exists.
- Later physical measurement of response, insertion loss, channel tracking, crosstalk and switching artifacts.

No SPICE simulation or physical measurement has been performed for this note.

## 9. Preliminary recommendation

Proceed with a **restricted-range passive bass/treble network** as the leading candidate. Elliott Sound Products' Figure 3 topology reports approximately 6 dB flat-position insertion loss, a true flat center, linear pots and maximum boost just under 6 dB. It is materially better suited to this preamp's gain/headroom budget than the traditional James network with approximately 20 dB loss and a less precise flat position. The Figure 3 source states that its circuits were simulated but not built/tested; treat it as a topology reference, not a validated implementation. Synthesize and simulate a project-specific network with the actual tube-buffer source impedance and following-stage input load.

Use a relay-based physical DIRECT bypass with controlled muting as the leading implementation candidate. Keep exact switching hardware and control timing open until the complete circuit and safety/fault analysis exist.

## 10. Sources

- Ramon Vargas Patron, “The James-Baxandall Passive Tone-Control Network” (network analysis and design equations): https://www.cieri.net/Documenti/Documenti%20audio/The%20James-Baxandall%20Passive%20Tone-Control%20Network.pdf
- Elliott Sound Products, “Equalisers” (passive versus active tone control, insertion-loss discussion and topology distinction): https://sound-au.com/articles/eq.htm
- LearnAbout-Electronics, “Amplifier Tone Control” (example passive tone-control response and loading): https://www.learnabout-electronics.org/Amplifiers/amplifiers42.php
- Original P. J. Baxandall, “Negative Feedback Tone Control”, Wireless World, October 1952; correction, November 1952 (historical active feedback circuit).

**Evidence classification:** Published topology descriptions and equations are source-based. Insertion-loss examples are not universal circuit data. All project-specific choices remain proposals; no simulation or measurement is claimed.


## 11. DIRECT-mode gain matching for the traditional 20 dB-loss alternative

A passive tone network with 20 dB flat-position loss cannot simply be bypassed while leaving the same +30 dB recovery gain in circuit. That would make DIRECT approximately 20 dB louder than the tone path, potentially overdriving the output stage and invalidating volume calibration.

For the illustrative +10 dB net-gain case:
- Tone mode: −20 dB passive network +30 dB tube gain recovery = +10 dB net.
- DIRECT mode: tone network removed +10 dB tube gain = +10 dB net.

Therefore, the DIRECT switch must coordinate two functions:
1. physically bypass/isolate the passive tone network; and
2. select the corresponding lower-gain condition in the downstream tube gain block (or an electrically equivalent tube-only gain path).

This gain change is an architecture dependency, not an optional convenience. It must be implemented with a relay/mechanical arrangement whose default state is defined and whose switching is muted/controlled. It must be verified for gain matching, response, THD, noise, headroom and transient behavior in both modes. The final circuit must not introduce a semiconductor active audio gain element; relay-switched passive feedback/degeneration components or alternate tube gain paths are candidates.

The net gain matching tolerance between tone-flat and DIRECT should be specified during G3 design review. No numeric tolerance is added to the approved requirements by this note.


## 12. Updated gain allocation with the T-pad volume ladder and restricted-range tone candidate

The G3 volume-control comparison includes a candidate matched 50 kΩ T-pad ladder with a fixed 6.02 dB loss at maximum volume. With the restricted-range passive tone candidate's approximately 6 dB flat-position loss, the gain allocation for a 10 dB net connector-to-connector line gain becomes:
- Tone-flat: approximately +22.02 dB active tube gain after the volume control, recovering 6 dB tone-network loss and 6.02 dB volume-network loss.
- DIRECT: approximately +22.02 dB active tube gain after the volume control, with the tone network bypassed and a matched 6 dB reference pad inserted in its place.

At maximum tone boost, the network may approach 0 dB net insertion relative to its input, so the overall system gain can rise toward +16 dB. The output stage and volume range must retain adequate headroom for this condition.

These values are before RCA/XLR output-stage gain corrections and source-impedance effects. The DIRECT switching architecture must coordinate the tone-network bypass, gain reduction and output mute. This is now a three-way dependency between the volume ladder, passive tone network and tube line-gain block. It remains a proposal and must be recalculated if the volume ladder or tone topology changes.


## 13. Restricted-range passive tone network — leading implementation candidate

The leading candidate is based on the restricted-range passive bass/treble network described by Elliott Sound Products, Figure 3:
- Approximately 6 dB insertion loss with both controls centered.
- True flat response at the centered positions.
- Linear potentiometers.
- Maximum boost just under 6 dB, with more available cut.
- Low source impedance required; high following-stage input impedance preferred.

### Project-specific targets (proposals)

- Bass shelf: nominal transition region around 100 Hz.
- Treble shelf: nominal transition region around 10 kHz.
- Flat-position insertion loss: approximately 6 dB.
- Maximum boost: less than 6 dB.
- Controls: one stereo-ganged bass control and one stereo-ganged treble control, using matched linear tracks.
- Buffer source impedance: target no more than 150 Ω across the audio band, with the final E88CC buffer operating point verified.
- Following-stage input: 1 MΩ nominal, subject to stability and grid-current checks.

The 100 Hz / 10 kHz corners are project proposals, not values from the ESP figure. The source's exact Figure 3 component values are not copied here; the network must be synthesized or independently recreated and then verified with the actual 150 Ω-or-lower source and 1 MΩ load. The source notes that a 100 kΩ load produces about 0.3 dB flat-position deviation while a 1 MΩ load reduces it to about 0.03 dB, reinforcing the need for a high-impedance following stage.

### Gain and DIRECT coordination

With the candidate 50 kΩ T-pad volume ladder:
- Maximum-volume attenuation: 6.02 dB.
- Tone-flat attenuation: approximately 6 dB.
- Net connector-to-connector gain target: +10 dB.
- Required active tube gain after the volume control, in tone-flat mode: approximately +22.02 dB, before RCA/XLR output-stage gain corrections.
- If DIRECT inserts a properly terminated reference pad that reproduces the tone network's approximately 6 dB flat-position loss, the active tube gain remains approximately +22.02 dB.
- If DIRECT instead bypasses the tone network with no replacement pad, the active tube gain must be switched to approximately +16.02 dB to preserve the same +10 dB net gain.

The preferred candidate is the first arrangement: physically bypass/isolate the tone network and insert a passive reference pad with approximately 6 dB loss, while keeping the downstream tube gain stage's bias and gain fixed. This avoids switching tube-stage feedback or degeneration. However, a simple 6 dB pad is not automatically equivalent to the tone network: its source/load terminations and port impedances must be synthesized so that it does not disturb the preceding buffer, following grid load, response, or switching transient. If a suitable reference pad cannot be made to match those interfaces, use relay-switched tube-stage gain as the fallback; in that case, the no-pad DIRECT gain is approximately +16.02 dB, not +22.02 dB.

The earlier wording that listed +16.02 dB as the DIRECT active gain while also retaining the 6 dB reference pad was inconsistent. The two valid alternatives above resolve that ambiguity. Use a coordinated relay sequence with output muting to prevent switching transients. The gain-matching tolerance between tone-flat and DIRECT must be set during G3 review; no new numerical requirement is created here.

### Verification

1. Derive the exact transfer function with both potentiometers at 0%, 25%, 50%, 75% and 100%.
2. Simulate independent bass/treble sweeps and all corner combinations with source impedance 150 Ω and load 1 MΩ.
3. Include potentiometer track mismatch, resistor/capacitor tolerances and channel-to-channel component matching.
4. Verify flat response, boost/cut limits, interaction, insertion loss, output impedance and noise.
5. Verify the physical DIRECT relay bypass and gain switch in both channels.
6. Measure frequency response, channel tracking, THD, noise and switching transients on a prototype.

No circuit-level simulation or physical measurement has been performed for this candidate.


## 14. Integration with the preliminary ECC83S line-stage input

The current line-stage candidate in `docs/G1_LINE_STAGE_OPERATING_POINT_PRELIMINARY.md` uses an ECC83S common-cathode gain stage with an estimated Miller/input capacitance of approximately 35.9 pF at its candidate gain, and a 1 MΩ grid-return resistor. The tone network therefore does **not** see a purely resistive 1 MΩ load.

The first-order load is:

\[
Z_{load}(f)=\left(\frac{1}{1\,M\Omega}+j2\pi f\cdot35.9\,pF\right)^{-1}
\]

Corrected complex-load results (the earlier approximate magnitudes in this section were inaccurate):
- 1 kHz: |Z| = 0.9755 MΩ, phase = −12.71°
- 10 kHz: |Z| = 405.3 kΩ, phase = −66.09°
- 20 kHz: |Z| = 216.4 kΩ, phase = −77.50°
- 50 kHz: |Z| = 88.32 kΩ, phase = −84.93°

ESP reports that its Figure 3 flat-position deviation is approximately 0.03 dB with a 1 MΩ load, increasing to about 0.3 dB with a 100 kΩ load. The candidate line-stage load approaches 81 kΩ at 50 kHz, so the 1 MΩ response statement cannot be applied directly. The actual flat-position response may be materially worse at the upper end of the required 10 Hz–50 kHz band.

This is an integration risk for PERF-001 and for tone-flat/DIRECT gain matching. Do not claim that the current tone-network candidate meets the line-stage response requirement until the full network is re-simulated with:
- E88CC volume-buffer source impedance and output capacitance;
- the actual bass/treble potentiometer positions and component values;
- the 1 MΩ || 35.9 pF ECC83S input load, preferably using the full tube model rather than a fixed capacitor;
- the DIRECT reference pad and its actual source/load terminations.

If the resulting response error consumes too much of the ±0.5 dB line-stage allowance, revise the line-stage input capacitance/gain distribution or select a different passive network. The 35.9 pF value is a model estimate, not a measured input capacitance.


## 15. Corrected ECC83S input-load calculation and tone-network loading boundary

Revision 0.5 contained incorrect approximate magnitudes for the 1 MΩ || 35.9 pF line-stage input. Recalculation gives:

\[
Z_L(f)=\left(\frac{1}{1\,M\Omega}+j2\pi f(35.9\,pF)\right)^{-1}
\]

| Frequency | \(|Z_L|\) | Phase |
|---:|---:|---:|
| 10 Hz | 1.000 MΩ | −0.129° |
| 20 Hz | 1.000 MΩ | −0.258° |
| 100 Hz | 0.9997 MΩ | −1.292° |
| 1 kHz | 975.5 kΩ | −12.71° |
| 10 kHz | 405.3 kΩ | −66.09° |
| 20 kHz | 216.4 kΩ | −77.50° |
| 50 kHz | 88.32 kΩ | −84.93° |

The earlier values 0.82 MΩ at 1 kHz, 0.31 MΩ at 10 kHz, 0.18 MΩ at 20 kHz and 0.081 MΩ at 50 kHz are withdrawn.

For a first-order tone-network Thevenin model, if its output impedance is approximated as a **pure resistance** \(R_{th}\), then:

\[
H_{load}(f)=\frac{Z_L(f)}{R_{th}+Z_L(f)}
\]

This isolates the effect of the following ECC83S input load; it does not represent the complete tone-network transfer. Calculated additional loading loss:

| Assumed tone-network \(R_{th}\) | 1 kHz | 10 kHz | 20 kHz | 50 kHz |
|---:|---:|---:|---:|---:|
| 150 Ω | −0.0013 dB | −0.0013 dB | −0.0013 dB | −0.0013 dB |
| 1 kΩ | −0.0087 dB | −0.0087 dB | −0.0088 dB | −0.0092 dB |
| 5 kΩ | −0.0433 dB | −0.0439 dB | −0.0455 dB | −0.0570 dB |
| 10 kΩ | −0.0864 dB | −0.0886 dB | −0.0951 dB | −0.1402 dB |
| 24 kΩ | −0.2061 dB | −0.2181 dB | −0.2543 dB | −0.4993 dB |

Under this simplified resistive-output-impedance model, approximately 24.0 kΩ is the maximum \(R_{th}\) that causes 0.5 dB loading loss at 50 kHz. This is **not** a recommended design target: PERF-001's total ±0.5 dB response allowance must also cover the tone network's own response, source impedance, coupling components, output-stage input, tolerances and other stages. A lower output impedance provides useful margin.

The existing E88CC volume-buffer estimate of 89.7 Ω is its output resistance at the buffer output; it is not the tone network's output Thevenin impedance. The network's actual complex \(Z_{out}(f)\) must be derived from its exact component values and control settings. The 89.7 Ω source impedance must be included at the network input, and the 1 MΩ || 35.9 pF load at its output.

### Consequence for synthesis

The project-specific network cannot be assigned a verified transfer function from the published flat-loss statement alone. The ESP Figure 3 reference describes approximately 6 dB center loss, under-6 dB maximum boost, linear controls and near-flat centre response, but its performance is conditional on low source impedance and high load impedance. The 100 kΩ versus 1 MΩ loading examples are not a substitute for the actual project load model. See https://sound-au.com/articles/eq.htm (Figure 3 discussion).

Before claiming the 100 Hz / 10 kHz project turnover proposals, synthesize or transcribe a complete circuit and compute the exact nodal transfer with:
- 89.7 Ω candidate source resistance (plus buffer output capacitance and coupling network);
- both actual potentiometer track sections and wiper positions;
- all fixed R/C elements;
- 1 MΩ || 35.9 pF following-stage input;
- DIRECT/reference-pad path and switch parasitics.

The exact Figure 3 schematic component labels/values are not transcribed in the project source note, and the project has not yet controlled an independently specified circuit. Therefore this revision deliberately does not invent a purported exact component set or claim an exact tone-control response.

**Evidence class:** Complex impedance and divider calculations above are analytical. No network SPICE simulation, physical measurement or design approval is claimed.


## 15. Following-stage input-load update after D-026 — 2026-11-30T18:48:27+02:00

Section 14's 35.9 pF / 1 MΩ ECC83S load is the historical estimate for the D-023-rejected one-gain-stage/follower circuit. D-026 is a two-gain-stage ECC83S global-feedback amplifier plus ECC83S follower, with a provisional 22 pF local compensation capacitor across the second-stage grid and plate.

The D-026 static first-order Miller estimate is 4.61 pF intrinsic input capacitance. A separate small-signal MNA including the 22 pF compensation, tube inter-electrode capacitances, coupling networks, grid stoppers and stated stray/source/load assumptions gives the following effective input capacitances:

| Result | Nominal case | Stress case |
|---|---:|---:|
| Effective input capacitance at 1 kHz | 8.162 pF | 18.018 pF |
| Effective input capacitance at 50 kHz | 8.323 pF | 18.661 pF |
| Input impedance magnitude at 50 kHz | 365.2 kΩ | 169.6 kΩ |
| Input impedance phase at 50 kHz | −72.72° | −83.93° |

The nominal case assumes 1 kΩ source resistance, 1 kΩ grid stoppers, 5 pF lumped stray capacitance at each internal node and 10 pF output-stage input capacitance. The stress case assumes 5 kΩ source resistance, 4.7 kΩ grid stoppers, 15 pF lumped stray capacitance and 50 pF output-stage input capacitance. Both use a 1 MΩ grid return and 100 kΩ output-stage input resistance.

For G3 tone-network synthesis, use **1 MΩ || 8.16 pF nominal** and **1 MΩ || 18.02 pF stress** as the current screening loads. Retain **1 MΩ || 35.9 pF** as an additional historical stress/reference case for the rejected D-023 stage until the complete frequency-dependent D-026 input admittance is available. The 4.61 pF value is not the full input capacitance and must not be used alone as the loaded-network model.

The same MNA with 22 pF stage-2 compensation predicts line-stage-only response of 0 to −0.368 dB nominal and 0 to −0.155 dB stress from 10 Hz to 50 kHz, with phase margin 85.80° / 72.29° and gain margin 29.24 / 22.26 dB. These are linearized model estimates, not SPICE or physical results. Full two-channel LTspice with exact layout parasitics, tone network, output-stage input admittance and tube/component corners remains required.

Supporting files: `docs/G1_ECC83S_GLOBAL_FEEDBACK_AC_MNA_REV0_3.md`, `analysis/line_stage/ecc83_global_feedback_ac_mna.py`, and `docs/G1_ECC83S_GLOBAL_FEEDBACK_LINE_STAGE_CANDIDATE_REV0_4.md`.

D-026 remains an engineering-selected candidate; G3 remains OPEN.
