# G3 Dual 6E5 Channel-Level Indicators — Preliminary Design

**Revision:** 0.7  
**Status:** Engineering proposal; detector law and calibration not approved  
**Gate:** G3 indicators (preliminary analysis)  
**Date:** 2026-11-29T22:48:26+02:00 (initial Git commit; converted from GitHub UTC timestamp)  

## 1. Objective and affected requirements

Design one 6E5 electron-ray indicator per stereo channel, with each indicator showing that channel's audio level without materially loading or contaminating the audio path.

Affected requirements: IND-001, SYS-001/002, PERF-006/008/009, EMC-001, PSU-001/002 and SAFE-003.

## 2. Confirmed requirement and open choices

### Confirmed
- Two 6E5 vacuum-tube indicators are required.
- One indicator is dedicated to the left channel and one to the right channel.
- Each indicates its channel's signal level.

### Open design choices assigned to G3
- Signal pickoff point and behavior in RCA versus XLR output modes.
- Peak, average, RMS or quasi-peak detector law.
- Calibration reference and scale.
- Attack/release time constants.
- Brightness/dimming and warm-up behavior.
- Detector isolation, input impedance and noise coupling.
- Target/plate supply voltage and current budget for the actual selected 6E5 manufacturer/revision.

No choice in this note is an approved change to the requirements.

## 3. 6E5 data and electrical implications

The RCA 6E5 is an electron-ray tube with a triode control section and a fluorescent target. The target glows while the ray-control electrode creates a shadow; the shadow angle responds to the control-grid bias.

RCA data gives the following representative characteristics:
- Heater: 6.3 V, 0.30 A per tube.
- Plate and target supply: maximum 250 V. The 1944 RCA sheet gives 125 V minimum target voltage and 90 V maximum DC heater-cathode potential.
- Typical grid voltage for a 90° shadow: approximately 0 V.
- Typical grid voltage for a near-closed 0° shadow: approximately −6.5 V at 200 V or −8 V at 250 V, depending on manual revision.
- A 1 MΩ series triode-plate resistor is shown in typical operation.

Target current varies materially among RCA data revisions and is stated to be subject to wide variation:
- 1944 RCA sheet: approximately 0.8 mA at 125 V and 2 mA at 250 V.
- RCA RC-17 (1954): approximately 3 mA at 200 V and 4 mA at 250 V.
- Earlier RCA/Cunningham data: approximately 4.5 mA at 100, 200 and 250 V.

For preliminary power budgeting, retain 4.5 mA per tube as the conservative published typical planning value, not as a guaranteed maximum. At 250 V, two indicators therefore require approximately 9.0 mA target current plus 0.38–0.48 mA total triode-plate current, or about 9.38–9.48 mA and 2.35–2.37 W DC. The 1954 RC-17 typical values would give approximately 8.38–8.48 mA total at 250 V. The selected tube data and actual operating point must replace these estimates before transformer sizing.

The two heaters require 0.60 A at 6.3 V, or 3.78 VA nominal. The 90 V maximum heater-cathode potential from the 1944 RCA data must be checked against the actual heater reference and cathode potential.

## 4. Signal pickoff options

### A. After tone/DIRECT but before the output stages

**Advantages**
- One common detector source independent of RCA/XLR selection.
- Simple routing and no need to select between single-ended and differential output signals.
- Shows program level after the volume and tone controls.

**Disadvantages**
- Does not measure actual connector output if RCA and XLR stage gains differ.
- Does not include output-stage clipping, gain variation or output-mode relay losses.
- Calibration to a connector-level reference requires known and stable output-stage gain.

### B. After the selected output stage, before the output mute/connectors

**Advantages**
- Tracks the signal actually delivered by the selected output stage.
- Captures RCA/XLR stage gain differences and output-stage clipping/overload.
- Calibration can be referenced to connector voltage.

**Disadvantages**
- RCA sense is single-ended; XLR sense must be differential between pins 2 and 3.
- Requires a sense selector tied to output-mode selection.
- Detector wiring is closer to output-stage switching and must not compromise balance, crosstalk or stability.
- Must ensure that detector loading does not alter output impedance or phase balance.

### Preliminary recommendation

Carry **Option B, post-selected-output-stage and post-mute sensing**, as the preferred candidate. It gives the most meaningful indication of the signal actually delivered to the output connector. The sense selector must follow the RCA/XLR mode relay and select:
- RCA: signal relative to the defined RCA signal return;
- XLR: differential voltage between pins 2 and 3.

Use a high-impedance buffer/detector input so the indicator circuit does not become a significant output load. Because the output mute disconnects the signal delivered to the connector, place the detector sense point after the mute relay and before the output connector. When the mute is open, the indicator should decay toward zero. Verify that the high-impedance detector does not create an unintended signal path around the mute.

## 5. Detector architecture

