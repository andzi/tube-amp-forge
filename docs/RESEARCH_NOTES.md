# Research Notes and Technical Caveats

## Provenance

This baseline incorporates:
- The user's Lithuanian `MASTER_PROMPT.md`.
- The Library artifact “English Translation of the Master Prompt”, which contains the Deep Research critique and recommendations.
- Additional safety-source review performed while preparing this repository baseline.

The original prompt is the authority for user intent. The Deep Research report is an engineering review, not an approval record. Its suggested numerical values remain proposals unless explicitly confirmed in `REQUIREMENTS.md`.

## High-value findings from Deep Research

1. **Balanced XLR needs a precise definition.** Do not confuse a true differential output with an impedance-balanced output. Evaluate an active dual-leg driver or an output transformer.
2. **Performance targets need test conditions.** Frequency response, THD, THD+N, SNR, crosstalk, output impedance and maximum output are meaningless without defined source, load, bandwidth, frequency, level and measurement method.
3. **Phono loading/gain must be explicit.** 47 kΩ and a capacitance value for MM, and a defined MC load and gain/noise strategy, are needed. Values suggested in the report are starting points, not user-approved constraints.
4. **Tube rectifier design needs datasheet-specific checks.** Rectifier voltage drop, current, first capacitor, peak current, transformer regulation, heater load and startup conditions must be checked together.
5. **Heater referencing is topology-dependent.** Evaluate AC/DC heating, center tap or artificial center tap, elevation and heater-to-cathode limits for each tube.
6. **Protection and stored energy need explicit design.** Muting, DC detection, bleeders, discharge time, accessible test points and service procedure should be specified and fault-reviewed.
7. **Grounding/EMC is physical.** LTspice does not model all magnetic coupling, layout parasitics, shield currents or chassis effects.
8. **Tube models have limitations.** Cross-check against manufacturer curves; do not assume default models accurately predict noise, distortion, tube spread or ageing.
9. **Monte Carlo scope must be honest.** Passive R/C tolerance sweeps do not automatically represent tube parameter variation.
10. **AI/tool capability boundaries matter.** Never claim access to local drives, physical hardware, actual measurements, or simulations unless performed and verified.

## Additional safety-source review

- IEC 62368-1:2023 is a relevant candidate safety standard for audio/video and ICT equipment. Applicability, national adoption and conformity route must be determined for the actual product and market. The standard's insulation and stored-energy requirements depend on detailed construction and working conditions; no universal PCB spacing value should be copied.
- Tube equipment may retain hazardous capacitor voltage after power is removed. Bleeders are not a substitute for an approved discharge procedure and voltage measurement.

## Source register

| Source | Use | Notes |
|---|---|---|
| IEC 62368-1:2023, Audio/video, information and communication technology equipment — Part 1: Safety requirements | Candidate product safety framework | Obtain the licensed applicable edition/adoption; qualified review required |
| EVATCO, “Safety” | Practical warning about lethal B+ and stored charge | Secondary practical guidance; not a standard |
| Original Lithuanian MASTER_PROMPT.md | User requirements and constraints | Preserve original intent |
| English Translation of the Master Prompt (Deep Research artifact) | Critique, options, workflow and technical caveats | Recommendations require approval |

Web references reviewed during this revision:
- IEC 62368-1:2023 search record: https://citationregulator.vofoxsolutions.com/iec/120
- Practical tube-amplifier safety guidance: https://www.evatco.com.au/safety/

Do not treat the web pages above as substitutes for the licensed standard or manufacturer datasheets.
