# G4 Output-Stage Architecture Comparison — Preliminary

**Revision:** 0.8  
**Status:** Engineering comparison and proposal; no output topology approved  
**Gate:** G4 outputs (preliminary analysis)  
**Date:** 2026-11-29T22:45:36+02:00 (initial Git commit)

## 1. Objective and affected requirements

Compare the RCA output-stage options and the true-balanced XLR output-stage options against:
- OUT-001/002/003/004/006/007/008/009/010;
- PERF-001 through PERF-008 and PERF-013 through PERF-015;
- SYS-002 and EMC-001.

The user-approved requirements mandate tube-only active audio output stages, true-balanced XLR, selectable RCA/XLR operation, and at least 5 V RMS differential XLR output at 1 kHz into 10 kΩ at no more than 0.1% THD. The approved output impedance limit is ≤150 Ω from 20 Hz–20 kHz, but its XLR per-leg versus differential interpretation remains unresolved. Do not silently assign a new interpretation.

## 2. Confirmed inputs and open interfaces

### Confirmed
- RCA and true-balanced XLR outputs are required.
- The two output modes are selectable; simultaneous operation is not required.
- Active output stages must be tube-only.
- Global negative feedback is permitted but not mandatory.
- The output must be suitable for tube and solid-state power amplifiers.
- The line-stage performance test load is 10 kΩ.
- XLR maximum output is measured differentially between pins 2 and 3.

### Still open
- Whether 10 kΩ is the minimum normal operating load or only the acceptance test load.
- XLR differential and per-leg output impedance definitions.
- XLR common-mode load and input impedance envelope.
- Cable capacitance and length.
- Required CMRR and phase/amplitude symmetry acceptance.
- Output-stage input impedance presented to the line-stage cathode follower.
- Exact tube types, operating points, B+ rails and feedback topology.

## 3. RCA output: dedicated buffer versus shared-stage derivation

### Option A — Dedicated single-ended tube output buffer

A shared line-voltage stage drives a dedicated single-ended tube output buffer for RCA. The buffer is sized for the defined load and output swing.

**Advantages**
- RCA loading is isolated from the XLR circuitry.
- Output impedance and feedback can be optimized specifically for RCA.
- The unselected XLR stage cannot load or inject noise into the RCA output when the output selector is correctly placed.
- Supports D-003/OUT-004's preferred separate-stage starting point.
- Makes RCA fault/mute behavior easier to isolate and verify.

**Disadvantages**
- Additional tube section(s), heater demand, B+ current, heat and cost.
- Additional coupling and grounding nodes.
- Needs a separate stability/THD/noise/headroom verification.

### Option B — RCA derived from a shared output stage

A common tube voltage stage feeds an output network shared with, or tapped from, the balanced output architecture.

**Advantages**
- Lower tube count and power demand may be possible.
- Fewer independent gain blocks.
- Potentially less channel-to-channel gain drift between modes.

**Disadvantages**
- Loading and output impedance depend on the shared network and selector state.
- A single-ended RCA tap from one balanced leg can create asymmetric loading or common-mode interactions.
- A shared stage fault affects both output modes.
- It is harder to guarantee that the inactive output network is fully isolated.

### Preliminary recommendation — RCA

Carry **Option A, a dedicated single-ended tube buffer**, as the preferred candidate. It most directly satisfies the separate-stage preference and allows the RCA output impedance, load drive, muting and THD to be optimized without compromise from the balanced stage. The common voltage-gain stage may still be shared upstream; “dedicated output stage” here means the final active tube buffer/driver is separate.

This is a proposal, not an approved decision. Compare it quantitatively with a shared-stage implementation after the line/tone gain distribution and output load envelope are defined.

## 4. RCA tube candidate screening

JJ's current E88CC datasheet gives a typical operating point of 90 V anode, −1.3 V grid, 15 mA anode current, transconductance 12.5 mA/V, plate resistance 2.6 kΩ and 6.3 V / 0.30 A heater. The JJ ECC99 datasheet gives a typical point of 150 V, −4 V, 18 mA, 9.5 mA/V and 2.3 kΩ, with a 6.3 V / 0.80 A heater.

