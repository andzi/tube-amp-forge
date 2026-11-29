# Consolidated Requirements Baseline — Hi-Fi Tube Preamplifier

**Revision:** 0.5  
**Recorded:** 2026-11-29  
**Status:** User-approved requirements baseline — **G0 PASSED** (approval recorded 2026-11-29)  
**Authority:** User-approved requirements and decisions recorded in this repository  
**Scope:** Two-channel tube preamplifier, including line, phono, control, output, power, safety and verification requirements

> This document consolidates the currently approved requirements and identifies unresolved definitions. It is not a declaration that the requirements are fully closed, that a circuit has been designed, or that any performance target has been achieved. Do not treat proposals or TBD items as approved design inputs.

## 1. Document authority and status rules

Use this document together with:

- [Master Design Prompt](MASTER_PROMPT.md)
- [Requirements and Verification Matrix](REQUIREMENTS.md)
- [Engineering Rules](ENGINEERING_RULES.md)
- [Decision Register](../project/DECISIONS.md)
- [Project Status](../project/STATUS.md)
- [Research Notes and Source Register](RESEARCH_NOTES.md)

If a summary in this document appears to conflict with a specific approved decision, the decision register and the detailed requirement row are the controlling records. Record and resolve discrepancies; do not silently choose one.

Requirement status meanings:

- **Confirmed / approved:** explicitly stated in the original project prompt or subsequently approved by the user.
- **Open / TBD:** a required definition or implementation choice is not yet closed.
- **Proposed:** a candidate value or design approach that has not been approved.
- **Verified:** supported by reviewed calculation, simulation, inspection or physical measurement evidence appropriate to the requirement. No performance requirement in this baseline is currently marked Verified.

## 2. System and functional requirements

### 2.1 System

| ID | Requirement | Approved baseline | Status |
|---|---|---|---|
| SYS-001 | Channel configuration | Two independent audio channels (stereo) | Confirmed |
| SYS-002 | Active audio path | Main analog signal path shall be tube-based. Semiconductor devices are permitted for auxiliary control, protection, muting and power functions. | Confirmed |

The project is independent of any EL34 power-amplifier project. Do not import its circuit choices or assumptions without explicit user approval and technical revalidation.

### 2.2 Inputs and source selection

| ID | Requirement | Approved baseline | Status |
|---|---|---|---|
| IN-001 | LINE inputs | Two stereo RCA LINE inputs | Confirmed |
| IN-002 | MM input | Built-in moving-magnet phono input/stage | Confirmed |
| IN-003 | MC input | Built-in moving-coil phono input/stage | Confirmed |
| IN-004 | Bluetooth | Built-in Bluetooth audio source, independently and separately selectable | Confirmed |
| IN-005 | Balanced inputs | Balanced XLR inputs are not required | Confirmed exclusion |
| IN-006 | Source selection | Manual source selection using relays | Confirmed |
| IN-007 | LINE input impedance | At least 47 kΩ per LINE input; 100 kΩ preferred | Approved target |

Remote control shall not select inputs. Relay type, contact arrangement, control-power behavior, mute sequencing, grounding and switching-transient performance are implementation matters to be engineered and verified.

### 2.3 Controls

| ID | Requirement | Approved baseline | Status |
|---|---|---|---|
| CTRL-001 | Volume control | Common stereo volume, operable manually and by remote control | Confirmed |
| CTRL-002 | Volume implementation | Compare motorized potentiometer and relay-switched precision resistor attenuator | Open |
| CTRL-003 | Tone controls | Passive bass/treble network with a physical DIRECT bypass that removes the tone network from the signal path | Confirmed |
| IND-001 | Stereo audio-level indicator | Two 6E5 vacuum-tube indicators, one assigned to each audio channel, providing visual indication of that channel's signal level | User-confirmed feature; detector, calibration, response/ballistics, signal take-off point and indicator supply remain open for G3 line/control engineering |

The remote control is limited to volume adjustment. No remote input selection or remote tone/gain control is authorized by the current baseline.

### 2.4 Outputs

