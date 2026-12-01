# G3 Volume Control — Comparison and Preliminary Recommendation

**Revision:** 0.4  
**Status:** Engineering proposal; not approved or frozen  
**Gate:** G3 line/control/tone (preliminary analysis)  
**Date:** 2026-11-29T22:44:19+02:00 (initial Git commit)

## 1. Objective and affected requirements

Select a volume-control architecture that can satisfy:
- CTRL-001: one common stereo volume setting, with manual and remote operation.
- CTRL-002: compare motorized potentiometer and relay-switched resistor attenuator.
- PERF-009: channel balance no worse than 0.5 dB across the normal volume-control range.
- PERF-006: S/N at 2 V RMS reference output, inputs shorted, volume maximum.
- PERF-008: crosstalk no worse than −80 dB at 1 kHz.
- SYS-002: analog signal path tube-based; auxiliary semiconductor control is allowed.

This is an engineering comparison, not a requirements amendment. The final attenuation range and step size are not specified by the approved requirements.

## 2. Confirmed inputs and assumptions

### Confirmed
- Manual and remote common stereo volume are required.
- Remote volume only; remote input/source/tone selection is not required.
- The analog audio path is tube-based; semiconductor relay logic/control is permitted.
- Stereo channel tracking must remain within 0.5 dB across the normal operating range.

### Assumptions for comparison
- A useful design target is at least 60 dB of controlled attenuation plus a separate hard mute. This is a proposal, not an approved requirement.
- A 0.5 dB nominal step is preferred for fine adjustment; 1 dB is a lower-complexity alternative.
- A resistive attenuator must be designed for the actual preceding-stage source impedance and following-stage load; no impedance value is selected here.
- The audio signal remains analog and tube-amplified. The controller may use a microcontroller/logic and relays, but no semiconductor device is placed in series as an active audio gain element.

## 3. Option A — Motorized dual-gang potentiometer

### Advantages
- Continuous adjustment with familiar tactile behavior.
- Simple analog signal path and comparatively low control complexity.
- Remote control can drive the motor while the same shaft remains available for manual operation.
- Few switching transients during ordinary movement.

### Disadvantages and evidence
- Stereo tracking is the critical weakness. The ALPS RK27 catalog specification gives a maximum gang error of **2 dB over −60 dB to 0 dB**, whereas PERF-009 allows only 0.5 dB. The published worst-case specification therefore does not demonstrate compliance.
- Total resistance tolerance is typically ±20%; this does not directly set channel balance, but it affects loading and the control law.
- Wear, wiper noise, motor/mechanical coupling, end-stop calibration, remote positioning and replacement consistency require evaluation.
- A motorized pot with no guaranteed tracking specification better than 0.5 dB cannot be accepted on the basis of brand or subjective reputation. Individual measurement/matching could help, but matching over the full rotation and after ageing is a manufacturing/maintenance burden.

**Disposition:** Not recommended as the baseline unless a specific motorized part has a guaranteed channel-tracking specification within 0.5 dB over the full declared normal range, with production and ageing margin.

## 4. Option B — Relay-switched precision resistor attenuator

### Advantages
- Tracking is determined by matched resistor ratios rather than two mechanical wiper tracks.
- Attenuation law, step size, impedance and mute behavior can be defined and verified.
- Manual operation can use an encoder/rotary control; remote volume can send commands to the same controller. This meets CTRL-001 without requiring a motorized analog element.
- Auxiliary semiconductor logic and relay drivers are permitted by SYS-002.
- A manufacturer example from Benchmark describes a 256-step, 0.5 dB relay-controlled attenuator using 0.1% resistors and reports very close stereo tracking. This demonstrates feasibility of fine-step relay attenuation, not proof that a different design will meet this project's targets.

### Disadvantages and risks
- More components, control firmware/logic, relay drive power and PCB area.
- Relay contact resistance, parasitic capacitance/inductance and layout can alter the intended ratios and frequency response.
- Relay operations can create clicks or momentary level spikes, especially when several binary-weighted sections change state at once.
- Audible relay noise and finite mechanical life must be considered.
- Low-level audio contacts require an appropriate contact material and specified minimum-load suitability. NKK's contact guidance recommends gold-plated contacts for dry/low-energy circuits; the exact relay must be selected from its own datasheet, not from this general guidance.
- Control-power loss, processor reset and invalid commands must result in a defined safe attenuation/mute state.

### Candidate implementation for detailed design

