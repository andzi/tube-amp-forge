# G3 Passive Tone-Control Architecture — Preliminary Analysis

**Revision:** 0.1  
**Status:** Engineering proposal; no topology or values approved  
**Gate:** G3 line/control/tone (preliminary analysis)  
**Date:** 2026-11-29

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

Proceed with a **passive James-type network as the reference candidate**, and in parallel synthesize a lower-loss passive alternative. Do not select the classic ~20 dB-loss form by default: its recovery-gain burden is significant relative to the 6–12 dB approved net-gain range and the high-level source scenario. The preferred solution is the passive network that meets a useful, explicitly defined adjustment range with the smallest practical flat-position loss and acceptable control interaction.

Use a relay-based physical DIRECT bypass with controlled muting as the leading implementation candidate. Keep exact switching hardware and control timing open until the complete circuit and safety/fault analysis exist.

## 10. Sources

- Ramon Vargas Patron, “The James-Baxandall Passive Tone-Control Network” (network analysis and design equations): https://www.cieri.net/Documenti/Documenti%20audio/The%20James-Baxandall%20Passive%20Tone-Control%20Network.pdf
- Elliott Sound Products, “Equalisers” (passive versus active tone control, insertion-loss discussion and topology distinction): https://sound-au.com/articles/eq.htm
- LearnAbout-Electronics, “Amplifier Tone Control” (example passive tone-control response and loading): https://www.learnabout-electronics.org/Amplifiers/amplifiers42.php
- Original P. J. Baxandall, “Negative Feedback Tone Control”, Wireless World, October 1952; correction, November 1952 (historical active feedback circuit).

**Evidence classification:** Published topology descriptions and equations are source-based. Insertion-loss examples are not universal circuit data. All project-specific choices remain proposals; no simulation or measurement is claimed.


## 11. Critical DIRECT-mode gain matching

A passive tone network with 20 dB flat-position loss cannot simply be bypassed while leaving the same +30 dB recovery gain in circuit. That would make DIRECT approximately 20 dB louder than the tone path, potentially overdriving the output stage and invalidating volume calibration.

For the illustrative +10 dB net-gain case:
- Tone mode: −20 dB passive network +30 dB tube gain recovery = +10 dB net.
- DIRECT mode: tone network removed +10 dB tube gain = +10 dB net.

Therefore, the DIRECT switch must coordinate two functions:
1. physically bypass/isolate the passive tone network; and
2. select the corresponding lower-gain condition in the downstream tube gain block (or an electrically equivalent tube-only gain path).

This gain change is an architecture dependency, not an optional convenience. It must be implemented with a relay/mechanical arrangement whose default state is defined and whose switching is muted/controlled. It must be verified for gain matching, response, THD, noise, headroom and transient behavior in both modes. The final circuit must not introduce a semiconductor active audio gain element; relay-switched passive feedback/degeneration components or alternate tube gain paths are candidates.

The net gain matching tolerance between tone-flat and DIRECT should be specified during G3 design review. No numeric tolerance is added to the approved requirements by this note.


## 12. Updated gain allocation with the candidate T-pad volume ladder

The earlier illustrative +30 dB tone-mode gain recovery assumed a unity-gain maximum-volume control. The G3 volume-control comparison now includes a candidate matched 50 kΩ T-pad ladder with a fixed 6.02 dB loss at maximum volume. If this ladder is adopted, the gain allocation for a 10 dB net connector-to-connector line gain becomes:
- Tone-flat: approximately +36.02 dB active tube gain after the volume control, recovering 20 dB provisional tone-network loss and 6.02 dB volume-network loss.
- DIRECT: approximately +16.02 dB active tube gain after the volume control, with the tone network bypassed and the gain switched down by 20 dB.

These values are before RCA/XLR output-stage gain corrections and source-impedance effects. The DIRECT switching architecture must coordinate the tone-network bypass, gain reduction and output mute. This is now a three-way dependency between the volume ladder, passive tone network and tube line-gain block. It remains a proposal and must be recalculated if the volume ladder or tone topology changes.