For a cathode follower, the first-order small-signal estimate \(Z_{out}\approx1/g_m\) gives:
- E88CC at its typical datasheet point: about 80 Ω.
- ECC99 at its typical datasheet point: about 105 Ω.

These are idealized estimates, not guaranteed circuit output impedances. The actual result depends on bias, cathode load, source impedance, tube spread, frequency, feedback, wiring and load. Both candidates merit circuit analysis; E88CC offers lower heater burden and higher typical transconductance, while ECC99 is a higher-current driver family with higher heater demand.

The 5 V RMS RCA output requirement corresponds to 7.07 V peak at the connector. Into 10 kΩ this is 0.50 mA RMS and 0.707 mA peak. Current drive is modest, but the stage still needs sufficient linear voltage swing and must meet the THD limits. No operating point is selected.

## 5. XLR true-balanced output options

### Option X1 — Fully active differential tube output stage

Two tube-driven output legs provide equal-amplitude, opposite-phase signals. The output is taken differentially between pins 2 and 3.

**Advantages**
- Both legs are actively driven by tubes, directly satisfying the true-balanced definition.
- No output transformer frequency-response or core-saturation limitation.
- Output impedance, common-mode and phase symmetry can be tuned in the circuit.
- No transformer insertion loss or magnetic pickup.

**Disadvantages**
- Requires matched/symmetrical signal paths and a defined common-mode reference.
- Tube section spread and passive tolerance affect balance and CMRR.
- More circuitry and heater/B+ load than a single-ended stage.
- Stability and output impedance must be verified with realistic cable capacitance and amplifier input networks.
- A true differential stage must be analyzed as a two-output system; each leg cannot be assessed independently only.

### Option X2 — Single-ended tube voltage stage plus active tube phase splitter and output followers

A single-ended tube gain stage feeds a tube phase splitter that produces equal and opposite signals. Dedicated tube followers drive XLR pins 2 and 3.

**Advantages**
- Conceptually modular; the voltage gain can be shared with the RCA stage.
- Output followers can isolate the phase splitter from the external load.
- Both XLR legs remain actively tube-driven.
- May be easier to trim for gain/phase symmetry than a monolithic differential stage.

**Disadvantages**
- Phase splitter gain and source-impedance mismatch can create amplitude/phase error.
- The phase splitter must drive both follower grids without excess distortion or bandwidth loss.
- More tube sections and interstage coupling than a transformer output.
- CMRR depends on balance throughout the signal path, not only on the output followers.

### Option X3 — Push-pull tube driver plus balanced output transformer

A push-pull tube stage drives a line-output transformer with a balanced secondary. Both XLR legs are driven by the secondary, providing a true-balanced output.

**Advantages**
- Transformer secondary is inherently floating/balanced; galvanic isolation can reduce ground-loop/common-mode coupling.
- Transformer can provide impedance conversion and DC isolation.
- A purpose-designed tube line-output transformer exists: Lundahl LL1970 is specified for ECC88 push-pull drive and includes a tertiary feedback winding.
- No active semiconductor audio device is required.

**Disadvantages**
- Transformer bandwidth, leakage inductance, winding capacitance, copper resistance, core saturation, hysteresis and load dependency must be checked.
- Low-frequency headroom is frequency- and level-dependent.
- High-frequency response and phase may be affected by leakage inductance and capacitance.
- Cost, size, magnetic shielding and mounting orientation add mechanical constraints.
- Transformer data must be checked at the actual 10 kΩ differential load and the project's THD/response conditions.

## 6. Transformer candidate evidence

### Lundahl LL1970 (manufacturer datasheet)

The LL1970 datasheet states:
- Intended as a tube line-output transformer for ECC88 push-pull drive.
- Turns ratio: 5.5 + 5.5 : 1 + 1 + 0.5.
- Primary winding DC resistance: 660 Ω per winding.
- Secondary winding DC resistance: 18 Ω per winding.
- Tertiary winding DC resistance: 55 Ω.
- Maximum input before saturation with primaries in series: 90 V RMS at 50 Hz, corresponding to 16 V RMS output.
- Tertiary winding is identified for feedback.