### Leading candidate: high-impedance buffer plus precision full-wave envelope detector

For each channel:
1. High-impedance, low-capacitance sense input.
2. Select RCA single-ended or XLR differential signal according to the output-mode relay.
3. Auxiliary semiconductor precision rectifier / envelope detector.
4. Adjustable scale and attack/release network.
5. Negative DC control voltage applied to the 6E5 triode grid through a high-value protective resistor.
6. Independent calibration trim for each 6E5.

The detector is an auxiliary measurement/control function, not an active audio-path stage. Semiconductors are permitted for auxiliary functions under SYS-002. The detector must not feed back into or load the main audio path.

A simple diode detector is not the preferred baseline because diode forward voltage and temperature variation can create substantial low-level error. A precision rectifier or a carefully characterized low-barrier detector is more suitable, but its offset/noise and recovery behavior must be measured.

## 6. Display law and ballistics

The 6E5 is fundamentally a DC-controlled visual indicator. It does not directly measure RMS or peak audio voltage. A rectifier and smoothing network determine what the eye displays.

Candidate laws:
- **Peak/envelope:** fast attack and slower release; visually emphasizes transients.
- **Average responding:** smoother indication of sustained program level; less sensitive to brief peaks.
- **RMS-like:** requires a suitable detector/averaging function and calibration; more complex than a simple envelope detector.

For initial prototype work, compare a quasi-peak envelope with approximately 10 ms attack and 300 ms release against a slower average response. These are exploratory values only, not an approved meter standard. The final response should be selected from a measured demonstration with music and test signals.

The 6E5's approximate control range is 0 to −6.5…−8 V depending on target voltage and tube revision. The grid voltage-to-shadow-angle relationship is nonlinear and tube-dependent. Therefore:
- Do not assume linear voltage-to-angle mapping.
- Calibrate each tube individually.
- Define a connector-level reference voltage for a chosen shadow position.
- Record tube type, target voltage, calibration trim and detector time constants.
- Verify that no detector condition drives the 6E5 grid positive; include a protective series resistor and clamp/limiting behavior appropriate to the final design.

## 7. Calibration proposal

A useful calibration scheme should define:
- A reference sine frequency (1 kHz).
- A differential XLR reference or RCA reference at the output connector.
- A selected RMS output voltage associated with a chosen shadow angle.
- A full-scale/near-closed point associated with a higher output voltage.
- Separate left/right trim so tube sensitivity variation does not create apparent channel imbalance.

Because the 6E5 control characteristic is nonlinear, calibration should be performed by recording actual shadow angle versus applied detector DC voltage and connector RMS level. A single trim point may not make two tubes track across the entire range; if visual matching is required, use a second shape/range adjustment or matched tubes, and verify after warm-up.

No numeric calibration point is approved in this note.

## 8. Power, isolation and EMC

- Budget two 6.3 V / 0.30 A heaters (0.60 A total).
- Budget target current using the selected 6E5 revision; use 4.5 mA per tube as the initial conservative typical estimate until selected data is confirmed.
- The target/plate supply must remain within the selected tube's voltage ratings. A 200 V candidate operating point reduces target current versus the 250 V case in the 1954 RCA table, but it also reduces the grid control span to approximately 6.5 V. It is not selected.
- Use individual decoupling for each indicator's target/plate feed so target-current modulation cannot couple between channels.
- Keep the detector low-voltage supply and returns segregated from phono and line audio grounds.
- Keep 6E5 grid wiring short and away from heater, relay and B+ wiring.
- The detector input must have sufficiently high impedance and low capacitance; verify its loading at the output connector and ensure it does not degrade PERF-007 or PERF-008.
- The 6E5 bulb can become hot; chassis ventilation and physical clearance must be reviewed.
- Heater-cathode potential must remain within the actual tube's limit. The 1944 RCA sheet lists 90 V maximum DC H-K potential.
- The high-voltage target supply remains hazardous and must be designed, discharged and verified under the project's safety rules.

## 9. Required calculations and verification

1. Select the actual 6E5 manufacturer/revision and verify heater, target, plate, target-current and H-K limits.
2. Calculate target supply current, plate resistor dissipation and total B+ load over component/tube tolerances.
3. Calculate detector input loading, common-mode range, differential range, rectifier offset, grid resistor current and limiting.
4. Calculate detector attack/release response and frequency-dependent sensitivity for the selected envelope law.
5. Simulate detector response to sine bursts, music-like envelopes, silence, DC offset, clipping and overload.
6. Check output-stage loading, XLR symmetry, common-mode and crosstalk with the detector connected.
7. Measure shadow-angle calibration, repeatability, warm-up drift, channel matching, attack/release and low-level sensitivity on a prototype.
8. Test startup/shutdown, loss of detector supply, open/shorted detector input, stuck sense relay and target-supply fault behavior.