| ID | Requirement | Approved baseline | Status |
|---|---|---|---|
| OUT-001 | RCA outputs | Stereo unbalanced RCA output; approved output-impedance target is ≤150 Ω from 20 Hz to 20 kHz per PERF-007 | Confirmed intent; detailed load/interface conditions remain open |
| OUT-002 | XLR outputs | Stereo true-balanced XLR; both legs actively driven with equal-and-opposite signals or provided by a suitable balanced transformer secondary | Confirmed function; topology open |
| OUT-003 | Output selection | RCA and XLR need not operate simultaneously; provide selectable operating mode | Confirmed |
| OUT-004 | Output-stage architecture preference | Separate tube RCA and XLR output stages are the preferred starting architecture; alternatives must still be compared | Confirmed preference |
| OUT-005 | Headphone output | No headphone output | Confirmed exclusion |
| OUT-006 | Output-stage active devices | Active audio output stages shall use vacuum tubes only. Semiconductors remain permissible in auxiliary functions under SYS-002. | User-approved constraint |
| OUT-007 | Power-amplifier compatibility | Outputs shall be suitable for connection to tube-based or solid-state power amplifiers | User-approved functional requirement; load envelope open |
| OUT-008 | RCA topology | Compare a dedicated single-ended tube buffer with derivation from a shared output stage; engineering assistant to recommend. No topology has yet been approved. | Open engineering selection |
| OUT-009 | XLR voltage reference | XLR output voltage is defined differentially between pins 2 and 3 | User-approved definition |
| OUT-010 | Global negative feedback | Permitted but not mandatory in output-stage designs; justify any use analytically and by verification | User-approved design freedom |

**Output impedance reconciliation:** PERF-007 is the approved line-stage target of ≤150 Ω from 20 Hz to 20 kHz. It supersedes the older ≤300 Ω initial target as the current performance target. Do not interpret PERF-007 as a per-leg XLR output-impedance requirement until per-leg and differential definitions have been agreed. See Section 5.

A true-balanced XLR output is not an impedance-balanced output with one signal leg grounded. For XLR, report differential voltage (pins 2–3), each leg's voltage, phase symmetry and common-mode voltage. The approved 5 V RMS maximum-output target is differential for XLR, not 5 V RMS per leg.

## 3. Approved line-preamplifier performance requirements

The numerical targets below apply to the **line preamplifier**. They do not automatically define MM or MC phono-stage performance. These are approved design targets, not verified product results.

Unless a row states otherwise, use the stated output level and load, nominal mains voltage, and allow the equipment to reach its defined warm-up condition. The detailed test procedure must identify the instrument, stimulus, measured channel, load, bandwidth and other relevant settings.

| ID | Parameter | Approved acceptance target / condition | Verification method |
|---|---|---|---|
| PERF-001 | Frequency response | 10 Hz–50 kHz, +0/−0.5 dB, at 1 V RMS output into 10 kΩ | Swept response measurement; define reference frequency, sweep level and analyzer settings in test procedure |
| PERF-002 | Harmonic THD at 1 kHz | ≤0.01%, at 1 V RMS output into 10 kΩ | Analyzer standard THD function; 10 Hz–200 kHz bandwidth; harmonics 2–10 where within bandwidth |
| PERF-003 | Harmonic THD at 20 Hz | ≤0.03%, at 1 V RMS output into 10 kΩ | Same method and bandwidth as PERF-002 |
| PERF-004 | Harmonic THD at 20 kHz | ≤0.03%, at 1 V RMS output into 10 kΩ | Same method and bandwidth as PERF-002 |
| PERF-005 | Maximum output | At least 5 V RMS at 1 kHz into 10 kΩ at no more than 0.1% THD | Increase output to threshold; report clipping/limiting behavior and measured THD. XLR value is differential pins 2–3 |
| PERF-006 | Signal-to-noise ratio | At least 95 dB A-weighted, referred to 2 V RMS output; inputs shorted; volume maximum | A-weighted noise measurement; analyzer integration/settings still to be specified |
| PERF-007 | Output impedance | No more than 150 Ω from 20 Hz to 20 kHz | Measure/derive output impedance versus frequency using a documented method and load conditions |
| PERF-008 | Crosstalk | No more than −80 dB at 1 kHz, 1 V RMS output into 10 kΩ | Two-channel isolation measurement; drive/termination convention still to be specified |
| PERF-009 | Channel balance | No more than 0.5 dB across the normal operating range of the volume control | Channel tracking measurement; range endpoints and measurement frequencies still to be specified |
| PERF-010 | LINE input impedance | At least 47 kΩ per LINE input; 100 kΩ preferred | Input impedance measurement; frequency range to be specified in interface/test definition |
| PERF-011 | Line-stage gain | 6–12 dB | Select exact gain using source output levels and power-amplifier sensitivity; verify measured gain |
| PERF-012 | Nominal output reference | 2 V RMS | Retained as the S/N reference level; it is not an additional output-level limit |
| PERF-013 | General THD conditions | 1 kHz sine unless otherwise stated; specified output level and load; nominal mains after warm-up | Record analyzer model, stimulus, output, load and measured channel for every result |
| PERF-014 | Harmonic-THD method | Standard audio-analyzer THD function; 10 Hz–200 kHz at 20 Hz, 1 kHz and 20 kHz; include harmonics 2 through 10 where each lies within analyzer bandwidth | Record actual harmonic orders included and analyzer configuration for each result |
| PERF-015 | Separate audio-band THD+N characterization | At 1 kHz, 1 V RMS output into 10 kΩ, with 22 Hz–22 kHz bandwidth | Report separately as THD+N; it is not a substitute for PERF-002 through PERF-004 |

