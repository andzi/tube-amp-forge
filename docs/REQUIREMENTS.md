# Requirements and Verification Matrix

**Baseline:** original Lithuanian master prompt + English Deep Research review + user-confirmed interface decisions (2026-11-29)  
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
| CTRL-001 | Manual and remote stereo volume | Remote adjusts volume only | Confirmed | Control and tracking tests |
| CTRL-002 | Volume architecture | Motorized pot vs relay attenuator | TBD | Comparative analysis and user decision |
| CTRL-003 | Tone controls | Passive bass/treble plus physical DIRECT bypass | Confirmed | Frequency response and bypass-path review |
| OUT-001 | Stereo RCA | ≤300 Ω target; ≥10 kΩ load assumption to confirm | Confirmed intent / TBD conditions | Output impedance and load tests |
| OUT-002 | True balanced stereo XLR | Both legs active differential or transformer secondary | Confirmed intent; topology TBD | Leg amplitude/phase/impedance, CMRR |
| OUT-003 | RCA/XLR selection | Simultaneous operation not required | Confirmed | Switching and transient tests |
| OUT-004 | Separate RCA and XLR tube stages | Preferred first architecture | Confirmed preference | Architecture comparison |
| OUT-005 | No headphone output | Excluded | Confirmed | Scope review |
| PERF-001 | Nominal output | 2 V RMS | Original target; conditions TBD | Measurement |
| PERF-002 | Maximum output | ≥5 V RMS | Original target; frequency/load/THD TBD | Measurement |
| PERF-003 | Output impedance | ≤300 Ω | Original target; frequency span TBD | Measurement |
| PERF-004 | Minimum load | 10 kΩ | Original target; applies to outputs TBD | Load test |
| PERF-005 | THD | ≤0.01% | Original target; test conditions TBD | Measured THD with analyzer |
| PERF-006 | Frequency range | 20 Hz–20 kHz | Original target; flatness TBD | Swept response |
| PERF-007 | Flatness ±0.2 dB | Deep Research suggestion | Proposed; approval required | Swept response |
| PERF-008 | THD+N <0.05% at 1 V RMS | Deep Research suggestion | Proposed; does not supersede PERF-005 | Analyzer measurement |
| PERF-009 | SNR >90 dB | Deep Research suggestion | Proposed; reference and bandwidth TBD | Noise measurement |
| PERF-010 | Crosstalk ≤−80 dB | Deep Research suggestion | Proposed | Crosstalk measurement |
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

## Open requirements requiring user approval

1. Final performance conditions for THD, THD+N, SNR, crosstalk and frequency flatness.
2. Whether the original THD ≤0.01% target is mandatory across all output levels or at a defined nominal point.
3. MM capacitance and MC loading range.
4. Cartridge sensitivity range and resulting MM/MC gain targets.
5. Output loading and whether 10 kΩ is the only required load.
6. Whether proposed performance targets from Deep Research are adopted.
7. Market/jurisdiction and product conformity route.
8. Whether separate PHONO rectifier or transformer is justified after analysis.

Do not mark any requirement Verified without the linked evidence and review record.