No SPICE simulation or physical measurement has been performed for this note.

## 10. Preliminary recommendation

Proceed with:
- post-selected-output-stage sensing;
- a high-impedance buffered precision full-wave detector for each channel;
- adjustable negative grid-control voltage and independent calibration;
- a separately filtered indicator target/plate supply with individual channel decoupling;
- an initial quasi-peak response for evaluation, with slower average response as a comparison.

Do not freeze the detector law, attack/release, calibration voltage, target supply voltage or dimming method until a prototype demonstrates stable and visually useful behavior. No user requirement is added or changed.

## 11. Sources

- RCA 6E5 data sheet, 15 December 1944: https://rtellason.com/tubedata/6E5.PDF
- RCA Receiving Tube Manual RC-17 (1954), 6E5 typical operation: https://www.scribd.com/document/1036578977/RCA-Receiving-Tube-Manual-RC-17-1954
- RCA/Cunningham 6E5 data extract and application information: https://www.r-type.org/pdfs/6e5.pdf
- RCA 6E5 application description: https://www.r-type.org/articles/art-242.htm
- Tung-Sol 0D3/VR150 cold-cathode regulator datasheet (1944): https://patric-sokoll.de/Roehrenmuseum/Datenbank/PDF/Datenblatt%200D3%20Tung-Sol.pdf
- 0D3 pin interlock and 5–40 mA operating range reference: https://www.r-type.org/exhib/aaa0450.htm

**Evidence classification:** Tube ratings/typical data are sourced from RCA documents, with revision differences explicitly identified. Detector architecture and timing values are proposals. No circuit simulation, prototype, measurement or safety review is claimed.


## 12. Candidate regulated 6E5 target supply — 0D3 / VR150

A 0D3 / VR150 cold-cathode gas regulator is a candidate for a stable target/plate supply to the two 6E5s:
- Nominal regulated voltage: 150 V.
- Operating current: 5–40 mA.
- Minimum DC anode supply voltage to ensure starting: 185 V; approximate starting voltage 160 V.
- Tung-Sol nominal operating voltage: 150 V; 4 V regulation over 5–40 mA (2 V over 5–30 mA). The published absolute voltage tolerance and load regulation are separate specifications.

A 150 V target rail is within the RCA 6E5's 125–250 V target range. The 1944 RCA data indicates a grid-control span of approximately 0 to −4 V at 125 V and 0 to −7.5 V at 250 V; at 150 V the actual required detector range must be calibrated from the tube characteristic rather than linearly interpolated.

### Updated series-resistor sizing candidate

Use the following planning envelope pending selection of the exact 6E5 revision and confirmation of its target/plate current at 150 V:
- Upstream B+: 240–350 V.
- 0D3 output-voltage envelope: 144.5–155.5 V (150 V nominal, ±5.5 V absolute tolerance used for screening).
- Total two-indicator load: 1.8–9.5 mA. The 9.5 mA endpoint is a conservative planning value assembled from published RCA typical examples, not a guaranteed maximum.
- 0D3 continuous current: 5–40 mA.

A candidate series string is **2 × 2.61 kΩ, 1%, 10 W**, giving 5.22 kΩ total. The resistor string is not a final component selection; working-voltage rating, thermal derating, spacing and ventilation must be verified.

Worst-case current checks:

- Minimum regulator current: B+ 240 V, regulator output 155.5 V, indicator load 9.5 mA:
  `I_branch = (240 − 155.5) / 5.22 kΩ = 16.19 mA`.
  `I_0D3 = 16.19 − 9.5 = 6.69 mA`, above the 5 mA minimum.
- Maximum regulator current with the assumed minimum indicator load: B+ 350 V, regulator output 144.5 V, indicator load 1.8 mA:
  `I_branch = (350 − 144.5) / 5.22 kΩ = 39.37 mA`.
  `I_0D3 = 39.37 − 1.8 = 37.57 mA`, below the 40 mA maximum.
- With the indicator load disconnected, the regulator current would be 39.37 mA, still below 40 mA for the nominal 5.22 kΩ string. The 1% minimum-resistance case must also be checked in the detailed fault analysis.
- Maximum total series-string dissipation: `(350 − 144.5)^2 / 5.22 kΩ = 8.09 W`, approximately 4.05 W per resistor.
- At the low-B+ endpoint, total string dissipation is approximately 1.37 W.

The branch current is 16.19–39.37 mA and includes both 6E5 load current and 0D3 current. It must not be added on top of the existing 6E5 load when calculating the total B+ budget; replace the unregulated indicator-load allowance with this branch current.

### Interaction with the revised preamplifier B+ budget

