# Requirements and Verification Matrix

**Baseline:** original Lithuanian master prompt + English Deep Research review + user-confirmed interface decisions and line-preamplifier performance specification (2026-11-29)  
**Status convention:** Confirmed = explicitly in source prompt or confirmed by user; Proposed = research suggestion; TBD = requires closure; Verified = evidence reviewed and accepted.

| ID | Requirement | Baseline / value | Status | Verification evidence |
|---|---|---|---|---|
| SYS-001 | Stereo, two independent channels | 2 channels | Confirmed | Schematic review; channel tests |
| SYS-002 | Main analog signal path is tube-based | Tube audio stages; semiconductors allowed in auxiliary functions | Confirmed | Architecture and BOM review |
| IN-001 | LINE inputs | Two stereo RCA LINE inputs | Confirmed | Interface schedule; connector and switching inspection |
| IN-002 | PHONO MM | Built-in MM stage | Confirmed | Gain, loading, RIAA, noise, overload tests |
| IN-003 | PHONO MC | Built-in MC stage | Confirmed | Gain, loading, RIAA, noise, overload tests |
| IN-004 | Bluetooth | Independent, separately selectable built-in Bluetooth source | Confirmed | Module spec, source-selection and audio tests |
| IN-005 | Balanced XLR inputs | Not required | Confirmed exclusion | Scope/interface review |
| IN-006 | Input selection | Manual source selection using relays | Confirmed | Control schematic, relay contact review and switching tests |
| IN-007 | LINE input impedance | ≥47 kΩ per line input; 100 kΩ preferred | User-approved target | Input impedance measurement |
| CTRL-001 | Manual and remote stereo volume | Remote adjusts volume only | Confirmed | Control and tracking tests |
| CTRL-002 | Volume architecture | Motorized pot vs relay attenuator | TBD | Comparative analysis and user decision |
| CTRL-003 | Tone controls | Passive bass/treble plus physical DIRECT bypass | Confirmed | Frequency response and bypass-path review |
| IND-001 | Stereo audio-level indicator | Two 6E5 vacuum-tube indicators, one per audio channel, indicating that channel's signal level | User-confirmed feature; detector/calibration/response/take-off point TBD | Schematic and interface review; channel-specific level-response test |
| OUT-001 | Stereo RCA | Stereo unbalanced RCA output; current approved output-impedance target is PERF-007: ≤150 Ω from 20 Hz to 20 kHz. The historical ≤300 Ω figure is superseded. | Confirmed intent; detailed load/interface conditions remain open | Output impedance and load tests per PERF-007 and defined interface loads |
| OUT-002 | True balanced stereo XLR | Both legs active differential or transformer secondary | Confirmed intent; topology TBD | Leg amplitude/phase/impedance, CMRR |
| OUT-003 | RCA/XLR selection | Simultaneous operation not required | Confirmed | Switching and transient tests |
| OUT-004 | Separate RCA and XLR tube stages | Preferred first architecture | Confirmed preference | Architecture comparison |
| OUT-005 | No headphone output | Excluded | Confirmed | Scope review |
| OUT-006 | Output-stage active devices | Tube-only audio output stages; semiconductors remain permissible for auxiliary functions | User-confirmed constraint | Schematic and BOM review |
| OUT-007 | Power-amplifier compatibility | RCA and XLR outputs shall be suitable for connection to tube-based or solid-state power amplifiers | User-confirmed functional requirement; electrical load envelope to be established | Interface/load analysis and verification with defined representative loads |
| OUT-008 | RCA implementation | Compare dedicated single-ended tube buffer against derivation from a shared output stage; engineering assistant to recommend | Open engineering selection; no topology approved | Gain, loading, distortion, noise, impedance, headroom and interaction comparison |
| OUT-009 | XLR output level reference | XLR output voltage is measured differentially between pins 2 and 3 | User-confirmed definition | Differential and per-leg voltage measurement |
| OUT-010 | Output-stage feedback | Global negative feedback is permitted but not required | User-confirmed design freedom; topology TBD | Stability, distortion, output impedance, noise and overload comparison |
| PERF-001 | Frequency response | 10 Hz–50 kHz, +0/−0.5 dB at 1 V RMS output into 10 kΩ | User-approved target; measurement reference frequency / sweep details to define | Swept response |
| PERF-002 | THD at 1 kHz | ≤0.01% at 1 V RMS output into 10 kΩ | User-approved target; nominal mains after warm-up; 10 Hz–200 kHz harmonic-THD bandwidth | Standard analyzer THD function; harmonics 2–10 within bandwidth |
| PERF-003 | THD at 20 Hz | ≤0.03% at 1 V RMS output into 10 kΩ | User-approved target; 10 Hz–200 kHz harmonic-THD bandwidth | Standard analyzer THD function; harmonics 2–10 within bandwidth |
| PERF-004 | THD at 20 kHz | ≤0.03% at 1 V RMS output into 10 kΩ | User-approved target; 10 Hz–200 kHz harmonic-THD bandwidth | Standard analyzer THD function; harmonics 2–10 within bandwidth |
| PERF-005 | Maximum output | ≥5 V RMS at 1 kHz into 10 kΩ at ≤0.1% THD | User-approved target; nominal mains after warm-up | Output/headroom and THD measurement |
| PERF-006 | Signal-to-noise ratio | ≥95 dB A-weighted, referred to 2 V RMS output; inputs shorted; volume maximum | User-approved target; analyzer/integration details to define | A-weighted noise measurement |
| PERF-007 | Output impedance | ≤150 Ω from 20 Hz to 20 kHz | User-approved target | Output impedance vs frequency |
| PERF-008 | Crosstalk | ≤−80 dB at 1 kHz, 1 V RMS output into 10 kΩ | User-approved target; channel drive/termination convention to define | Channel isolation measurement |
| PERF-009 | Channel balance | ≤0.5 dB across normal operating range of volume control | User-approved target; define range endpoints and measurement frequencies | Channel tracking measurement |
| PERF-010 | Line input impedance | ≥47 kΩ per line input; 100 kΩ preferred | User-approved target; clarify whether requirement applies over full audio band during detailed interface design | Input impedance measurement |
| PERF-011 | Line-stage gain | 6–12 dB; exact value selected against source levels and power-amplifier sensitivity | User-approved target range; exact gain remains an architecture decision | Gain measurement / system gain budget |
| PERF-012 | Original nominal output reference | 2 V RMS nominal output | Retained as the S/N reference level; not an additional output-level limit | Measurement reference |
| PERF-013 | THD measurement stimulus and conditions | 1 kHz sine unless otherwise stated; stated output/load; nominal mains after warm-up | User-approved general conditions; record analyzer model, stimulus, output, load and measured channel | Test procedure and per-result record review |
| PERF-014 | Harmonic-THD measurement bandwidth and integration | 10 Hz–200 kHz at 20 Hz, 1 kHz and 20 kHz; standard analyzer THD function; harmonic orders 2–10 where each lies within bandwidth | User-approved method; analyzer model and per-result conditions must be recorded | Analyzer configuration and per-result record review |
| PERF-015 | Separate audio-band THD+N characterization | At 1 kHz, 1 V RMS output into 10 kΩ; 22 Hz–22 kHz bandwidth; report separately from harmonic THD | User-approved characterization metric; not an acceptance test for 20 Hz or 20 kHz harmonic THD | Separate THD+N measurement report |
| PH-001 | RIAA time constants | 3180/318/75 µs | Confirmed | Calculation, AC sim, measured RIAA error |
| PH-002 | MM load | 47 kΩ // proposed 100 pF | 47 kΩ/100 pF detail requires approval | Input load verification |
| PH-003 | MC load | proposed selectable 40–500 Ω; ~100 Ω candidate | Proposed | User decision and load verification |
| PH-004 | MC implementation | Compare SUT and active low-noise gain | Confirmed comparison task | Noise/headroom comparison |
| PH-005 | Separate PHONO supply branch | Separate filtered branch required; separate rectifier/transformer comparison | Confirmed | Ripple/coupling analysis |
| PSU-001 | Tube rectifier for B+ | Mandatory baseline | Confirmed | Datasheet-based design and loaded test |
| PSU-002 | Heater supply | Evaluate AC/DC, referencing and elevation | Confirmed analysis task | Heater voltage/hum/H-K analysis |
| SAFE-001 | Protective earth and chassis bonding | PE never lifted | Confirmed safety principle | Inspection and continuity test |
| SAFE-002 | Mains isolation/protection | Fuses, wiring, insulation, enclosure, single faults | Confirmed | Qualified safety review |
| SAFE-003 | Stored energy | Bleeders, discharge procedure, test points | Confirmed | Discharge-time calculation and measured test |
| SAFE-004 | Output muting/DC fault | Research recommends mute relay and DC detection | Proposal to design/review | Fault-injection and fail-safe test |
| EMC-001 | Grounding and shielding | Separate noisy power/digital areas from low-level analog | Confirmed intent | Current-loop/layout review; measurements |
| SIM-001 | SPICE/LTspice validation | Applicable analyses, with model caveats | Confirmed | Reproducible project/logs |
| DATA-001 | Traceable records | Calculations, sources, decisions, version history | Confirmed | Repository audit |

