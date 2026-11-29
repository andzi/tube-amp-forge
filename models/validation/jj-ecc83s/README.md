# JJ ECC83S — provisional model validation case

**Status:** fixture prepared; not simulated; model not validated; ECC83S is not selected for the preamplifier.

## Objective and scope

Compare the Koren library's `JJ-ECC83S` triode subcircuit against the six resistance-coupled operating conditions published in the JJ ECC83S datasheet. This is a first DC check only. It does not validate AC gain, distortion, noise, microphonics, production spread, ageing or suitability in any Tube Amp Forge stage.

## Sources and provenance

- JJ Electronic product page: https://www.jj-electronic.com/en/ecc83s-12ax7-7025
- Datasheet copy used to transcribe the operating-condition table: https://www.r-type.org/pdfs/ecc83s.pdf. The PDF identifies JJ Electronic and carries the jj-electronic.com footer, but it is third-party hosted. Obtain and archive the current PDF directly from JJ before treating the transcription as controlled primary-source data.
- Koren source file: https://raw.githubusercontent.com/smalcolmbrown/Koren_Tubes/b54650c15166ca2fec7f7f1b906d89a1c2fbfe26/Koren_Tubes_25.cir
- Immutable upstream commit: `b54650c15166ca2fec7f7f1b906d89a1c2fbfe26`
- Upstream file Git blob SHA: `75f17b3a77f0b7cf6efec28ce12f81a0aa60402b`
- Upstream repository license: CC0 1.0 Universal (`LICENSE` at the pinned commit). The derived file contains only the `TRIODE` and `JJ-ECC83S` subcircuits extracted verbatim; unrelated library sections, including separately attributed third-party material, are omitted.
- The upstream README states that development of Koren_Tubes_25.cir ended in June 2025 and it has been superseded by SuusiTubes.Net. This legacy model is therefore used only as the specifically supplied candidate, not presumed to be the best current model.

## Model inspection

- Subcircuit: `JJ-ECC83S`
- Pin order: Plate, Grid, Cathode (`P G C`)
- Parameters: `MU=98.32 EX=1.456 KG1=1722.8 KP=749.41 KVB=131.2 VCT=0.50 RGI=2000 CCG=2.3p CGP=2.4p CCP=0.9p`
- Dependency: generic Koren `TRIODE` subcircuit and its diode model `DX`

The model comment calls the device “AKA 12AX7A 7025”. This is the model author's equivalence description, not independent proof of JJ production-specific accuracy.

## Datasheet reference operating points

See `reference_operating_points.csv`. The table gives supply voltage, plate resistor, grid-leak resistor, cathode resistor and anode current for three operating conditions at each of 250 V and 400 V.

Derived quantities use:

- `Va = Ub - Ia × Ra`
- `Vk ≈ Ia × Rk`

The cathode-voltage estimate assumes grid current is negligible at the listed negative-grid operating point. It is a derived check, not an additional datasheet value.

## Test fixture

`dc_operating_points.cir` contains six independent test cells and an `.op` directive. It references the extracted model file in this directory.

**Not run:** no LTspice executable is available in this repository workflow. Netlist syntax, convergence and output extraction must be verified with the declared LTspice version before results are accepted. Do not report any model error or pass/fail until the run is actually performed.

## Acceptance criteria — intentionally open

Do not invent a tolerance for the datasheet table. Before running comparisons:

1. Obtain the controlled JJ PDF and confirm the table values/revision.
2. Establish rounding/precision and any stated manufacturer tolerances.
3. Define numerical acceptance criteria that account for the model's intended fit and datasheet value precision.
4. Compare simulated anode current and node voltages at all six points.
5. Separately digitize the plate-characteristic curves over a useful operating region and compare current-vs-voltage curves; a six-point operating table alone is insufficient to validate the model broadly.

## Known limitations

- No LTspice simulation or electrical validation has been performed.
- No graph data has yet been digitized.
- The reference PDF is third-party hosted pending retrieval of the current manufacturer PDF.
- The Koren model's parameter fit, provenance and accuracy have not been independently audited beyond inspecting its subcircuit declaration.
- The model does not establish real-tube noise, microphonics, production spread, ageing, heater-cathode leakage, warm-up or fault behavior.
- This is not a circuit-stage design or component selection.