The broad G1 candidate tube-complement estimate is **119.8–159.9 mA**, including the unregulated 6E5 planning load, when the volume buffer is allowed to draw 8–12 mA per channel. Replacing the 9.38–9.48 mA indicator allowance with the 16.19–39.37 mA regulated branch gives approximately **126.6–189.8 mA** for that broad range. A separate proposed E88CC volume-buffer point at 12.007 mA per channel raises the base estimate to **127.8–159.9 mA**; with the same regulated indicator branch the corresponding screening total is approximately **134.5–189.9 mA**. These are DC load-current estimates only, not transformer VA, rectifier RMS current or a completed power budget. The earlier 139–179 mA / 146–209 mA figures in this section were based on a superseded system load estimate and are withdrawn.

The 0D3 current must be recalculated from the actual 6E5 load at 150 V, including tube variation. The 185 V minimum starting-supply condition, cold start at low mains, startup loading, regulator current at all tolerances, output overvoltage, open/short faults and resistor-string failure modes require review. The 0D3 gas-discharge noise also requires local decoupling and a physical noise-coupling check.

### Reliability limitation

If the 0D3 fails open or is removed, the target rail may rise toward the upstream B+ and exceed the 6E5's 250 V maximum. The regulator's base interlock feature may interrupt the circuit when the tube is removed, but it does not prove protection against every internal failure. Add a separately analyzed overvoltage clamp/disconnect or ensure the upstream B+ cannot exceed the 6E5 limit under any single fault.

**Preliminary recommendation:** retain the 0D3/VR150 as the preferred target-rail regulator candidate, with a 5.22 kΩ series string as the next calculation candidate. Do not select it until the main B+ envelope, exact 6E5 load at 150 V and single-fault protection are defined.


## 13. Concrete detector scaling proposal

The leading detector remains a buffered precision full-wave envelope detector. A first prototype can be scaled to the connector-level output rather than to an internal tube-stage node.

### Input and scaling

- Sense after the output mute relay and before the output connector.
- RCA mode: single-ended input from RCA signal to signal reference.
- XLR mode: differential input between pins 2 and 3, using a matched resistor network; do not sense only one XLR leg.
- Target detector input impedance: at least 1 MΩ, with low input capacitance.
- Provisional full-scale reference: 5.00 V RMS at the output connector.
- A 1:10 input divider gives 0.500 V RMS at the rectifier for 5.00 V RMS connector output.
- The average of a full-wave-rectified sine is \(0.9003\times V_{RMS}\); therefore the rectifier average is approximately 0.450 V at full scale.
- An adjustable gain of approximately 10 then provides about 4.5 V DC for the 6E5 grid-control stage.

This is a scale calculation, not a final op-amp circuit. The exact divider must account for the difference amplifier's input network, source impedance, output-stage impedance and common-mode range. The XLR divider resistors should be ratio-matched to preserve leg symmetry and avoid degrading the balanced output.

### Envelope response

Carry a quasi-peak envelope as the first prototype candidate:
- Attack time constant: approximately 10 ms.
- Release time constant: approximately 300 ms.
- Example RC values: 10 µF with a 1 kΩ charge path and 30 kΩ discharge path.

These are initial visual-response values, not a VU or broadcast peak-meter standard. Compare them with a slower average detector using speech, music, sine bursts and low-frequency signals. The final time constants should be chosen from a physical visual evaluation.

### Calibration

- Provisional full-scale mapping: 5.00 V RMS connector level to the 6E5's calibrated full-closure grid voltage.
- The exact grid voltage at 150 V target supply is not assumed; record shadow angle versus applied grid voltage for each tube after warm-up.
- Provide independent channel gain/zero trims.
- Verify that the detector never drives the 6E5 control grid positive and that open/shorted detector inputs fail to a non-damaging indication.
- Verify that the 1 MΩ detector load does not measurably degrade output impedance, crosstalk or XLR balance.

The 5 V RMS full-scale reference is a proposal to align the indicators with PERF-005's connector-level output capability. It does not create a new performance requirement or imply that the 6E5 is a calibrated measurement instrument.


**Revision 0.6 correction (2026-11-30T01:03:35+02:00; Git commit timestamp):** Reconciled the optional 0D3 branch against the current G1 candidate tube-complement budget (119.8–159.9 mA base). The current regulated-branch screening total is 126.6–189.8 mA after replacing, not adding to, the unregulated 6E5 allowance. Superseded 139–179 mA / 146–209 mA system-current figures are withdrawn. The regulator remains optional and unapproved.


**Revision 0.7 clarification (2026-11-30T01:07:44+02:00; Git commit timestamp):** Added the separate system-current case when the proposed E88CC volume buffer is fixed at 12.007 mA per channel. The previously documented 126.6–189.8 mA regulated-indicator range remains valid only for the broader 8–12 mA/channel volume-buffer assumption; the 12.007 mA/channel candidate gives 134.5–189.9 mA. Neither regulator nor volume-buffer operating point is approved.