### 3.1 THD and THD+N interpretation

The approved harmonic-THD method is unified across all three acceptance frequencies:

- 10 Hz–200 kHz analyzer measurement bandwidth for 20 Hz, 1 kHz and 20 kHz.
- Standard analyzer THD function.
- Harmonic orders 2–10, but only where each harmonic lies within the specified analyzer bandwidth.
- At 20 kHz, the 10th harmonic is nominally at 200 kHz. The selected analyzer's actual filter response and accuracy at this boundary must be checked; nominal bandwidth alone does not guarantee accurate measurement there.
- Separately report 1 kHz THD+N over 22 Hz–22 kHz. Do not substitute this result for harmonic-THD acceptance.

The analyzer model has not yet been selected. Its algorithm, filter roll-off, residual/noise treatment, harmonic inclusion behavior and measurement limits remain open. No analyzer setup or physical THD test is claimed to have occurred.

### 3.2 Superseded initial performance figures

The early master-prompt table contained preliminary figures including a ≤300 Ω output-impedance target, 20 Hz–20 kHz response, and incompletely defined THD/SNR conditions. The approved PERF-001 through PERF-015 specification and D-017/D-019 govern the current line-stage baseline. Do not mix the historical preliminary figures with the approved acceptance criteria.

## 4. Phono requirements and open definitions

| ID | Requirement / task | Current baseline | Status |
|---|---|---|---|
| PH-001 | RIAA replay equalization | 3180 µs, 318 µs and 75 µs time constants | Confirmed |
| PH-002 | MM loading | 47 kΩ; 100 pF is a proposal, not yet approved | Partially open |
| PH-003 | MC loading | Selectable approximately 40–500 Ω, with approximately 100 Ω as a candidate starting point | Proposed; approval required |
| PH-004 | MC gain topology | Compare step-up transformer (SUT) and active low-noise gain | Confirmed comparison task |
| PH-005 | Phono supply | Separate filtered phono supply branch; compare shared rectifier with dedicated filtering against separate rectifier/transformer | Confirmed analysis task |

Still to be defined before phono design freeze:

- MM input capacitance, including connector, wiring and input-device parasitics.
- MC load range and available selectable values.
- Intended cartridge output-voltage and source-impedance ranges for MM and MC.
- MM/MC gain, overload margin and noise targets based on those cartridge ranges and the following-stage sensitivity.
- RIAA accuracy acceptance limit and measurement method. A ±0.1 dB target mentioned in research is a proposal, not an approved requirement.
- Whether a separate phono rectifier or transformer is justified by measured/calculated coupling, noise and safety implications.

## 5. Open interface and test-method definitions

The following items materially affect design or verification and remain open. They must not be silently assigned values.