Carry forward a **binary-weighted, constant-impedance relay attenuator** as the preferred candidate:
- Nominal attenuation range: 0 to at least 60 dB.
- Step size: 0.5 dB preferred; compare 1 dB for cost and relay-count reduction.
- Matched resistor networks or individually selected 0.1%/better resistors; actual tolerance and tracking must be calculated from the complete network.
- Independent but synchronously commanded left/right relay banks.
- A separate mute function used during multi-relay transitions and on startup, shutdown, reset, invalid control state and loss of control power.
- Relay contacts selected for low-level audio service and verified against the actual signal voltage/current, not just coil ratings.
- The analog signal path remains passive through the attenuator; all active audio gain and buffering remain tube-based.

The attenuator's nominal impedance and exact series/shunt or T/π network synthesis are intentionally not specified until the preceding and following tube-stage impedances are known. A network that is constant impedance in one termination condition may not remain so when connected to real tube-stage impedances.

## 5. Preliminary recommendation

**Recommend Option B, relay-switched precision resistor attenuation, as the preferred architecture for G3 development.** It is the only option of the two for which the available evidence provides a straightforward path to a guaranteed 0.5 dB stereo-tracking requirement. The ALPS RK27 published maximum gang error of 2 dB is four times the allowed error and cannot be treated as compliant.

This recommendation remains a proposal. It is not a user-approved architecture decision and does not lock the final step size, attenuation range, resistor values, impedance, relay part or control hardware.

A 0.5 dB step is the leading candidate because it gives fine manual/remote adjustment and is supported by demonstrated commercial practice. A 1 dB implementation remains a cost/complexity alternative; the project should not pay for 0.5 dB resolution unless the mechanical/control implementation and user experience justify it.

## 6. Switching, mute and fail-safe behavior

A relay attenuator must not switch arbitrary resistor combinations while the output is unmuted. The control sequence should be designed and verified as follows:

1. Assert analog mute.
2. Wait for mute contact settling and verify a suitable minimum interval.
3. Apply the new left/right relay state using a deterministic transition sequence.
4. Allow contacts and signal nodes to settle.
5. Release mute with a controlled transient profile.

This is a proposed sequence, not a final timing specification. The actual mute topology must be assessed for signal loading, contact reliability, output DC fault behavior and single-fault response. The mute must not depend solely on software; loss of control power should place the output in a safe muted state.

The final circuit must test worst-case code transitions, especially transitions that change many binary bits. Verify no excessive output impulse, pop, DC transient or temporary channel mismatch. Include relay coil suppression without allowing coil transients to couple into phono/line signal returns.

## 7. Required engineering calculations and verification

Before selecting the attenuator:
- Define the maximum signal level at the attenuator input for LINE, MM and MC paths, including overload margin.
- Define source impedance versus frequency of the preceding tube stage.
- Define the input impedance and capacitance of the following buffer/tone stage.
- Select candidate nominal attenuator impedance and calculate loading in every code.
- Calculate worst-case channel-ratio error using resistor tolerances, matching strategy, relay contact resistance and temperature coefficients.
- Calculate maximum resistor dissipation and voltage stress at maximum input signal and mute state.
- Calculate parasitic pole/zero effects and verify PERF-001 across 10 Hz–50 kHz.
- Verify PERF-006 noise contribution and PERF-008 crosstalk with real layout/return paths.
- Verify power-up, power-down, control reset, stuck relay, open relay, welded relay and loss-of-control-power behavior.

Simulation plan:
- DC/AC sweep of every attenuation state or a justified representative/worst-case set.
- Worst-case resistor tolerance analysis for left/right tracking.
- Contact-resistance sensitivity and parasitic-capacitance analysis.
- Transient analysis for all high-Hamming-distance code transitions and mute sequencing.
- Noise analysis including resistor thermal noise and preceding/following tube-stage contributions.
- Physical prototype verification remains mandatory for relay transients, contact behavior, crosstalk and audible/measurable switching artifacts.

No SPICE simulation or physical measurement has been performed for this note.

## 8. Sources

- ALPS RK27 catalog (PDF mirror of ALPS catalog data; dual-gang options and maximum gang error of 2 dB from −60 dB to 0 dB): https://hallmanlabs.com/wp-content/uploads/2020/01/ALPS-Catalog-E_S_02_03.pdf
- Benchmark Media Systems, “Relay-Controlled Volume”: https://benchmarkmedia.com/blogs/application_notes/benchmarks-256-step-relay-controlled-attenuator
- NKK Switches, electrical ratings/contact material guidance: https://www.nkkswitches.eu/engineering/electrical.html
- Douglas Self, *Small Signal Audio Design*, volume and balance controls discussion (secondary technical reference): https://user.faktiskt.io/rikkitikkitavi/SELF/Small%20Signal%20Audio%20Design%20%282010%29.pdf

**Evidence classification:** manufacturer/catalog data and published implementation examples are cited; the recommendation is engineering judgment. No prototype, simulation or measurement is claimed.


## 9. Candidate network synthesis — 50 kΩ matched T-pad binary ladder