## Open definitions and downstream engineering tasks

The items below are not all G0 blockers. Their responsible stage is identified so that requirements closure is not confused with completion of subsystem engineering.

1. **Verification-procedure detail (before THD verification):** select the analyzer/instrument model and document its standard THD algorithm, effective filter response/roll-off, residual/noise treatment, and limits affecting harmonics near 200 kHz. The approved harmonic-THD method itself is defined: 10 Hz–200 kHz at all three test frequencies, harmonics 2–10 only where within bandwidth. Record analyzer model, harmonic range, bandwidth, stimulus, output, load and channel with every result.
2. **Verification-procedure detail:** define S/N analyzer settings/integration bandwidth and crosstalk drive/termination convention.
3. **Verification-procedure detail:** define channel-balance operating-range endpoints and measurement frequencies.
4. **G1 system gain budget:** select exact line-stage gain within the approved 6–12 dB range using source levels and power-amplifier sensitivity.
5. **G1/G4 interface definition:** confirm whether 10 kΩ is the required minimum operating load for both RCA and XLR; current performance limits specify 10 kΩ as the test load.
6. **G2 phono requirements/design:** approve MM capacitance and MC loading range.
7. **G2 phono requirements/design:** define cartridge sensitivity range and resulting MM/MC gain targets.
8. **G6 safety/EMC:** identify market/jurisdiction and product conformity route before safety-critical design is frozen.
9. **G2/G5 engineering comparison:** determine whether separate PHONO rectifier or transformer is justified after analysis.
10. **G4 output interface:** define representative power-amplifier input resistance/capacitance and cable-load envelope; do not infer this from “tube-based or solid-state”.
11. **G4 output interface:** define XLR per-leg and differential output impedance, balance and CMRR acceptance separately. PERF-007 remains ≤150 Ω from 20 Hz–20 kHz; it is not automatically a per-leg XLR limit.
12. **G3 line/control engineering:** define the dual 6E5 indicator detector, per-channel signal take-off, calibration/reference, response/ballistics, dimming, supply, isolation and audio-loading/noise implications. The two-indicator feature itself is confirmed; implementation details are not.

The line-preamplifier performance targets in PERF-001 through PERF-014 are user-approved design targets, not verified product performance. Do not mark them Verified without evidence.

Do not mark any requirement Verified without the linked evidence and review record.