At 5 V RMS differential output, the ideal primary signal based on the 5.5:1 overall turns ratio is approximately 27.5 V RMS. This is below the stated 90 V RMS / 50 Hz saturation point, but that comparison is not a full margin calculation: the actual winding connection, frequency, load, source impedance, DC balance, waveform and THD criterion must be included. The datasheet does not provide a complete 10 Hz–50 kHz response or project-specific THD guarantee.

The LL1970 is a strong candidate for a detailed transformer-coupled prototype/simulation study, not a selected component.

### Lundahl LL1684 (comparison only)

The LL1684 manufacturer datasheet reports 10 Hz–100 kHz ±1.0 dB at 150 Ω source and 10 kΩ load in its series connection, and 0.1% distortion at +23 dBU / 50 Hz with the primaries in series. Its response tolerance is not sufficient to demonstrate PERF-001's +0/−0.5 dB requirement as published. It is therefore not a leading candidate without circuit-specific equalization/measurement evidence.

## 7. Output-level arithmetic for XLR

The required differential maximum output is 5.00 V RMS across pins 2–3:
- Differential peak voltage: \(5\sqrt{2}=7.07\) V peak.
- With ideal symmetrical drive about zero common-mode, each leg is 2.50 V RMS relative to common, or 3.54 V peak.
- Into a purely differential 10 kΩ load, differential current is 0.50 mA RMS (0.707 mA peak).
- Differential load power is \(V^2/R=25/10000=2.5\) mW.

These are ideal arithmetic values. Actual common-mode load, output resistors, transformer ratio and tube-stage drive must be included. The differential 10 kΩ test load must not be silently replaced by two 5 kΩ loads to ground; those are not electrically identical in the presence of common-mode impedance and parasitics.

## 8. Preliminary recommendation

- **RCA:** dedicated single-ended tube output buffer.
- **XLR:** retain both an active tube differential driver and an ECC88 push-pull / LL1970 transformer driver for detailed analysis. The active topology avoids transformer limitations; the LL1970 option offers a purpose-designed tube push-pull transformer and galvanic isolation. Do not choose between them until response, THD, output impedance, CMRR, noise, load stability, feedback and fault behavior are calculated and simulated.
- **Feedback:** evaluate local and global feedback for each candidate. The LL1970 tertiary winding makes a feedback implementation possible, but does not prove that the loop is stable or beneficial. Any feedback design must be checked across tube spread, load and cable capacitance, startup and overload recovery.
- **Output mode:** preserve relay selection before the two dedicated output stages as the leading architecture, with mute sequencing and fail-safe behavior to be designed.

## 9. Safety and reliability considerations

- Output transformers provide signal isolation, not mains/B+ safety certification. Primary wiring and insulation must be treated according to actual circuit working voltages and applicable standards.
- B+ remains hazardous in the tube output stages. Stored-energy and single-fault analysis are required.
- A failed tube, coupling capacitor, feedback component, transformer winding or relay must not place sustained hazardous DC at an external connector.
- Muting and DC fault protection must be fail-safe and not depend solely on software.
- Protective earth remains bonded; never disconnect PE to cure hum.
- Output connectors, shields and chassis bonding require a current-loop and EMC review.

## 10. Required calculations and verification

For each candidate, complete:
1. Tube operating point, dissipation, grid/cathode/anode voltage, heater current and heater-to-cathode voltage.
2. Gain, voltage swing, current, clipping and overload recovery at 1 V and 5 V acceptance conditions.
3. Output impedance across 20 Hz–20 kHz and the separately reported response range 10 Hz–50 kHz.
4. THD at 20 Hz, 1 kHz and 20 kHz with the approved 10 Hz–200 kHz harmonic integration method; separate THD+N characterization at 1 kHz, 22 Hz–22 kHz.
5. Noise and crosstalk contribution, including the inactive output stage and output-mode relay.
6. XLR amplitude/phase symmetry, common-mode voltage, CMRR and differential/per-leg source impedance.
7. Stability with the defined resistive and capacitive load/cable envelope.
8. Feedback loop gain/phase margin, startup, clipping recovery and tube-parameter variation.
9. Single-fault output DC and mute behavior.