A concrete candidate is a cascade of seven matched T attenuator sections with binary-weighted attenuation values 0.5, 1, 2, 4, 8, 16 and 32 dB. The selected combination produces 128 positions from 0 to 63.5 dB in 0.5 dB increments.

For a matched T-pad with characteristic impedance \(Z_0\) and voltage ratio \(k=10^{-A/20}\), the two equal series resistors and centre shunt resistor are:

\[
R_s=Z_0\frac{1-k}{1+k}
\qquad
R_p=\frac{2Z_0k}{1-k^2}
\]

For \(Z_0=50\,k\Omega\), the ideal values are:

| Inserted attenuation | Each series resistor \(R_s\) | Centre shunt resistor \(R_p\) |
|---:|---:|---:|
| 0.5 dB | 1.439 kΩ | 868.1 kΩ |
| 1 dB | 2.875 kΩ | 433.3 kΩ |
| 2 dB | 5.731 kΩ | 215.2 kΩ |
| 4 dB | 11.314 kΩ | 104.8 kΩ |
| 8 dB | 21.525 kΩ | 47.31 kΩ |
| 16 dB | 36.319 kΩ | 16.257 kΩ |
| 32 dB | 47.550 kΩ | 2.513 kΩ |

### Source/load termination

A matched T-pad requires 50 kΩ source and load terminations. The proposed interface is:
- A fixed 50 kΩ series resistor between the low-impedance source selector output and the first T-pad.
- A 50 kΩ termination at the input of the following tube buffer.
- The fixed resistor plus the buffer's 50 kΩ input termination creates the required 50 kΩ Thevenin source and 50 kΩ load for the T-pad cascade.
- The source selector sees approximately 100 kΩ, excluding the source's own impedance.

This means the volume control has a **fixed 6.02 dB insertion loss at its maximum setting**, plus 0–63.5 dB variable attenuation. Total connector-to-buffer attenuation is approximately 6.02–69.52 dB, before source-impedance and buffer-gain corrections. The fixed loss is intentional in this candidate and must be included in the system gain budget.

A DPDT signal relay per pad can select either the matched T section or a bypass path, isolating the unused pad branch. This gives 7 relays per channel (14 total), plus a separate fail-safe mute/disconnect function. Final contact topology and relay part must be selected from a specific low-level signal relay datasheet.

### Channel-tracking tolerance calculation

A reproducible Python tolerance calculation was run for 200,000 trials, evaluating all 128 attenuation codes:
- Seven T-pad sections per channel.
- Three resistors per pad (two series arms and one shunt resistor), plus the 50 kΩ source and 50 kΩ load termination resistors.
- All 23 resistors per channel independently varied uniformly over ±0.1%.
- Ideal relay contacts and a 50 kΩ nominal source/load termination.
- For each trial, the maximum absolute left/right gain difference across all 128 codes was recorded.
- External source output impedance, relay contact resistance/parasitics, wiring capacitance, temperature coefficients, resistor ageing, tube-buffer input impedance variation and layout leakage were omitted.

The maximum channel-tracking error across the 128 codes had this distribution:
- Median: 0.0140 dB.
- 95th percentile: 0.0268 dB.
- 99th percentile: 0.0333 dB.
- 99.9th percentile: 0.0407 dB.
- Largest value observed in 200,000 trials: 0.0527 dB.

The reproducible script is analysis/volume_control/tpad_tracking_monte_carlo.py. This is a Python resistor-tolerance calculation, not an LTspice simulation or physical measurement. It indicates that 0.1% resistors provide ample nominal tracking margin against the 0.5 dB requirement in this model. Real relay/contact and parasitic effects still require circuit analysis and prototype measurement.

### Gain-budget consequence

If this exact attenuator is used, the maximum-volume setting is not unity gain; it is approximately −6.02 dB. For the provisional 10 dB connector-to-connector line gain target:
- DIRECT mode requires approximately +22.02 dB active tube gain after the volume control, with a matched 6 dB reference pad replacing the tone network (before output-stage gain corrections).
- Tone-flat mode with approximately 6 dB passive tone-network loss requires approximately +22.02 dB active tube gain after the volume control (before output-stage gain corrections). DIRECT should use the same active gain with a matched 6 dB reference pad replacing the tone network.

This is a material dependency between G3 volume, G3 tone and G1 gain allocation. The 10 dB value remains a net gain candidate; it is not changed by this note. Exact gain must be recalculated separately for RCA and XLR once the final output-stage transfer functions are known.

## 10. Recommendation update

Carry the 50 kΩ binary T-pad ladder as a concrete implementation candidate alongside the broader relay-attenuator recommendation. It offers 0.5 dB resolution, 63.5 dB variable attenuation and a modeled resistor-tolerance tracking error far below 0.5 dB. Its fixed 6.02 dB maximum-setting loss is manageable but must be included in gain/headroom calculations. Do not approve the topology or component values until the source selector, phono buffer, tone buffer and line-stage impedances are finalized.


