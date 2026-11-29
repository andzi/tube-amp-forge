# JJ ECC83S — provisional model validation case

**Status:** manufacturer-hosted datasheet checked; six reference conditions confirmed; fixture not simulated; model not validated; ECC83S is not selected for the preamplifier.

## Objective and scope

Compare the Koren library's `JJ-ECC83S` triode subcircuit against the six resistance-coupled operating conditions published in the JJ ECC83S datasheet. This is a first DC check only. It does not validate AC gain, distortion, noise, microphonics, production spread, ageing or suitability in any Tube Amp Forge stage.

## Primary manufacturer source — confirmed

- JJ Electronic ECC83S product page: https://www.jj-electronic.com/en/ecc83s-12ax7-7025
- PDF linked by the product page and hosted on JJ's own domain: https://www.jj-electronic.com/images/stories/product/preamplifying_tubes/pdf/ecc83s.pdf
- The manufacturer-hosted PDF was opened and its complete extracted text/graph descriptions inspected on 2026-11-29. The PDF itself does not show a document revision identifier or publication date in the extracted content; therefore this confirms the currently linked manufacturer document, not a separately identified datasheet revision.
- The six operating-condition entries in the PDF match the project's existing transcription exactly. The earlier third-party PDF is no longer needed as the reference authority.
- The PDF was inspected through the web document reader. A binary copy could not be retrieved into the repository workspace in this run, so no local PDF archive or PDF SHA-256 is claimed. Preserve the direct JJ URL as the primary source; archive the binary and record its SHA-256 when repository-side retrieval is available.

## Model source and provenance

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

## Confirmed datasheet operating conditions

The JJ-hosted PDF's “Operating Characteristics — Resistance-coupled amplifier cathode grid bias” table is arranged in six columns. Reading left to right, the exact entries are:

| Case | Ub (V) | Ra (kΩ) | Rg (kΩ) | Rk (kΩ) | Ia (mA) |
|---:|---:|---:|---:|---:|---:|
| 1 | 250 | 47 | 150 | 1.2 | 1.18 |
| 2 | 400 | 47 | 150 | 0.68 | 2.45 |
| 3 | 250 | 100 | 330 | 1.5 | 0.86 |
| 4 | 400 | 100 | 330 | 0.82 | 1.72 |
| 5 | 250 | 220 | 680 | 2.7 | 0.48 |
| 6 | 400 | 220 | 680 | 1.2 | 1.02 |

**Result:** all six values in `reference_operating_points.csv` are confirmed against the JJ-hosted manufacturer PDF. No corrections to the six transcribed supply, resistor or anode-current values are required.

Derived quantities in the CSV use:

- `Va = Ub - Ia × Ra`
- `Vk ≈ Ia × Rk`

| Case | Va derived (V) | Vk derived (V) |
|---:|---:|---:|
| 1 | 194.54 | 1.416 |
| 2 | 284.85 | 1.666 |
| 3 | 164.00 | 1.290 |
| 4 | 228.00 | 1.4104 |
| 5 | 144.40 | 1.296 |
| 6 | 175.60 | 1.224 |

The cathode-voltage estimate assumes negligible grid current at the listed negative-grid operating point. These are arithmetic derivations from the published table, not additional manufacturer-published voltages. They use the displayed anode-current precision; the datasheet gives no tolerance for these table values.

## Test fixture

`dc_operating_points.cir` contains six independent test cells and an `.op` directive. It references the extracted model file in this directory.

**Not run:** no LTspice executable is available in this repository workflow. Netlist syntax, convergence and output extraction must be verified with the declared LTspice version before results are accepted. Do not report any model error or pass/fail until the run is actually performed.

## Acceptance criteria — intentionally open

Before running comparisons:

1. Record the datasheet's displayed precision (now confirmed) and determine whether JJ publishes additional tolerances or test conditions elsewhere.
2. Define numerical acceptance criteria that account for the model's intended fit and datasheet value precision; do not invent a tolerance.
3. Compare simulated anode current and node voltages at all six points.
4. Separately digitize the plate-characteristic curves over a useful operating region and compare current-vs-voltage curves; a six-point operating table alone is insufficient to validate the model broadly.

## Known limitations

- No LTspice simulation or electrical validation has been performed.
- No graph data has yet been digitized.
- The manufacturer-hosted PDF has no revision/date identifier visible in the inspected document text; its binary is not yet archived in this repository.
- The Koren model's parameter fit, provenance and accuracy have not been independently audited beyond inspecting its subcircuit declaration.
- The model does not establish real-tube noise, microphonics, production spread, ageing, heater-cathode leakage, warm-up or fault behavior.
- This is not a circuit-stage design or component selection.