SPICE work must use validated tube models and a transformer model whose provenance and frequency-dependent parameters are documented. If no sufficiently accurate transformer model is available, use analytical bounds and later physical measurement; do not pretend an ideal transformer model proves bandwidth or distortion.

No SPICE simulation, physical measurement or safety review has been performed for this note.

## 11. Sources

- JJ Electronic E88CC manufacturer datasheet: https://www.jj-electronic.com/images/stories/product/preamplifying_tubes/pdf/e88cc.pdf
- JJ Electronic ECC99 manufacturer datasheet: https://www.jj-electronic.com/images/stories/product/preamplifying_tubes/pdf/ecc99.pdf
- Lundahl LL1970 manufacturer datasheet: https://www.lundahltransformers.com/wp-content/uploads/datasheets/1970.pdf
- Lundahl LL1684 manufacturer datasheet: https://www.lundahltransformers.com/wp-content/uploads/datasheets/1684.pdf
- Lundahl line-output transformer range and drive recommendations: https://www.lundahltransformers.com/line-output/

**Evidence classification:** Datasheet values are sourced. Voltage/current calculations are analytical. Architecture recommendations are engineering judgment and remain proposals. No simulation or measurement is claimed.


## 12. LL1970 manufacturer guidance and data discrepancy

The current Lundahl LL1970 datasheet states:
- It is designed for ECC88 push-pull drive.
- It can be connected for 5.5:1 or 11:1 operation and includes a tertiary feedback winding.
- Primary DCR is 660 Ω per winding; secondary DCR is 18 Ω per winding; tertiary DCR is 55 Ω.
- Maximum input before saturation with primaries in series is 90 V RMS at 50 Hz, corresponding to 16 V RMS output.
- Isolation is listed as 4 kV primary-to-secondary and 2 kV winding-to-core.

The Lundahl line-output product page table labels the LL1970's 90 V primary level as a maximum at 30 Hz, while the datasheet says 90 V RMS at 50 Hz. This is a manufacturer-source discrepancy. Obtain clarification from Lundahl before using the value for a low-frequency saturation margin. Until clarified, do not claim a guaranteed 20 Hz or 30 Hz level.

For the balanced 1+1 secondary connection, the datasheet's 5.5:1 ratio is the relevant first-order ratio. A 5.00 V RMS differential output would require approximately 27.5 V RMS primary signal (ideal ratio arithmetic). At 1 V RMS differential output, the primary signal is approximately 5.5 V RMS. The latter is the relevant amplitude for the 10 Hz–50 kHz small-signal frequency-response requirement; the 5 V output requirement is specified at 1 kHz. These calculations do not prove transformer bandwidth or distortion.

Lundahl's line-output application page explicitly recommends low-output-impedance drive and mixed-feedback circuitry to obtain low distortion and low line output impedance. The LL1970's tertiary winding makes feedback a candidate, but loop gain/phase, winding polarity, stability, overload recovery and output impedance must be calculated and simulated. The transformer is not assumed to meet PERF-007 open-loop.

The LL1970 datasheet schematic shows a B+ 270 V label for its ECC88 push-pull application. This is not permission to apply 270 V directly across an E88CC anode-cathode path. The actual E88CC anode-to-cathode voltage, dissipation and heater-cathode voltage must be derived from the complete bias circuit and checked against the JJ datasheet limits. The listed transformer isolation voltage is not, by itself, a product-safety working-voltage or certification claim.


## 13. First-order LL1970 output-impedance screen (analytical estimate)

A rough output-impedance estimate can be made from the JJ E88CC typical point and LL1970 winding DCR, solely to determine whether feedback is likely necessary.