### External source-impedance effect

The fixed 50 kΩ series resistor and 50 kΩ ladder input make the nominal load seen by the source approximately 100 kΩ. A source with 2.2 kΩ output impedance (the IEC 61938 reference maximum) therefore adds approximately 0.19 dB of voltage loss at the volume-control input compared with an ideal zero-ohm source:

\[
20\log_{10}\left(\frac{100\,k\Omega}{100\,k\Omega+2.2\,k\Omega}\right)\approx-0.19\,dB
\]

This is a common level offset if both channels have equal source impedance; channel-to-channel source impedance mismatch must be included in the final balance analysis. The source impedance of the selected phono buffer and Bluetooth module must also be included. The 100 kΩ nominal input load satisfies IN-007's 100 kΩ preferred value, subject to the exact termination and source-selection wiring.


## 11. Preliminary maximum-volume thermal-noise check

At maximum volume, all variable T-pad sections are bypassed, leaving the fixed 50 kΩ series resistor feeding the 50 kΩ input termination of the E88CC volume buffer. With the source shorted as required by PERF-006, the output-node Thevenin resistance is:

\[
R_{th}=50\,k\Omega\parallel50\,k\Omega=25\,k\Omega
\]

At 290 K, the resistor-network noise density is:

\[
e_n=\sqrt{4kTR_{th}}\approx20.0\,nV/\sqrt{Hz}
\]

Integrated as white noise over 20 Hz–20 kHz (unweighted), this is approximately **2.83 µV RMS** at the volume-buffer input. The downstream gain from this node to the output connector is provisionally:
- RCA: 21.995 dB active line gain −6.0 dB tone loss −0.62 dB RCA output-stage correction = +15.375 dB.
- XLR: 21.995 dB active line gain −6.0 dB tone loss +0 dB net XLR output-stage correction = +15.995 dB.

The resulting contribution from the fixed volume pad alone is:

| Output | Pad noise contribution | S/N relative to 2 V RMS |
|---|---:|---:|
| RCA | 16.61 µV RMS | 101.6 dB |
| XLR differential | 17.84 µV RMS | 101.0 dB |

For PERF-006's 95 dB A-weighted requirement, the total output-noise limit at 2 V RMS is approximately 35.6 µV RMS. If the unweighted pad-noise estimates above are conservatively compared with that limit, the remaining root-sum-square budget for **all other** noise sources is approximately 31.4 µV RCA and 30.8 µV XLR. A-weighting will reduce the pad's integrated contribution relative to this unweighted estimate.

This is only the fixed volume-pad resistor noise. It excludes the source selector, E88CC buffer tube and grid network, passive tone-control resistors, ECC83S line stage, dedicated RCA/XLR output stages, power-supply ripple, heater hum, magnetic coupling, relay leakage and layout effects. It is not a complete S/N prediction or a measurement. It indicates that the fixed 6.02 dB pad is not by itself disqualifying, but the complete noise budget still needs analysis and prototype measurement.


## 12. Correction — output-referred maximum-volume noise with D-026 and E88CC buffer

The Section 11 output-referred noise values above use the superseded D-023 line-stage gain (21.995 dB) and omit the candidate E88CC buffer's less-than-unity gain. D-023 was rejected by the current architecture update. The 25 kΩ T-pad output-node thermal-noise result itself remains valid.

A new partial reassessment is recorded in `docs/G3_VOLUME_CONTROL_PARTIAL_NOISE_REASSESSMENT_REV0_1.md` with reproducible calculation `analysis/volume_control/tpad_buffer_partial_noise.py`. It uses the D-026 nominal MNA gain (+22.586 dB), a proposed −6.00 dB tone-flat loss, a proposed −0.62 dB RCA output-stage correction and an estimated E88CC buffer gain of 0.959813:
- Conditional buffer-grid-to-RCA gain: +15.6097 dB.
- T-pad resistor noise alone, 20 Hz–20 kHz: 17.064 µV RMS at the RCA connector (unweighted).
- Over the common 200 Hz–20 kHz band, T-pad noise is 16.985 µV RMS and the Blencowe average-ECC88 buffer-noise estimate is 3.979 µV RMS at the RCA connector; their RSS is 17.445 µV RMS.

The tube-noise term uses average ECC88 constants and a Koren-model candidate operating point; it is not JJ-specific measured noise. The 200 Hz–20 kHz partial result must not be presented as a complete A-weighted PERF-006 result. The tone network and RCA transfer remain candidates. No XLR output-referred number is carried forward because the active XLR feedback/output transfer remains unresolved.
