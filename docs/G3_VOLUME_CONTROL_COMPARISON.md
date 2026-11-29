# G3 Volume Control — Comparison and Preliminary Recommendation

**Revision:** 0.1  
**Status:** Engineering proposal; not approved or frozen  
**Gate:** G3 line/control/tone (preliminary analysis)  
**Date:** 2026-11-29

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
