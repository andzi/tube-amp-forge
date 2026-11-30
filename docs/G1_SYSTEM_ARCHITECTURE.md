# G1 System Architecture — Preliminary Engineering Baseline

**Revision:** 0.35  
**Date:** 2026-11-30T21:05:00+02:00 (revision 0.35)  
**Status:** Engineering proposal for review; G1 OPEN  
**Authority:** User-approved requirements baseline `docs/FINAL_REQUIREMENTS.md` revision 0.4 (approval recorded as D-021; current status copy is revision 0.5)  
**Purpose:** Develop the system-level signal, control and power architecture, with candidate tube functions and operating points where useful, without freezing unapproved component choices or safety-critical construction parameters.

> This document is a preliminary architecture proposal, not an approved circuit design. The functional routing and recommendations below are engineering proposals unless explicitly identified as requirements. Analytical work now includes source/gain cases, preliminary MM phono and line-stage operating points, candidate heater/B+ envelopes, 6E5 load reconciliation and an initial model-provenance set. No SPICE simulation, physical measurement or qualified safety review is claimed.

## 1. Objective and applicable requirements

Develop a coherent two-channel architecture capable of meeting the approved functional and line-stage performance requirements while preserving later-gate design freedom.

Primary requirements:
- SYS-001/002: stereo; primarily tube analog audio path; auxiliary semiconductors permitted.
- IN-001…IN-007: two stereo RCA LINE inputs, MM, MC, separately selectable Bluetooth, manual relay source selection, LINE input impedance at least 47 kΩ (100 kΩ preferred), no XLR inputs.
- CTRL-001…CTRL-003: common manual/remote stereo volume (remote volume only); passive bass/treble with physical DIRECT bypass.
- IND-001: two 6E5 indicators, one per channel.
- OUT-001…OUT-010: stereo RCA and true-balanced XLR outputs, selectable operation, tube-only active audio output stages, power-amplifier compatibility, and the other output constraints in the approved baseline.
- PERF-001…PERF-015: approved line-stage performance and measurement definitions.
- PH-001…PH-005, PSU-001/002, SAFE-001…SAFE-004, EMC-001, SIM-001, DATA-001: phono, power, safety, EMC and traceability requirements.

## 2. Proposed signal architecture

### 2.1 Functional signal flow

```text
RCA LINE 1 L/R ──────────────────────────────┐
RCA LINE 2 L/R ──────────────────────────────┤
MM INPUT ──> MM RIAA / GAIN ─────────────────┤
MC INPUT ──> MC FRONT END ─> RIAA / GAIN ───┤
                                             ├─> MANUAL RELAY SOURCE SELECT
BLUETOOTH RECEIVER ─> ANALOG LINE OUTPUT ────┘
                                                        │
                                                        v
                                           COMMON STEREO VOLUME
                                           (manual + remote)
                                           [50 kΩ T-pad candidate]
                                                        │
                                                        v
                                           TUBE VOLUME BUFFER
                                           (50 kΩ termination)
                                                        │
                                                        v
                                           PASSIVE TONE NETWORK
                                           + PHYSICAL DIRECT BYPASS
                                                        │
                                                        v
                                           TUBE LINE GAIN / RECOVERY
                                           (matched reference pad in DIRECT)
                                                        │
                                  ┌─────────────────────┴────────────────────┐
                                  │ OUTPUT-MODE RELAY (break-before-make)     │
                                  └─────────────────────┬────────────────────┘
                                                        │
                                   ┌────────────────────┴───────────────────┐
                                   │                                        │
                                   v                                        v
                         RCA ECC99 PARALLEL-SECTION STAGE           ACTIVE ECC88 DIFFERENTIAL XLR
                         (single-ended tube)                       (two driven tube legs)
                                   │                                        │
                                   └────────────────────┬───────────────────┘
                                                        │
                                           OUTPUT MUTE / FAULT CONTROL
                                                        │
                                         RCA L/R OR XLR L/R CONNECTORS
                                         (only selected output connected)

     POST-MUTE OUTPUT SENSE ─> L/R DETECTORS ─> 6E5 L/R
     (RCA single-ended / XLR differential, high impedance)
     (isolated so indicators cannot materially load the audio path)
```

This routing is a proposed functional architecture. It deliberately keeps the MM/MC gain and RIAA functions ahead of the common line-level source selector, and keeps the Bluetooth receiver's analog output at line level. If the eventual MC implementation uses a step-up transformer, its secondary will feed the selected RIAA/gain arrangement; if it uses active MC gain, the active front end and RIAA network will be designed as a matched subsystem at G2.

### 2.2 Routing recommendations and rationale

