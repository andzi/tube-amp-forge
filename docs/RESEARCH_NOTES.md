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


## User-supplied component and simulation references (reviewed 2026-11-29)

### JJ Electronic — official vacuum-tube catalog and datasheets

Primary manufacturer reference:
- Catalog: https://www.jj-electronic.com/en/vacuum-tubes
- Preamplifying tubes: https://www.jj-electronic.com/en/preamplifying-tubes
- Rectifying tubes: https://www.jj-electronic.com/en/download/114-rectifying-tubes

The catalog identifies candidate small-signal/driver families including ECC81/12AT7, ECC82/12AU7, ECC83S/12AX7, ECC83MG, 5751, 12BH7-A, ECC802S, ECC803S, ECC832, E88CC/6922/6DJ8, ECC99, EF806S, 6SL7, 6SN7 and 12AY7. Rectifier families listed include 5Y3S, 5U4GB, GZ34S/5AR4 and EZ81/6CA4.

Manufacturer datasheet examples extracted for engineering reference (not selections):
- **ECC83S / 12AX7:** heater 6.3/12.6 V, 300/150 mA; limiting values include anode voltage 300 V, anode dissipation 1 W, cathode current 8 mA and heater-cathode voltage 180 V. Typical data point: Ua=250 V, Ug=-2 V, Ia=1.2 mA, gm=1.6 mA/V, ra=62.5 kΩ, μ=100. These are tube data-sheet conditions, not an automatic recommended stage operating point.
- **ECC99:** heater 6.3/12.6 V, 800/400 mA; limiting values include anode voltage 400 V, cathode current 60 mA, heater-cathode voltage 200 V and anode dissipation 3.5 W. Typical data point: Ua=150 V, Ug=-4 V, Ia=18 mA, gm=9.5 mA/V, ra=2.3 kΩ, μ=22. This makes it a possible higher-current driver candidate for later comparison, not an approved choice.
- **GZ34S / 5AR4:** JJ datasheet capacitor-input examples at 50 Hz include 2×300 V secondary, 250 mA DC, 60 µF reservoir, 2×75 Ω series resistance and 330 V DC output; at 2×400 V, 250 mA, 60 µF, 2×125 Ω and 430 V DC; higher-voltage examples reduce permissible DC current. The datasheet also lists a 60 µF capacitor-input limit. These tabulated operating points must be read with the complete datasheet conditions and are not a substitute for checking transformer regulation, peak current, surge, startup, mains tolerance and actual load.
- **5Y3S:** JJ datasheet capacitor-input examples include 350 V per plate with 20 µF, 50 Ω, 125 mA DC and 360 V DC output; and 500 V per plate with 10 µF, 140 Ω, 84 mA and 560 V DC output. These are examples under stated conditions, not a generic rectifier-drop rule.

Use JJ's individual, current manufacturer datasheet for every candidate tube. Record document revision/date, heater arrangement, pinout, limiting values, characteristic curves and the exact operating conditions used. Catalog descriptions such as “low noise” or “low microphonic” are manufacturer product claims, not quantified project acceptance evidence. Verify any such property with appropriate data or measurement.

### Koren_Tubes_25.cir — community LTspice/SPICE model library

User-supplied model source:
- GitHub file: https://github.com/smalcolmbrown/Koren_Tubes/blob/main/Koren_Tubes_25.cir
- Raw source: https://raw.githubusercontent.com/smalcolmbrown/Koren_Tubes/main/Koren_Tubes_25.cir

The file identifies Norman Koren's vacuum-tube model work as its foundation and states that newer models were generated using a modified version of Koren's MATLAB solver, with data digitized from datasheets where available. Its revision history includes updates through 2023-12-31. It contains generic tube models as well as JJ-labelled models, including JJ-ECC81, JJ-ECC82, JJ-ECC83S, JJ-ECC802S, JJ-ECC803S, JJ-E88CC, JJ-ECC99, JJ-GZ34S and JJ-5Y3S. This makes it a useful candidate model source for preliminary LTspice work involving possible JJ tubes and the required tube-rectified B+ supply.

Important model-discipline notes:
- A model name matching a JJ tube does not prove that the model accurately represents every production revision, sample, ageing state or operating region.
- The library's own comments state that model accuracy and use are at the user's risk; it also explicitly warns that its 6386 model is poor and should be used at one's own risk. Do not use that 6386 model as a design authority.
- Before using any subcircuit, inspect its exact definition, pin order, dependencies, model equations and provenance. Confirm the subcircuit name and pin mapping against the schematic symbol and simulator netlist.
- Validate the selected model against the relevant JJ datasheet curves at the intended plate, grid and screen conditions. Compare DC transfer/output curves and operating points before trusting transient or AC results.
- The library's triode/pentode models are nonlinear electrical approximations; they do not, by themselves, establish realistic tube noise, microphonics, production spread, ageing, heater-cathode leakage, warm-up behavior, arc/fault behavior or safety compliance.
- Rectifier models are especially important to validate against the manufacturer's load tables and transformer/source impedance. Do not use a model alone to set reservoir capacitance, peak current, transformer VA, surge rating or safe B+.
- Preserve the exact downloaded source file, repository commit SHA, retrieval date, local project copy, simulator version, model include path and any modifications alongside each LTspice project. Do not silently edit the upstream model.

### How these references will be used in Tube Amp Forge

1. JJ's catalog is a **candidate availability and product-family index**. Final electrical decisions must cite the exact manufacturer's datasheet, not the catalog landing page.
2. JJ datasheets will be primary sources for tube ratings, heater requirements, curves and rectifier operating tables when a JJ device is being evaluated.
3. Koren_Tubes_25.cir is a **simulation aid**, not a component specification or proof of circuit performance. Use it only after model-to-datasheet validation.
4. No tube type, rectifier, topology, or component has been selected or approved by adding these references. Tube selection remains open pending requirements, operating-point calculations, availability/cost comparison and verification.



## Blencowe triode-noise paper — user-supplied primary literature (2026-11-30)

Merlin Blencowe, “Noise in Triodes with Particular Reference to Phono Preamplifiers,” Journal of the Audio Engineering Society, Vol. 61, No. 11, pp. 911–916, November 2013. Complete six-page PDF supplied by the user in the project conversation.

Applied to the MM candidate in:
- docs/G2_MM_BLENCOWE_NOISE_SCREEN_REV0_1.md
- analysis/phono/mm_blencowe_noise_screen.py

The paper supplies Eqs. (1)–(7), measured 200 Hz–20 kHz noise data and Table 1 empirical constants for ECC81, ECC82, ECC83, ECC88 and 6J52P. The constants represent averaged historical samples, not current JJ-specific guaranteed data. The ECC83 averaged data use both triodes in parallel; the author states that one section alone is approximately 3 dB noisier. The G2 screen applies this correction to the two single-section ECC83S stages.

The paper's conclusions on optimum anode current, passive loading, microphonics/grid-current trade-offs and heater-voltage effects are literature findings, not project design approvals. The paper does not establish a complete noise floor for this circuit or replace measurements on representative production tubes.