Assumptions:
- Each E88CC triode is near the JJ typical point: \(r_p\approx2.6\,k\Omega\), \(g_m\approx12.5\,mS\).
- Each primary half is driven by one triode; the two primary windings are 660 Ω each.
- Each secondary half is 18 Ω and has a 5.5:1 half-winding turns ratio.
- The secondary centre tap is the signal reference; the outer ends are XLR +Out and −Out.

The approximate open-loop impedance of each secondary leg to the grounded secondary centre tap is:

\[
Z_{leg,ol}\approx\frac{r_p+R_{pri}}{5.5^2}+R_{sec}
=\frac{2600+660}{30.25}+18
\approx126\,\Omega
\]

The differential impedance between the two output legs is approximately twice this value, or **252 Ω**.

For a 10 kΩ differential load connected between pins 2 and 3, each half-secondary sees approximately 5 kΩ to the grounded centre tap. Reflected through the 5.5:1 half-winding ratio, this is approximately 151 kΩ per primary half. The load is therefore light in the ideal turns-ratio model.

If PERF-007 is defined per leg, this typical-point estimate is below 150 Ω. If it is defined differentially between pins 2 and 3, the estimate is above the target. A feedback factor of at least:

\[
T\geq\frac{252}{150}-1\approx0.68
\]

would be needed at the measurement frequency in this simplified differential model. The LL1970 tertiary feedback winding and Lundahl's mixed-feedback recommendation make this worth pursuing.

**Limitations:** This estimate uses the E88CC typical plate resistance at one operating point and adds winding DCR only. It omits transformer magnetizing/leakage inductance, winding capacitance, frequency dependence, tube spread, actual bias point, feedback winding ratio/polarity, load capacitance and common-mode termination. It is not a predicted or measured output impedance. The full circuit must be simulated and measured, and the differential/per-leg requirement definition must be resolved first.

## 14. Balanced secondary connection and output impedance definition

Lundahl's application drawing uses the two 1-turn secondary windings in series, with their junction referenced to signal ground, and the two outer ends as +Out and −Out. The 0.5-turn winding is used for feedback. This produces equal-and-opposite output legs in the intended push-pull connection. The actual winding polarity and connection must be checked against the manufacturer's pin diagram before layout.

For a 10 kΩ differential load connected between XLR pins 2 and 3, each half-secondary sees approximately 5 kΩ to the grounded centre tap. Reflected through the 5.5:1 half-winding ratio, this is approximately 151 kΩ per primary half. The load is therefore light in the ideal turns-ratio model.

The approved PERF-007 value of 150 Ω has no explicit XLR measurement definition. The design review should report all three values over 20 Hz–20 kHz:
- Pin 2 output impedance to signal reference.
- Pin 3 output impedance to signal reference.
- Differential output impedance between pins 2 and 3.

Do not silently interpret the 150 Ω value as either per-leg or differential. A conservative design target would be to meet 150 Ω differential as well as each-leg reporting, but this may require feedback and must be evaluated against the actual tube operating point.


## 15. E88CC driver current and voltage-headroom screen

The candidate E88CC push-pull driver current should not be budgeted only at 5–7 mA per triode. A higher-current operating point may be needed to keep plate resistance/output impedance low. A provisional screening range is **5–13 mA per triode**, or 20–52 mA for the four active XLR-driver triodes in stereo. This is an engineering envelope, not a selected bias.