| Open item | Required closure |
|---|---|
| THD analyzer | Select instrument; document standard THD algorithm, effective 10 Hz–200 kHz filter response, roll-off, residual/noise treatment and accuracy near 200 kHz |
| S/N method | Define analyzer, A-weighting implementation, integration limits, residual/noise handling and reporting convention |
| Crosstalk method | Define driven channel, undriven-channel termination, source impedance, output load and reference level |
| Channel balance | Define lower/upper volume-control endpoints, frequencies and measurement conditions for the ≤0.5 dB limit |
| 6E5 level indicators | Define channel-specific signal take-off, detector law (peak/average/RMS), calibration/reference, attack/release response, dimming, heater/B+ or other supply needs, isolation and impact on audio loading/noise (G3) |
| Exact line gain | Select a value within 6–12 dB using source levels, downstream sensitivity and system gain budget |
| Minimum output load | Confirm whether 10 kΩ is the required minimum operating load for both RCA and XLR, rather than only the stated performance-test load |
| Power-amplifier load envelope | Define representative input resistance, input capacitance and interconnect cable capacitance/length for tube and solid-state amplifiers |
| XLR output impedance | Define per-leg and differential output impedance, measurement method, balance and CMRR acceptance; do not infer per-leg limits from PERF-007 |
| Output voltage reporting | In addition to differential XLR voltage, define reporting conventions for per-leg amplitude, phase symmetry and common-mode voltage |
| Safety jurisdiction | Identify intended market/use jurisdiction and applicable standards/adoptions and conformity route, with qualified safety review |
| Phono cartridge envelope | Define cartridge output and source-impedance ranges to establish gain, noise and overload requirements |

## 6. Power-supply, grounding, safety and EMC requirements

| ID | Requirement / task | Current baseline | Status |
|---|---|---|---|
| PSU-001 | B+ rectification | Vacuum-tube rectifier is mandatory in the baseline design | Confirmed |
| PSU-002 | Heater supply | Evaluate AC/DC heating, reference/elevation, hum and heater-to-cathode limits | Confirmed analysis task |
| SAFE-001 | Protective earth | Bond protective earth to chassis as required for the selected construction; PE must never be disconnected to cure hum | Confirmed safety principle |
| SAFE-002 | Mains and electrical protection | Address isolation, fusing, wiring, insulation, enclosure access and credible single faults | Confirmed safety requirement |
| SAFE-003 | Stored energy | Assess capacitor energy, bleeders, discharge procedure and accessible verification points | Confirmed safety requirement |
| SAFE-004 | Output mute / DC fault protection | Evaluate output muting and DC fault detection, including fail-safe behavior | Design proposal to evaluate |
| EMC-001 | Grounding and shielding | Separate noisy power/digital/RF domains from low-level analog circuitry; analyze actual return-current and shield paths | Confirmed intent |

Safety requirements apply throughout design, simulation, construction and service planning:

- Determine the applicable safety standard and conformity route for the actual market and product construction. IEC/EN IEC 62368-1 may be relevant, but applicability and the current national adoption must be confirmed by a qualified product-safety engineer.
- Do not use generic creepage or clearance distances. Determine insulation requirements from the applicable standard and actual working voltage, transient conditions, pollution degree, material group, altitude, insulation class and construction.
- Review mains inlet, strain relief, fuse type/rating/location, switch, wiring, terminals, barriers, primary/secondary isolation, accessible conductive parts and enclosure.
- Design for credible no-load, startup, mains-tolerance and single-fault conditions, not only nominal loaded B+.
- Assess capacitor stored energy and discharge under normal and single-fault conditions. A bleeder resistor or elapsed waiting time does not prove that a capacitor is discharged.
- Define a safe discharge procedure and require voltage verification with correctly rated equipment before service access.
- Analyze thermal dissipation, ventilation, hot surfaces, fire containment and tube access/guards.
- Protective earth must remain intact. Never recommend lifting PE to solve hum.
- Mains wiring, energized measurements and servicing of mains/B+ circuits are restricted to competent personnel using appropriately rated equipment and established safe procedures. Do not treat simulation or this document as a safety certification.

## 7. Engineering and evidence requirements

| ID | Requirement | Baseline | Status |
|---|---|---|---|
| SIM-001 | SPICE/LTspice validation | Use reproducible simulations appropriate to the design, with model provenance and limitations recorded | Confirmed |
| DATA-001 | Traceable engineering records | Preserve calculations, sources, decisions, revisions and verification evidence | Confirmed |

For each subsystem, define requirements, alternatives, calculations, simulation plan, risks and verification criteria before selecting a design. For every numerical calculation record units, operating conditions, source/revision, assumptions, equations, tolerances, margins and limitations.

For LTspice/SPICE work, preserve the schematic, netlist, exact model source and provenance, simulator version, directives, logs, raw data, exported data, plots and analysis scripts. Validate tube models against manufacturer data in the intended operating region. State model limitations; passive-component Monte Carlo does not automatically include tube production spread, ageing, microphonics or realistic tube noise.

Always distinguish:

- Analytical calculation.
- SPICE simulation.
- Physical inspection or measurement.
- Engineering judgment or proposal.

A simulation is not a physical measurement and does not establish physical EMC, thermal compliance, insulation safety or product certification.

## 8. Required design comparisons before architecture selection

The following are required engineering tasks, not pre-approved selections:

1. **Volume control:** motorized potentiometer versus relay-switched precision resistor attenuator.
2. **RCA output:** dedicated single-ended tube buffer versus derivation from a shared output stage; provide a reasoned recommendation against the approved performance and compatibility requirements.
3. **XLR output:** active differential tube stage versus single-ended voltage stage plus active tube phase splitter; compare these against a suitable transformer-balanced implementation.
4. **Output feedback:** compare credible global-feedback and no-global-feedback variants. Any feedback loop requires stability analysis over load and component/tube variation, as well as distortion, noise, output impedance, overload recovery and fault analysis.
5. **MC stage:** SUT versus active low-noise gain.
6. **Phono supply:** shared rectifier with dedicated filtering versus separate rectifier/transformer.
7. **Heaters:** AC versus DC, with topology-appropriate reference/elevation and heater-to-cathode checks.

No tube type, operating point, output topology, rectifier, transformer, heater method or volume-control implementation is selected by this requirements consolidation.

## 9. Gate status and acceptance of this baseline

**G0 — Requirements closure: PASSED (2026-11-29).**

The repository workflow defines G0 exit evidence as: **“Approved requirements matrix and measurement definitions.”** This is the controlling G0 definition. This consolidated document does not add extra G0 exit criteria.

G0 is a requirements-governance gate, not a circuit-design freeze. It closes when:

1. The requirements matrix is internally consistent with the approved decisions and this consolidated baseline; conflicts and superseded values are clearly resolved.
2. Every requirement has an explicit status (confirmed/approved, proposed, excluded, or TBD) and a traceable verification approach appropriate to that requirement.
3. Every measurable acceptance target has its acceptance value, operating conditions and measurement method defined sufficiently to make the requirement testable. Instrument selection or detailed test-procedure settings may remain controlled TBDs where they do not invalidate the stated method; they must remain visible and be closed before the relevant verification activity.
4. Unresolved design choices, interface details and dependencies are explicitly recorded with their responsible later gate. They are not silently promoted to requirements or used to block G0 merely because engineering work remains.
5. The user reviews and explicitly approves the requirements baseline. **Satisfied:** the user explicitly approved revision 0.4 on 2026-11-29; approval is recorded in D-021.

**Not G0 exit conditions:** selecting phono cartridge/loading/gain details (G2); selecting output topology and completing power-amplifier load/interface analysis (G4); completing power-supply design (G5); identifying and completing the qualified safety/EMC review (G6); or completing circuit calculations, simulations or measurements. These remain mandatory work at their appropriate stages. Safety-critical design must not be frozen or construction undertaken before the applicable safety work and qualified review.

**Current disposition:** G0 passed on 2026-11-29 after completion of the consistency review and the user's explicit approval of revision 0.4, recorded in D-021. This revision 0.5 updates governance status only; it does not change the approved technical requirements. G1 system architecture work is authorized. No design target is thereby claimed achieved or verified.

Later gates remain subject to the staged workflow in [Architecture and Development Workflow](ARCHITECTURE_AND_WORKFLOW.md). No gate passes merely because a document or simulation artifact exists.

## 10. Change history

| Revision | Date | Change |
|---|---|---|
| 0.1 | 2026-11-29 | Initial consolidated review draft based on current repository requirements and approved decisions through D-020. G0 explicitly remains open. |
| 0.2 | 2026-11-29 | Corrected G0 exit criteria to match the repository workflow: approved requirements matrix and measurement definitions. Reclassified downstream engineering work as later-gate dependencies, not additional G0 criteria. |
| 0.3 | 2026-11-29 | Added user-confirmed dual 6E5 stereo audio-level indication (one indicator per channel), with implementation details left open; corrected the OUT-001 summary to match PERF-007. |
| 0.4 | 2026-11-29 | Aligned the master prompt with IND-001; explicitly marked the historical ≤300 Ω figure as superseded; assigned indicator implementation details to G3. |
| 0.5 | 2026-11-29 | Recorded the user's explicit approval of revision 0.4 (D-021), marked G0 passed, and authorized G1; no technical requirement values changed. |