1. **Dedicated phono front ends before source selection.** MM and MC require different loading/noise/gain treatment. Their outputs should be brought to compatible line-level interfaces before joining the line selector. The MC-to-MM/SUT arrangement remains an option, not a selection.
2. **One common stereo volume control after source selection.** The leading implementation candidate is a 50 kΩ matched T-pad relay ladder with manual encoder and remote control. It provides 0.5 dB steps and a modeled resistor-tolerance tracking error well below 0.5 dB. Its fixed 6.02 dB maximum-setting loss and 50 kΩ output termination are part of the gain/interface budget; the ladder remains a proposal.
3. **A tube buffer after the volume control.** The T-pad ladder is designed around a 50 kΩ source and load termination. A tube buffer with a 50 kΩ input termination isolates the ladder and provides a low-impedance drive for the passive tone network. The exact tube and operating point remain open.
4. **Passive tone network after the buffer, with physical DIRECT bypass.** DIRECT must remove the tone network from the signal path, not merely set its controls to nominal flat. The DIRECT path should bypass the tone network and insert a matched 6 dB reference pad in its place, keeping downstream tube gain fixed; mute sequencing is required. If impedance matching cannot be maintained, relay-switched tube gain is the fallback.
5. **The line/tone recovery block now has a preferred replacement candidate under D-026.** It uses two cascaded ECC83S common-cathode gain stages and an ECC83S cathode follower, all enclosed by global negative feedback from the AC-coupled output to the first-stage cathode. Candidate values are 250 V, 68 kΩ / 2.26 kΩ for each gain stage, 40.2 kΩ follower cathode resistor with +80 V grid reference, and 30.0 kΩ / 22 µF global feedback, with 22 pF local Miller compensation across the second-stage grid and plate. The quasi-static model predicts +22.644 dB ideal-source active gain and 0.002390% / 0.012093% H2–H10 THD at 1.073 V / 5.365 V RMS internal output. The 22 pF stage-2 grid-to-plate compensation MNA gives +22.586 dB nominal / +22.517 dB stress gain, 85.80° / 72.29° phase margin and 29.24 / 22.26 dB gain margin; predicted line-stage response is 0 to −0.368 dB nominal / 0 to −0.155 dB stress from 10 Hz to 50 kHz. These are engineering-selected candidate values, not a frozen circuit or compliance result; full AC, stability, tube-curve, tolerance and system-level verification remain open.
6. **Select the output mode before the output stages.** A break-before-make relay routes the common signal to either the dedicated RCA stage or the XLR stage. This avoids having the unselected output stage continuously loading the common signal node. Verify mute timing and relay sequencing before adopting a circuit.
7. **Coordinate output-stage gain with the common line block.** D-025 carries a parallel-section ECC99 RCA cathode follower with a calculated large-signal transfer near −0.612 dB at 10 kΩ. D-022 carries the active ECC88 differential XLR stage as the leading candidate; its preliminary open-loop gain is approximately +27.65 dB, so a properly designed differential feedback network must set the closed-loop gain near unity while meeting the conservative ≤60 Ω per-leg / ≤120 Ω differential target. Do not substitute the LL1970 tertiary-feedback gain assumptions for this active topology. The exact feedback network, gain, stability and mode-specific correction remain open.
8. **Keep the RCA and XLR stages distinct as the starting architecture.** This respects OUT-004/D-003 while retaining the required comparison against shared-stage derivation. The XLR implementation must provide two equal-and-opposite driven legs or a suitable transformer secondary; impedance-balanced wiring is not acceptable.
8. **Place the output mute after the output stages, close to the output connectors.** The mute must default to a safe state on loss of control power; contact arrangement, DC detection thresholds, fault response and failure modes remain to be designed under G4/G6.
10. **Sense each 6E5 after the selected output stage.** The preferred detector pickoff is post-output-stage and before the output mute/connectors, selected as RCA single-ended or XLR differential according to output mode. This makes the indication track actual connector-level signal. Use a high-impedance isolated detector; exact detector law, calibration, attack/release and dimming remain open G3 work.

This revised ordering is still a proposal. It adds a tube volume buffer to terminate the relay ladder and drive the passive tone network. The physical DIRECT function and common stereo volume requirement remain mandatory.

## 3. Preliminary interface schedule

| Interface | Baseline / design treatment | Status and next action |
|---|---|---|
| LINE 1, LINE 2 | Stereo RCA; input impedance ≥47 kΩ, 100 kΩ preferred | Approved. Design for the requirement and verify over the eventual specified band. |
| MM input | Dedicated phono input; RIAA 3180/318/75 µs; 47 kΩ // proposed 100 pF at preamp connector | 47 kΩ and RIAA are baseline; 100 pF remains proposed. E88CC input-gain candidate estimates about 50 pF Miller capacitance; wiring/socket must fit within the 100 pF connector budget. Cable/tonearm capacitance is additional. |
| MC input | Dedicated phono input; candidate selectable 40–500 Ω, ~100 Ω candidate | Proposal only. Define cartridge source impedance/output envelope and approve loading in G2. |
| Bluetooth | Receiver module with analog stereo line-level output into source selector | Functional requirement approved; module output level, output impedance, codec, grounding and isolation to be specified at G1/G2. |
| Volume interface | One common stereo attenuator, manual and remote | Requirement approved; implementation open. Establish attenuation law, range, channel tracking and mute behavior at G3. |
| Tone interface | Passive bass/treble network; physical DIRECT bypass | Requirement approved; insertion loss and control range to be calculated at G3. |
| RCA output | Stereo unbalanced; PERF-007 ≤150 Ω from 20 Hz–20 kHz | Approved target. 10 kΩ is a specified performance-test load; minimum real-world operating load still needs explicit interface definition. |
| XLR output | Stereo true-balanced; pins 2–3 differential; ≥5 V RMS max target at 1 kHz/10 kΩ/≤0.1% THD | Approved function and test definition. Per-leg voltage, phase symmetry, common mode, CMRR and output impedances require G4 definition. |
| Line-to-output-stage input | D-026 ECC83S global-feedback stage drives the selected D-025 RCA or D-022 XLR stage | 100 kΩ calculation load; 1 MΩ nominal / ≥100 kΩ minimum remains an interface proposal only. The D-026 line-stage output impedance and actual balanced/single-ended input admittances require AC verification. |
| Power-amplifier load | Tube or solid-state power amplifiers | Functional intent approved; no universal input impedance/capacitance/cable envelope supplied. Design and verify at 10 kΩ test load plus separately justified representative loads. |
| 6E5 indicators | One per channel; signal level indication | Feature approved. Signal reference, calibration, ballistics, detector loading and supply remain G3. |

**Important distinction:** The 10 kΩ load in PERF-001…PERF-005 is a mandatory stated performance condition. It is not, by itself, an explicit declaration that 10 kΩ is the minimum permissible operating load for every real power amplifier. The architecture should be evaluated at 10 kΩ, but the compatibility envelope must also consider actual power-amplifier input resistance, capacitance and cable capacitance. No cable length or capacitance is assumed here.

## 4. Gain budget — system-level constraints

### 4.1 Approved constraints

- Line-stage gain must be selected within 6–12 dB (PERF-011).
- 2 V RMS is the S/N reference output level, not a mandatory nominal input or fixed operating output (PERF-012).
- Maximum output is at least 5 V RMS at 1 kHz into 10 kΩ at no more than 0.1% THD (PERF-005).
- Frequency response and THD acceptance levels are specified at 1 V RMS output into 10 kΩ (PERF-001…PERF-004).
- Exact source output ranges and power-amplifier sensitivities are not specified in the approved baseline.

### 4.2 Source and amplifier interface evidence

The approved input/output requirements remain controlling. Manufacturer and standards evidence is used here to build representative design cases, not to redefine the requirements:

- IEC 61938:2018's consumer audio-only interface table lists 0.5 V rated output, 2 V maximum output, a 22 kΩ rated load and source impedance no greater than 2.2 kΩ. This is a general interoperability reference, not a guarantee that every modern DAC is limited to 2 V. A publicly listed Audiolab 3000CD DAC specifies 2.1 V RMS RCA output at 0 dBFS. These support using 0.5 V and approximately 2.0–2.1 V as useful low/high line-source scenarios; they do not establish the entire source population. [IEC 61938:2018 catalog extract](https://www.iteh.fr/catalog/standards/iec/01bb6b1a-5eb4-45e2-8567-2610c5bd1e75/iec-61938-2018); [Audiolab 3000CD specifications](https://www.audiolab.co.uk/collections/cdt/products/3000cd).
- Real amplifier inputs span materially different loads and sensitivities. Rotel RB-1552MKII specifies 12 kΩ unbalanced / 100 kΩ balanced and sensitivities 1.5 V / 2.5 V, respectively. McIntosh MXA60 specifies 20 kΩ unbalanced / balanced and sensitivities 0.3 V / 0.6 V. McIntosh MA/MAC6700 specifies 20 kΩ high-level input and 10 kΩ power-amp input, with 0.25 V unbalanced / 0.5 V balanced high-level sensitivity and 1.4 V power-amp-in sensitivity. These are representative examples, not universal limits. [Rotel RB-1552MKII official specification](https://rotel.com/sites/default/files/product/infosheets/RB-1552MKII_Specification-English.pdf); [McIntosh MXA60 owner's manual](https://www.mcintoshlabs.com/-/media/Files/mcintoshlabs/DocumentMaster/us/mxa60om01.pdf); [McIntosh MA/MAC6700 owner's manual](https://www.mcintoshlabs.com/-/media/Files/mcintoshlabs/DocumentMaster/us/Legacy/ma6700om01.pdf).

**Initial load-envelope recommendation (proposal, not yet approved):** design and verify both output modes into 10 kΩ as the minimum resistive design load, with additional checks at 12 kΩ, 20 kΩ, 47 kΩ and 100 kΩ. The 10 kΩ point is already the approved performance-test load and is at or below the cited amplifier input examples. For XLR, specify the 10 kΩ load differentially between pins 2 and 3; per-leg/common-mode loading and output impedance must be separately defined at G4. Add capacitive-load cases only after selecting realistic cable lengths and capacitance data; do not invent a cable capacitance limit.

### 4.3 Gain arithmetic

Voltage gain is Av = 10^(GdB/20).

At the approved gain limits:
- 6 dB: Av = 1.995 (approximately 2.00).
- 12 dB: Av = 3.981 (approximately 3.98).

Historical output-level arithmetic for the rejected ECC83S line-stage candidate only (D-023); these values are not current-system predictions:

| LINE input | RCA output (+9.36 dB) | XLR output (+9.98 dB) |
|---:|---:|---:|
| 0.50 V RMS | 1.47 V RMS | 1.58 V RMS |
| 2.00 V RMS | 5.88 V RMS | 6.32 V RMS |
| 2.10 V RMS | 6.17 V RMS | 6.64 V RMS |

These are ideal voltage-gain calculations. They exclude tone-network insertion loss, attenuator loss, source-impedance interaction, output loading and clipping/headroom limits.

The gain required to produce 5.00 V RMS from 2.00 V RMS is:
GdB = 20 × log10(5.00 / 2.00) = 7.96 dB.

Thus, if a source can deliver 2.00 V RMS and the selected line path has no net insertion loss at the relevant setting, a gain of at least 7.96 dB is required to reach 5.00 V RMS. This is a conditional calculation, not a selected gain. A passive tone network may introduce insertion loss; the actual line-stage gain definition and measurement point must account for it.

### 4.4 System gain model

For each source, the maximum-volume output can be represented as:

Vout = Vsource × Aphono × Aselector × Avolume × Atone × Aoutput

For LINE and Bluetooth sources, Aphono = 1. For MM/MC, the phono gain and RIAA network are included in Aphono. The current 50 kΩ T-pad candidate has approximately 6.02 dB insertion loss even at maximum volume; this remains a proposal. Atone includes tone-network insertion loss or the matched DIRECT reference-pad loss. Aoutput includes the selected RCA/XLR stage and any XLR mode-specific gain pad.

Representative line-source levels, MM/MC cartridge outputs, amplifier sensitivity examples and candidate phono gain budgets are documented. The MM candidate gives 41.35 dB net phono gain at 1 kHz for the 2M Red reference. The low-impedance RIAA network, passive tone insertion loss, volume attenuation, line-stage operating point and output-stage gain corrections now have preliminary analytical candidates; they still require integrated LTspice and measured verification.

### 4.5 Recommendation

**Engineering recommendation (proposal): target 10.0 dB connector-to-connector line gain** in both RCA and XLR modes, subject to final loaded analysis and output-stage gain matching. This is within the approved 6–12 dB range and provides useful margin in the representative higher-level LINE-source cases without choosing the maximum permitted gain.

The required gain to produce 5.00 V RMS from 2.00 V RMS is 7.96 dB; from 2.10 V RMS it is 7.54 dB. A 10.0 dB net gain gives 6.32 V RMS from 2.00 V RMS and 6.64 V RMS from 2.10 V RMS, corresponding to 2.04 dB and 2.46 dB above 5.00 V. It gives 1.58 V RMS from a 0.50 V source; even 12 dB gives only 1.99 V, so the 0.50 V case will not drive every high-sensitivity power amplifier to rated output. That is a compatibility/use-range limitation, not a change to PERF-005.

**Conditional active-gain allocation:** the D-026 candidate provides +22.644 dB at 1 kHz into 100 kΩ. With the provisional 6.02 dB T-pad loss, 6.00 dB tone-flat / matched DIRECT loss and D-025 RCA transfer of −0.612 dB, the calculated net is **+10.012 dB RCA**. For XLR mode matching, carry **−0.612 dB** as the D-022 closed-loop differential-stage transfer target. These are conditional calculations, not measured performance; tone-network flat loss, DIRECT matching and the XLR feedback network remain unverified.

The 10 dB recommendation is an engineering target for the next design iteration, not approval of a circuit or a change to PERF-011. The replacement line stage must preserve adequate internal headroom for maximum source level and tone boost, and the RCA/XLR output stages must independently meet their connector-level distortion and output requirements.

## 5. Preliminary power-domain architecture

### 5.1 Functional domains

| Domain | Loads / functions | Preliminary treatment |
|---|---|---|
| Mains primary | Inlet, switch, fuse, transformer primary, protective-earth bond | Physically segregated; protection and single-fault design under G6 with qualified review. |
| Dedicated preamplifier B+ supply | Independent preamplifier transformer/rectifier supply; not shared with a power amplifier | User-directed separate supply architecture. Exact transformer/secondary/rectifier/filter remains G5; no ratings selected. |
| PHONO B+ branch | E88CC MM input gain/RIAA follower and ECC83S post-RIAA gain/output follower; MC SUT or active front end | Separate filtered branch required by PH-005. Whether it uses the preamp's common tube rectifier with dedicated filtering or its own rectifier/transformer remains a G2/G5 comparison; the overall preamp supply itself is separate from any power-amplifier supply. |
| LINE / output B+ branches | D-026 ECC83S global-feedback line stage and D-025 ECC99 RCA stage on provisional 250 V; D-022 active ECC88 differential XLR stage on provisional 180 V | Separate filtering/decoupling from phono. D-026 is a candidate, not a frozen circuit; D-022/D-025 output circuits and all rail voltages remain provisional. |
| Heater supply | All audio tubes, rectifier heater, two 6E5 indicators | AC/DC, winding arrangement, current, reference/elevation and heater-to-cathode limits remain open. Budget every heater from exact datasheets after tube candidates are shortlisted. |
| Low-voltage control | Relay coils, remote receiver, logic, mute/fault detection | Separate regulated/filtered domain; avoid sharing noisy return paths with phono. Voltage and current depend on chosen relays/control hardware. |
| Bluetooth/digital | RF receiver, codec and digital circuitry | Separate filtered supply and physical/RF segregation from phono and high-impedance analog nodes. |
| Indicator auxiliary | 6E5 target/grid drive, detector and any dimming/control | Determine actual tube electrode supply and detector method from selected 6E5 datasheet and circuit; isolate detector from audio. Do not assume its current is negligible. |

### 5.2 Power budget method

A preliminary total B+ current envelope can now be estimated from the candidate tube complement and operating points, but it is not a final rail-by-rail design or transformer rating. The two user-required 6E5 indicators create a known heater load; their target-current figures vary materially between RCA data-sheet/manual revisions and must not be treated as one universal value.

The heater rating is consistently 6.3 V at 0.30 A per tube: two indicators therefore require **0.60 A at 6.3 V**, or **3.78 VA** nominal heater load. Published RCA target-current examples differ:
- The RCA 6E5 sheet dated 15 December 1944 gives approximately 0.8 mA at 125 V and 2 mA at 250 V; it also lists 250 V maximum target voltage, 125 V minimum target voltage and 90 V maximum DC heater-cathode potential. [RCA 6E5 sheet, 1944](https://rtellason.com/tubedata/6E5.PDF).
- The RCA Receiving Tube Manual RC-17 (1954) gives typical target current of 3 mA at 200 V and 4 mA at 250 V, with typical triode plate current of 0.19 mA and 0.24 mA respectively. [RCA RC-17 6E5 data](https://www.scribd.com/document/1036578977/RCA-Receiving-Tube-Manual-RC-17-1954).
- An earlier RCA/Cunningham data extract gives approximately 4.5 mA target current at 100 V, 200 V and 250 V, with triode plate current 0.19–0.24 mA. The RCA application text notes that target current is subject to wide variation. [RCA/Cunningham 6E5 data extract](https://www.r-type.org/pdfs/6e5.pdf).

**Conservative preliminary two-indicator planning case (not a guaranteed maximum):**
- Heater rail: **0.60 A at 6.3 V**, or **3.78 VA** nominal.
- Target current: use **4.5 mA per tube** for initial supply budgeting until the actual tube manufacturer/revision is selected; two tubes = **9.0 mA**.
- Triode plate current: 2 × (0.19–0.24 mA) = **0.38–0.48 mA** at the cited zero-grid conditions.
- At 250 V, the resulting typical combined indicator B+ planning current is **9.38–9.48 mA**, or approximately **2.35–2.37 W DC**. This is a conservative planning case derived from the higher published typical target-current value, not a maximum rating. The 1954 RC-17 typical values would instead give approximately **8.38–8.48 mA** total at 250 V (about **2.10–2.12 W**).

The control-grid voltage is approximately 0 V for a 90° shadow and about −6.5 V at 200 V or −8 V at 250 V for a near-closed shadow, depending on the RCA data revision. This gives a preliminary detector-control range of roughly 0 to −6.5…−8 V; final calibration must use the actual tube and supply voltage.

For the supply design, use the actual selected 6E5 manufacturer's data and allow for the stated target-current variation. Do not treat 4.5 mA as a guaranteed maximum or the 1944 2 mA figure as a universal value. Check the target supply against the selected tube's minimum/maximum target voltage, and verify heater-cathode potential (90 V maximum in the cited 1944 sheet) for the actual heater reference/elevation. The indicators therefore need explicit inclusion in both the heater winding and B+ budget.

The controlled total power budget shall then be calculated as:

[
I_{B+,total}=sum I_{B+,stage} + I_{rectifier auxiliaries}
]

[
P_{B+,DC}approx V_{B+}cdot I_{B+,total}
]

[
I_{heater,rail}=sum I_{heater,tube}
quad	ext{(for tubes connected to the same heater winding/configuration)}
]

[
P_{heater}=sum (V_{heater}cdot I_{heater})
]

For AC heater windings, transformer VA must use the winding RMS voltage/current and actual connection, not simply the DC heater power sum. Rectifier heater demand is a separate winding/load requirement where applicable. Transformer rating must then account for rectifier conduction waveform, regulation, temperature rise, startup, mains tolerance and manufacturer conditions. The B+ secondary RMS current is not equal to B+ DC load current; it must be derived for the selected rectifier/filter topology.

The two 6E5 heaters, audio-tube heaters, rectifier heater, B+ current, relay/control loads and Bluetooth loads must all be included. Reserve margin must be justified from actual transformer data and thermal conditions rather than an arbitrary percentage.

The current D-026 line-stage candidate adds 7.114 mA stereo on the provisional 250 V domain and 7.56 VA heaters. Including it, the conditional system screening budget is **250 V: 96.590–96.690 mA (24.148–24.173 W); 180 V: 106.814–126.214 mA (19.227–22.719 W)**. Total B+ current is **203.404–222.904 mA across the two rails**, and total nominal tube-load B+ DC power is **43.374–46.891 W**. The audio/indicator heater load is **40.32 VA**; adding the separate rectifier heater gives **46.62 VA (EZ81)** or **49.82 VA (GZ34S)**. This schedule assumes the MM input/post-RIAA branches, D-025 RCA stage, D-026 line stage and 6E5 planning load on 250 V; MM RIAA followers, 8–12 mA/channel volume-buffer range and D-022 active ECC88 XLR stage on 180 V. It excludes PSU losses, winding RMS-current waveform, regulation, startup, tolerances, tube variation and thermal margins. These are conditional nominal load sums, not transformer ratings. The optional 0D3/VR150 branch is not included.

### 5.3 Preliminary recommendation

Use a domain-separated architecture with:
- tube-rectified B+ as required;
- a separately filtered low-noise PHONO branch;
- separately decoupled line/output branches;
- heater supply design evaluated independently from B+;
- isolated/filtered low-voltage control and Bluetooth supplies;
- a dedicated, low-noise indicator/detector interface whose return currents do not flow through sensitive phono input returns.

This is a partitioning recommendation only. It does not imply a separate transformer or rectifier for every branch.

## 6. Architecture alternatives and trade-offs

| Decision area | Candidate paths | Preliminary recommendation / disposition |
|---|---|---|
| Source selection | Relay selector at line-level outputs of source-specific front ends; alternative switching before phono stages | Prefer line-level selection after MM/MC gain/RIAA so each phono input receives its own appropriate loading and low-noise front end. Check contact noise, grounding and crosstalk. |
| Volume | Motorized precision potentiometer; relay-switched resistor attenuator | Keep open for G3. Compare channel tracking over range, attenuation law, contact/noise behavior, remote mechanics, switching transients, reliability and cost. |
| Tone | Passive network permanently in path; true physical bypass | True bypass is mandatory. Use a relay or mechanically reliable switch with defined default state; compare parasitics and switching transients. |
| Output mode | Parallel-fed stages; relay-select before output stages | Prefer relay selection before the two dedicated output stages, subject to mute sequencing and loading analysis. |
| RCA | Dedicated single-ended tube buffer; shared-stage derivation | Dedicated stage is the preferred starting point under OUT-004/D-003; complete the mandated G4 comparison before selecting. |
| XLR | Dedicated differential tube stage; single-ended tube voltage stage plus active tube phase splitter; transformer-balanced | Compare all three at G4. Must meet true-balanced definition and differential 5 V RMS requirement. |
| B+ distribution | Dedicated preamplifier supply; within it, shared tube rectifier with separate filtered branches or dedicated PHONO rectifier/transformer | Preamplifier PSU is separate from the power amplifier. PHONO has its own filtered branch; rectifier/transformer partition within the preamp remains a G2/G5 comparison. |
| Heaters | AC; DC; hybrid by stage | No selection. Compare hum, heater-to-cathode limits, heat, complexity and transformer burden using actual tube candidates. |

## 7. Safety, reliability and EMC constraints carried into architecture

- Protective earth bonds directly to chassis by a qualified, standards-compliant construction; it is never lifted to address hum.
- Mains primary, isolated secondary, B+, heater, low-voltage control, digital/RF and low-level phono regions require deliberate physical and electrical segregation.
- B+ reservoir and filter capacitors can retain lethal energy after power-off. Bleeders are not proof of discharge; service requires an approved discharge procedure and voltage verification with correctly rated equipment.
- Evaluate credible single faults: open/short bleeder, failed regulator/rectifier, relay welded/open, loss of control power, output DC fault, heater-to-cathode fault and transformer insulation failure.
- Output muting must fail safe and must not rely solely on software.
- Do not set creepage/clearance values in this architecture document. They must come from the applicable standard and actual working/transient voltage, pollution degree, material group, altitude, insulation class and construction, with qualified review.
- Keep the phono input and first gain stage physically remote from mains transformer fields, rectifier charging pulses, relay coils and Bluetooth RF/digital circuitry. Final grounding and shielding are physical-layout tasks; a schematic star-ground symbol is not sufficient.

## 8. G1 work plan and verification criteria

| Work item | Analysis / deliverable | G1 exit evidence |
|---|---|---|
| Functional routing | Final block diagram and relay/control states | Every approved source, control, indicator and output represented; DIRECT and output selection behavior defined. |
| Interface schedule | Input/output levels, impedances, load cases and unresolved envelopes | Approved values distinguished from assumptions; test load not confused with minimum operating load. |
| Gain budget | Source-level scenarios, phono gain envelopes, tone insertion loss, volume attenuation, output swing and amplifier sensitivity | Calculated headroom/noise cases for all source classes; exact line gain recommendation with margins or explicit evidence-based unresolved dependency. |
| Power budget | Tube-count candidates, B+ current, heater current/VA, low-voltage loads, startup and thermal margin | Datasheet-based load schedule and transformer/rectifier requirements, with unknowns visible. |
| Architecture decision set | Alternatives, trade-offs, safety and reliability implications | Recommendations documented; user approval captured for material topology decisions before they become approved. |

Verification sequence:
1. Review the functional diagram against every SYS/IN/CTRL/IND/OUT requirement.
2. Reconcile all interface values against the approved requirements matrix.
3. Independently recalculate gain arithmetic and check maximum/minimum source scenarios.
4. Once candidate tubes/topologies exist, calculate B+ and heater loads from primary datasheets; cross-check rectifier limits and transformer regulation.
5. Define later SPICE analyses for gain, headroom, response, distortion, ripple/startup and load stability. Do not report simulation results until actually run with preserved model provenance.
6. Submit proposed material architecture decisions for explicit user approval; do not mark G1 passed until the workflow's complete exit evidence is reviewed and approved.

## 9. Open dependencies and limitations

- Source output level ranges for LINE and Bluetooth are not numerically specified.
- Cartridge output, source impedance and cartridge capacitance envelopes are not specified; MM capacitance and MC load are not approved.
- The MM phono gain/operating-point candidate is documented; its noise, input capacitance, overload/headroom and RIAA response still require simulation/measurement. MC SUT versus active topology remains a G2 proposal.
- The tone network has a provisional 6 dB flat insertion loss and the 50 kΩ T-pad has a provisional 6.02 dB maximum-setting loss; final topology, loading and switching verification remain G3 work.
- D-023 rejects the former unbypassed ECC83S one-gain-stage/follower circuit. D-026 now carries a different two-gain-stage ECC83S global-feedback amplifier plus ECC83S cathode follower. Its first-order feedback-closed Miller input-capacitance estimate is 4.61 pF, not 35.9 pF; the latter remains a historical stress case for the rejected circuit. The 4.61 pF value is the intrinsic static Miller estimate; the later MNA with 5 pF / 15 pF lumped stray cases gives 8.162 pF nominal and 18.018 pF stress effective input capacitance at 1 kHz. Use these as G3 screening loads only; the full frequency-dependent input admittance still requires LTspice.
- D-026 calculates +22.644 dB active gain into 100 kΩ. With provisional 6.02 dB T-pad loss, 6.00 dB tone-flat / matched DIRECT loss and D-025 RCA transfer of −0.612 dB, the conditional RCA connector gain is +10.012 dB. Carry −0.612 dB as the D-022 XLR closed-loop transfer target for mode matching. Tone loss, DIRECT matching and XLR feedback remain unverified; the earlier +9.36/+9.98 dB values are superseded.
- 10 kΩ is the approved performance test load; the minimum operating load and cable capacitance envelope remain to be explicitly defined.
- G1 architecture candidates are now D-025's parallel-section ECC99 RCA follower and D-022's active ECC88 differential XLR stage. Detailed output-stage circuit closure, impedance, CMRR, balance, load stability and fault analysis remain G4 work; D-022's ≤60 Ω per-leg / ≤120 Ω differential figures are design targets, not verified performance.
- Candidate tube functions and operating points now include D-026 line recovery, D-025 RCA and D-022 active XLR. The conditional system screening budget is 203.404–222.904 mA across 250 V / 180 V domains, 43.374–46.891 W nominal B+ DC load and 40.32 VA audio/indicator heaters. Transformer ratings, rectifier/filter design, reservoir capacitor, heater method, winding RMS currents and thermal margins remain G5 work.
- Applicable product safety jurisdiction and qualified review route remain open.
- No LTspice simulation, physical measurement, safety review or hardware work has been performed for this document.

## 10. Files and evidence

**Created and revised:** `docs/G1_SYSTEM_ARCHITECTURE.md`, revision 0.30.

**Repository inputs inspected:** `README.md`, `docs/MASTER_PROMPT.md`, `docs/REQUIREMENTS.md`, `docs/ENGINEERING_RULES.md`, `docs/FINAL_REQUIREMENTS.md`, `docs/ARCHITECTURE_AND_WORKFLOW.md`, `docs/RESEARCH_NOTES.md`, `project/DECISIONS.md`, `project/STATUS.md`, and `CHATGPT_PROJECT_INSTRUCTIONS.md`.

**Verification performed:** Requirements and approved decisions were cross-checked while drafting. Gain conversion arithmetic is analytical. External standards/manufacturer product documents were reviewed for representative source/load cases; they do not select a component or amend an approved requirement. No SPICE simulation, physical measurement or safety assessment is claimed.

**Sources reviewed:** IEC 61938:2018 (catalog extract; obtain the licensed applicable edition for normative use); Audiolab 3000CD published specifications; Rotel RB-1552MKII official specification sheet; McIntosh MXA60 and MA/MAC6700 owner's manuals; RCA 6E5 datasheet extract from the RCA Receiving Tube Manual. The relevant published values and limitations are identified in Sections 4.2 and 5.2. Candidate audio-stage tube types and operating points are documented for MM phono and line stages, but none have been approved or frozen.

**Next work:** Reconcile the current candidate phono, line, volume/tone and output-stage blocks into one loaded system model; close remaining source/load and power-domain interfaces; then submit the G1 architecture package for explicit review and approval. G1 remains OPEN.


## 12. Linked detailed working notes

The following documents expand the preliminary architecture. They are engineering proposals/analyses and do not close their respective gates:
- Integrated line-stage and power reconciliation: docs/G1_INTEGRATED_LINE_STAGE_AND_POWER_RECONCILIATION.md
- Source and gain budget: docs/G1_SOURCE_AND_GAIN_BUDGET.md
- Candidate tube complement and heater/B+ envelope: docs/G1_CANDIDATE_TUBE_COMPLEMENT_AND_POWER_BUDGET.md
- Preliminary line-stage operating point: docs/G1_LINE_STAGE_OPERATING_POINT_PRELIMINARY.md
- Preliminary MM integrated operating point: docs/G2_MM_STAGE_OPERATING_POINT_PRELIMINARY.md
- MM phono topology and gain: docs/G2_MM_PHONO_STAGE_ANALYSIS.md
- MC SUT versus active tube topology: docs/G2_MC_TOPOLOGY_COMPARISON.md
- Passive RIAA network synthesis: docs/G2_RIAA_NETWORK_SYNTHESIS.md
- Relay volume attenuator: docs/G3_VOLUME_CONTROL_COMPARISON.md
- Passive tone network and DIRECT gain matching: docs/G3_PASSIVE_TONE_CONTROL_ANALYSIS.md
- Dual 6E5 detector and calibration: docs/G3_6E5_INDICATOR_ANALYSIS.md
- RCA/XLR output topology comparison: docs/G4_OUTPUT_STAGE_COMPARISON.md
- B+ rectifier and power domains: docs/G5_B_PLUS_RECTIFIER_COMPARISON.md
- Heater supply: docs/G5_HEATER_SUPPLY_ANALYSIS.md
- Safety architecture and hazard register: docs/G6_SAFETY_ARCHITECTURE_AND_HAZARD_REGISTER.md

The current candidate architecture includes a tube buffer after the volume ladder and before the passive tone network. The MM phono candidate uses one E88CC and one ECC83S per channel; the line stage uses one ECC83S per channel. The line gain budget includes the 6.02 dB maximum-volume T-pad insertion loss, approximately 6 dB tone-network loss, and separate RCA/XLR output-stage gain corrections. The preliminary tube complement and B+/heater envelope reflect these candidate functions.


## 13. Integrated line-stage and power reconciliation

The integrated reconciliation note is retained as historical engineering work, but its line-gain result is superseded for current-system budgeting because D-023 rejects its ECC83S gain/follower circuit. Its latest appended D-022/D-025 power reconciliation remains the current preliminary output-stage load basis; the candidate B+ current is approximately 201.97–221.47 mA and the audio/indicator heater load is 36.54 VA. Neither figure is a transformer rating. Recalculate connector gain only after the replacement line/tone recovery topology and active XLR feedback gain are defined. G1 remains OPEN.


**Revision 0.12:** Updated the integrated reconciliation link to revision 0.2, which corrects the MM phono per-rail power split.


**Revision 0.13:** Updated the integrated power reconciliation to include the corrected optional 0D3/VR150 indicator-rail load from G3 indicator analysis revision 0.6.


**Revision 0.14:** The integrated reconciliation now separates known 250 V, 180 V and 270 V branch currents from the 61.38–69.48 mA unresolved volume/RCA/indicator supply current.


**Revision 0.15:** Reconciled the revision-history line in Section 10 with the current document revision.


**Revision 0.16:** Integrated the preliminary ECC99 RCA follower operating point into the power-domain schedule; unresolved B+ current is now limited to the volume-buffer and indicator branches.


**Revision 0.17:** Added the E88CC volume-buffer candidate point to the integrated reconciliation; this reduces unresolved base B+ current to the indicator branch only, conditional on the proposed 180 V / 12 mA buffer point.


**Revision 0.18:** Separated the original 8–12 mA/channel volume-buffer screening range from the 12.007 mA/channel candidate operating point and reconciled the corresponding optional 0D3 system-current cases.


**Revision 0.19:** Added a conditional complete tube-load B+ rail schedule for the unregulated 250 V 6E5 case, including the 28.99–37.65 W rail-load power estimate before PSU losses.


**Revision 0.20:** Reconciled the Section 10 document revision-history line with the current architecture revision.


**Revision 0.21 (2026-11-30T01:14:59+02:00; Git commit timestamp):** Updated the document revision timestamp and verified that Section 13 points to integrated reconciliation revision 0.8.


## 12. Architecture update after D-022 through D-025 — 2026-11-30T11:00:51+02:00

The following candidate dispositions supersede earlier architecture descriptions where they conflict:

- **RCA output:** dedicated ECC99 output stage, one tube per channel with both triode sections paralleled through individual 22 Ω cathode ballast resistors, common 2.8 kΩ cathode return and 220 µF output coupling. D-025 is an engineering-selected candidate; model mismatch, thermal, DC-fault and hardware verification remain open.
- **XLR output:** active tube-only ECC88 differential pair and two tube cathode-follower output legs per channel. This is the leading candidate over LL1970 transformer coupling because the LL1970 low-frequency saturation data have unresolved manufacturer discrepancy and do not yet demonstrate the required response/THD. D-022's conservative impedance target is ≤60 Ω per leg and ≤120 Ω differential. The active stage's preliminary open-loop gain is high; a full differential feedback network must close the gain near unity and meet output impedance/stability requirements. This feedback network has not yet been designed or simulated.
- **Line/tone gain recovery:** D-023 rejects the current unbypassed ECC83S gain-stage/follower circuit as the final candidate. A replacement tube-only circuit is required. The exact passive tone network values and its loaded transfer function are still open.
- **B+ envelope:** the last 201.97–221.47 mA screening sum includes 5.676 mA from the D-023-rejected ECC83S line stage. The known-load subtotal after removing that obsolete allocation is **196.29–215.79 mA**, excluding the replacement line/tone stage and all margin. No rectifier, transformer, first capacitor or PSU architecture is selected.
- **Heaters:** the last 36.54 VA audio/indicator sum includes 3.78 VA for the rejected line-stage tube allocation. The known heater subtotal excluding that allocation is **32.76 VA**; adding the separate rectifier heater gives 39.06 VA (EZ81) or 42.26 VA (GZ34S), before adding the replacement line/tone stage's unknown heater load.

These remain engineering-selected candidates, not approved schematics. No complete LTspice simulation, physical measurement or qualified safety review is claimed. G1 remains OPEN.


## 14. Current G1 reconciliation and supersession control — 2026-11-30T18:08:55+02:00

**Revision 0.27 D-026 update:** the preferred line-stage working candidate now adds 7.114 mA stereo B+ current on the provisional 250 V domain and 7.56 VA heaters. Updated conditional system totals including D-026 are 203.404–222.904 mA, 43.374–46.891 W B+ DC power, and 40.32 VA audio/indicator heaters. The ideal-source quasi-static active gain is +22.644 dB; MNA gain is +22.586 dB nominal / +22.517 dB stress. Connector gain is conditionally +10.012 dB ideal-source / +9.954 dB nominal MNA / +9.885 dB stress MNA RCA with a −0.612 dB XLR closed-loop matching target. Preliminary small-signal MNA stability and response screening is recorded below; full LTspice and tone-network verification remain open.



**Revision 0.30 MNA update:** the D-026 22 pF stage-2 grid-to-plate compensation candidate gives nominal/stress phase margins 85.80° / 72.29° and gain margins 29.24 / 22.26 dB in the small-signal MNA screen. The effective input capacitance is 8.162 pF nominal / 18.018 pF stress at 1 kHz; use these as G3 screening loads, with 35.9 pF retained as a historical stress case for D-023. See `docs/G1_ECC83S_GLOBAL_FEEDBACK_AC_MNA_REV0_3.md`, `docs/G1_ECC83S_GLOBAL_FEEDBACK_LINE_STAGE_CANDIDATE_REV0_4.md` and `analysis/line_stage/ecc83_global_feedback_ac_mna.py`. This is not SPICE or physical verification.

**Revision 0.24 correction:** the previous 201.97–221.47 mA / 36.54 VA candidate totals included the D-023-rejected line-stage allocation. The current known-load subtotal is 196.29–215.79 mA and 32.76 VA, excluding the replacement line/tone stage. Its actual loads remain unknown.

**Revision 0.25 rail-power calculation:** conditional 250 V branch = 89.476–89.576 mA, or 22.369–22.394 W; conditional 180 V branch = 106.814–126.214 mA, or 19.227–22.719 W. Summed rail power = 41.596–45.113 W. Cross-check: 89.476 + 106.814 = 196.290 mA; 89.576 + 126.214 = 215.790 mA. This rail allocation assumes the current D-022 active XLR operating-point proposal at 180 V and the provisional 180 V volume-buffer range. No 270 V-centre-tap XLR domain is carried forward from the obsolete LL1970 candidate.

This section is the current cross-document disposition after D-022 through D-026. It takes precedence over earlier candidate descriptions and numerical summaries in this document and in linked working notes where they conflict.

| Area | Current G1 disposition | Evidence / status |
|---|---|---|
| Functional routing | Source-specific MM/MC front ends feed the manual line-level relay selector; Bluetooth is separately selectable; common stereo volume, tube buffer, passive tone/DIRECT, line/tone recovery, output-mode selection and output mute/fault control remain the proposed system flow. | Functional architecture proposal; no complete schematic. |
| Line/tone recovery | D-026 two-stage ECC83S common-cathode amplifier plus ECC83S cathode follower, enclosed by global feedback. | Engineering-selected candidate; +22.644 dB ideal-source quasi-static gain, +22.586 / +22.517 dB MNA nominal/stress; 22 pF compensation MNA gives 0 to −0.368 / −0.155 dB response, 85.80° / 72.29° phase margin and 29.24 / 22.26 dB gain margin; full LTspice, tube-curve validation and complete-system THD remain open. |
| RCA output | Dedicated ECC99 per channel with both triode sections paralleled through individual 22 Ω cathode ballast resistors, common 2.8 kΩ cathode return and 220 µF output coupling. | D-025 engineering-selected candidate; mismatch, thermal, fault and complete-circuit verification open. D-025 supersedes D-024. |
| XLR output | Active tube-only ECC88 differential voltage stage with two tube cathode-follower output legs per channel; LL1970 remains a comparison/fallback, not the current lead candidate. | D-022 engineering-selected candidate; differential feedback network, loop gain, balance, CMRR, THD, noise and stability are not designed/simulated. |
| Output impedance | Carry ≤60 Ω per driven leg and ≤120 Ω differential as conservative XLR development targets; preserve PERF-007 unchanged pending controlled measurement-definition closure. | D-022; target only, not verified performance. |
| Connector gain | No current numerical connector gain is established. The previous +9.36 dB RCA / +9.98 dB XLR values depend on the D-023-rejected line-stage circuit and prior XLR gain assumptions. D-026 provides +22.644 dB ideal-source quasi-static gain; the MNA source/stoppers cases give +22.586 / +22.517 dB. With provisional losses, the RCA net is +10.012 dB ideal-source, +9.954 dB nominal MNA and +9.885 dB stress MNA. XLR must target −0.612 dB closed-loop transfer for matching. | Conditional gain allocation only; tone loss and XLR feedback are unverified. |
| B+ load | 250 V: 96.590–96.690 mA; 180 V: 106.814–126.214 mA; total 203.404–222.904 mA. | Conditional rail split and nominal DC power 43.374–46.891 W; includes D-026 candidate, excludes PSU losses and all margins. |
| Heater load | 40.32 VA nominal audio/indicator load including D-026 candidate. | Rectifier heater adds 6.30 VA (EZ81) or 9.50 VA (GZ34S); no winding margin or transformer rating established. |

### G1 scope boundary

G1 shall close the coherent functional architecture, interface schedule, evidence-based source/gain budget to the extent permitted by selected architecture, and domain-level B+/heater load envelope, with explicit unresolved dependencies. It does **not** require completing the G2 phono circuit, G3 tone/volume implementation, G4 output feedback/CMRR/load-stability design, G5 transformer/rectifier/filter/winding design, or G6 qualified safety assessment. Those detailed designs remain later-gate work. However, G1 must not claim a numerical gain budget that relies on a rejected circuit, or present mixed-rail current as a single-rail power rating.

### Immediate continuation order — G1 scope

1. Reconcile the complete functional block diagram and interface schedule against the approved requirements, including source selection, volume, tone/DIRECT, indicators, output selection, mute/protection and power domains.
2. Rebuild the conditional source-to-output gain budget using D-026/D-025/D-022 working candidates. Show LINE and phono source cases, output-mode differences and volume/tone assumptions. Do not claim a definitive connector gain while tone-network and XLR feedback transfers remain unresolved; exclude all D-023-dependent figures.
3. Reconcile the B+ load by provisional rail and the heater load by functional domain. Preserve the current D-026 candidate envelope of 203.404–222.904 mA across 250 V / 180 V rails, 43.374–46.891 W nominal B+ DC load and 40.32 VA audio/indicator heaters only as conditional sums, not transformer or rectifier ratings.
4. Record source/load assumptions as either approved acceptance conditions, representative design cases or open downstream definitions. The 10 kΩ load is an approved performance-test load, not a confirmed minimum operating load.
5. Prepare a concise architecture alternatives and risk package, identify which candidate decisions require explicit user approval, and submit the G1 package for gate review.

Detailed exact tone-network synthesis and boost/headroom are G3; complete XLR feedback/CMRR/output-impedance and cable-load design is G4; transformer/rectifier/filter/heater-winding calculations are G5; qualified safety/EMC review is G6; full integrated LTspice and reproducible verification are G7/G8. They remain mandatory downstream work, but are not prerequisites for G1 closure under the scope boundary above.

No new topology or requirement is approved by this reconciliation. G1 remains OPEN. No SPICE simulation, physical measurement, transformer sizing or qualified safety review is claimed.


## 15. G1 gate-scope consistency correction — 2026-11-30T20:48:00+02:00

The earlier Section 14 immediate continuation list mixed G1 architecture evidence with detailed G3/G4/G5/G6/G7/G8 implementation and verification tasks. This revision aligns the continuation sequence with the explicit G1 scope boundary in Section 14 and the staged gate table in `docs/ARCHITECTURE_AND_WORKFLOW.md`. Detailed subsystem work remains mandatory at its assigned later gate; it is not deleted or waived. The G1 remaining-work review revision 0.8 carries the corresponding blocker/dependency reclassification. No requirement, topology, or approval status is changed.


## 16. Dedicated preamplifier PSU clarification and G1 package link — 2026-11-30T21:05:00+02:00

The user's instruction that the supply architecture is **separate** is carried as a dedicated preamplifier power supply, not shared with a power amplifier. This does not by itself specify whether the PHONO branch has a separate rectifier or transformer. PH-005 requires a separate filtered PHONO branch; the shared-preamp-rectifier versus dedicated-PHONO-rectifier/transformer implementation remains a G2/G5 comparison. This distinction resolves the ambiguity in earlier wording without selecting transformer, secondary, rectifier or filter ratings.

The consolidated G1 review artifact is `docs/G1_ARCHITECTURE_DECISION_PACKAGE.md` revision 0.1. It consolidates the signal architecture, interfaces, conditional gain allocation, rail-separated candidate power loads, alternatives, risks and explicit G1 approval scope. It is a proposal and does not close G1.