Illustrative upper-current point:
- B+ center tap: 270 V (as shown in Lundahl's application drawing).
- Primary half-winding DCR drop at 13 mA: \(0.013\times660=8.58\,V\).
- Approximate anode voltage: 261.4 V.
- If anode-to-cathode voltage is held to 100 V, cathode voltage is approximately 161.4 V.
- Anode dissipation: \(100\times0.013=1.30\,W\), below the JJ E88CC 1.5 W limit.
- Heater reference at 110 V would give approximately −51 V heater-to-cathode, within the JJ E88CC −60 V limit, but with limited tolerance margin.

This is only a voltage/dissipation feasibility screen. It does not establish the required grid bias, cathode-tail topology, current sharing, distortion or stability. The actual circuit must establish the operating point from the JJ E88CC curves/model and verify all heater-cathode voltages under startup and fault conditions.

The 5–13 mA range changes the B+ budget materially. Carry the upper current in preliminary transformer/rectifier sizing until the output stage is fully calculated; do not use the 5 mA lower endpoint as a design maximum.


## 16. RCA ECC99 cathode-follower operating-point screen

The dedicated RCA output stage's leading candidate is one ECC99 triode per channel used as a cathode follower. The JJ ECC99 datasheet gives a typical point of 150 V anode, −4 V grid, 18 mA anode current, 9.5 mA/V transconductance and 2.3 kΩ plate resistance; maximum anode dissipation is 3.5 W and maximum heater-cathode voltage is 200 V.

An illustrative operating point is:
- B+ approximately 250 V.
- Cathode/output DC level approximately 100 V.
- Anode-to-cathode voltage approximately 150 V.
- Anode current 18 mA.
- Anode dissipation approximately \(150\times0.018=2.70\,W\), leaving 0.80 W below the 3.5 W limit.
- Heater-to-cathode potential approximately 100 V if the heater is referenced near 0 V, within the 200 V limit.
- Small-signal cathode-follower output impedance approximately \(1/g_m=105\,\Omega\) at the JJ typical point, before wiring and output-coupling effects.

A 100 µF output coupling capacitor into 10 kΩ has:
- Reactance approximately 79.6 Ω at 20 Hz.
- Combined magnitude with a 105 Ω source impedance approximately 132 Ω at 20 Hz, below the 150 Ω target in this first-order model.
- High-pass corner approximately 0.159 Hz, so its calculated loss at 10 Hz is negligible for PERF-001.

The 100 µF capacitor must be rated for the actual DC bias, ripple and fault voltage; a 250 V rating is only an illustrative minimum based on the 100 V nominal cathode node, not a final component selection. The mute relay and detector sense point belong after this capacitor.

This screen assumes the ECC99 typical transconductance remains representative at the chosen bias and ignores frequency-dependent tube parameters, coupling-capacitor ESR/ESL, relay resistance, cable capacitance and tube spread. Verify THD, output impedance and low-frequency response with a complete circuit model and physical prototype.


### RCA output coupling-capacitor single-fault requirement

The ECC99 cathode node is approximately 100 V DC in this candidate. A shorted output coupling capacitor could expose the RCA connector to that DC voltage. The output-stage design must therefore include:
- DC monitoring at the connector side of the coupling capacitor.
- A normally-open/fail-safe output mute relay after the capacitor.
- A defined trip threshold, response time and latched/retry behavior.
- Analysis of capacitor short, leakage, open-circuit and dielectric-breakdown faults.
- Consideration of two series capacitors or another independent fault-limiting measure if the single-capacitor failure analysis requires it.

Do not treat the coupling capacitor alone as the DC-fault protection system. This is an open G4/G6 safety item.


### Refined ECC99 loaded gain/output-impedance estimate

For the illustrative 18 mA point, a 5.6 kΩ cathode resistor gives approximately 101 V cathode DC. With a 10 kΩ output load, the AC cathode load is \(5.6k\parallel10k=3.59k\Omega\). Using \(\mu=22\) and \(r_p=2.3k\Omega\):

\[
A_v\approx\frac{22\times3.59k}{2.3k+23\times3.59k}=0.931
\]

This is approximately −0.62 dB. A first-order loaded source-impedance estimate is:

\[
Z_o\approx\frac{1}{g_m+1/r_p+1/R_k+1/R_L}\approx98\,\Omega
\]

Adding the 100 µF coupling capacitor's 79.6 Ω reactance at 20 Hz gives approximately 126 Ω magnitude, below 150 Ω in this simplified model. These estimates use typical tube parameters and must be replaced by a complete AC/transient model and measurement.


## 17. Output-stage gain coordination with the common line stage

The common line-stage candidate in `docs/G1_SOURCE_AND_GAIN_BUDGET.md` provides approximately +10 dB connector gain before output-stage gain corrections: +22.02 dB active tube gain, −6.02 dB maximum-volume T-pad insertion, and approximately −6 dB tone-flat loss. The final output stages therefore cannot be treated as unity without checking their own transfer.

### RCA path

The refined ECC99 loaded cathode-follower estimate is approximately **−0.62 dB** at the 10 kΩ load. The resulting connector gain is approximately:

[
G_{RCA}=10.0-0.62=+9.38\,dB
]

This remains within the approved 6–12 dB line-stage gain range. The earlier −0.45 dB estimate in the G1 source/gain note is superseded by the refined loaded estimate in Section 16.

### XLR transformer path — first-order gain and feedback screen

Using the JJ E88CC typical values (mu=33), (r_p=2.6,k\Omega), and the LL1970's 5.5:1 half-winding ratio:

- A 10 kΩ differential secondary load reflects to approximately 302.5 kΩ across the full primary, or 151.25 kΩ per primary half.
- Approximate single-triode plate gain per half: (mu R_L/(r_p+R_L)=32.44), or 30.22 dB.
- Approximate open-loop differential transformer output gain: (32.44/5.5=5.90), or **+15.41 dB**.

This is a simplified small-signal estimate for a symmetrical push-pull/differential connection, not a complete circuit gain prediction. It shows that the transformer stage cannot be assumed to have unity gain open-loop.

The LL1970 includes a 0.5-turn tertiary feedback winding. Depending on the actual winding connection and feedback reference, the nominal turns ratio relative to the 2-turn differential secondary is 0.25, while relative to one 1-turn secondary half it is 0.5. Treating these as two bounding feedback factors for a first-order screen:

| Assumed feedback factor (eta) | Loop gain (T=Aeta) | Closed-loop differential gain | Estimated differential output impedance from 252 Ω open-loop |
|---:|---:|---:|---:|
| 0.25 | 1.47 | +7.54 dB | 102 Ω |
| 0.50 | 2.95 | +3.48 dB | 64 Ω |

The corresponding input attenuation needed to make the complete XLR output stage approximately unity gain is about **7.5 dB** or **3.5 dB**, respectively. This is a candidate mode-specific input pad ahead of the XLR driver; it does not reduce the feedback's output-impedance benefit. The exact (eta), gain and impedance must be derived from the actual winding polarity, feedback topology, resistor network and tube operating point. The table is not a prediction or a stability proof.

### System-level candidate gain reconciliation

| Path | Common line block before output stage | Output-stage transfer candidate | Approximate connector gain |
|---|---:|---:|---:|
| RCA | +10.0 dB | −0.62 dB | +9.38 dB |
| XLR | +10.0 dB | +3.5 to +7.5 dB closed-loop, plus −3.5 to −7.5 dB input pad | approximately +10.0 dB |

This arrangement keeps both output modes within the approved 6–12 dB line-stage gain range without requiring the common line stage to change gain when RCA/XLR mode is selected. It also makes use of the LL1970 tertiary feedback winding to reduce the estimated 252 Ω differential open-loop impedance to approximately 64–102 Ω in the simplified model.

### Output-level headroom implication

At the 5.00 V RMS differential XLR acceptance point, an ideal 5.5:1 transformer requires approximately 27.5 V RMS differential primary signal, or 13.75 V RMS per primary half. Each tube plate therefore needs approximately 19.45 V peak signal swing around its quiescent point. This is a first-order voltage-swing check only; it does not establish THD ≤0.1%, core linearity, feedback stability or overload recovery.

The 10 dB connector-gain candidate produces 6.32 V RMS from a 2.00 V RMS LINE source at maximum volume with tone flat. This exceeds the 5 V minimum-output acceptance point but is not a required maximum-output ceiling. High-level sources and tone boost require volume attenuation or additional headroom as already identified in the G1 gain note.

**Disposition:** Carry a closed-loop LL1970 XLR driver with a mode-specific input pad as a leading candidate for integrated gain/output-impedance analysis. Do not select the feedback factor, pad value, transformer wiring or tube bias until the complete circuit is derived and simulated.


## 17. Line-stage-to-output-stage input interface

The preliminary ECC83S line-stage candidate in `docs/G1_LINE_STAGE_OPERATING_POINT_PRELIMINARY.md` has an estimated 500 Ω cathode-follower output resistance. Its gain was conservatively screened into a 50 kΩ resistive load. That 50 kΩ value is an internal design stress case, **not an approved output-stage input-impedance requirement**.

For the dedicated RCA and XLR output-stage inputs, carry the following as preliminary interface targets for circuit synthesis:
- Nominal input resistance: approximately 1 MΩ per single-ended input or per XLR leg.
- Minimum normal input resistance: at least 100 kΩ (RCA) and at least 100 kΩ differential (XLR), subject to the actual balanced input topology.
- Additional 50 kΩ resistive stress case at the line-stage buffer output.
- Include grid-to-cathode/grid-to-plate capacitance, grid-return resistors, coupling capacitors, bias networks and wiring in the frequency-dependent input impedance.

These are proposed engineering targets, not new approved requirements. The actual input impedance must be calculated from the selected output-stage topology and reported both differential and common-mode for XLR. The 500 Ω line-stage source can drive these loads in first-order terms, but stability, response, switching and fault behavior still require full analysis.


## 18. ECC99 cathode-follower RCA output candidate — 2026-11-30T10:56:22+02:00

The detailed analytical calculation is recorded in `docs/G4_RCA_ECC99_CATHODE_FOLLOWER_SCREEN_REV0_1.md` and reproduced by `analysis/rca/ecc99_cathode_follower_screen.py`.

**Working candidate:** one JJ ECC99 triode per channel; B+=250 V; 5.6 kΩ cathode resistor; +96 V grid reference; nominal 17.85 mA; approximately 99.94 V cathode; 220 µF output coupling; 10 kΩ acceptance load. This is an engineering-selected candidate under delegated authority, not a frozen schematic.

**Analytical results:** 0.00858% H2–H10 THD at 1 V RMS and 0.04315% at 5 V RMS, both at 1 kHz. The first-order output-impedance estimate including the coupling capacitor is approximately 103.9 Ω at 20 Hz. Q-point plate dissipation is approximately 2.678 W, with a modelled 5 V waveform peak of approximately 2.834 W. Stereo stage load is approximately 35.7 mA B+ and 10.08 VA heater.

**Important limitation:** the 1 V modelled THD is only 0.00142 percentage points below PERF-002's 0.01% limit. This is not connector-level system compliance; upstream distortion, model error, tube spread and parasitics remain unaccounted. Do not treat this stage's standalone result as sufficient system THD margin.

**Safety and open items:** heater elevation/reference, unused triode section disposition, output capacitor short fault, post-capacitor fail-safe mute/DC monitor, thermal derating and single-fault behavior remain open. No SPICE, measurement or safety review is claimed.


## 19. Parallel-section ECC99 RCA output candidate — 2026-11-30T10:58:39+02:00

The preferred RCA working candidate is updated by D-025. One ECC99 per channel has both triode sections paralleled, each with a 22 Ω cathode ballast resistor feeding the common output node. The common node uses 2.8 kΩ to signal reference and 220 µF output coupling. B+=250 V; grid reference≈96.41 V; nominal current≈17.85 mA per triode.

The analytical 1 kHz Koren screen predicts 0.00621% H2–H10 THD at 1 V RMS and 0.03116% at 5 V RMS into 10 kΩ. Estimated output impedance including the coupling capacitor is approximately69.43 Ω at20 Hz. Per-triode dissipation peaks at approximately2.775 W in the 5 V case. Stereo B+ current≈71.38 mA; heater load remains10.08 VA.

The detailed report and script are `docs/G4_RCA_ECC99_PARALLEL_CATHODE_FOLLOWER_SCREEN_REV0_1.md` and `analysis/rca/ecc99_parallel_cathode_follower_screen.py`.

This candidate supersedes the single-section D-024 candidate for further development, but section mismatch, ballast effectiveness, tube model accuracy, thermal behavior, B+ margin, output-capacitor fault rating and fail-safe muting remain open. No SPICE, measurement or safety review is claimed.
