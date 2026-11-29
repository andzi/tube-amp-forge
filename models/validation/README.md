# Electrical model validation fixtures

This directory defines the evidence package required before a SPICE tube model is used for design decisions. No tube type or model is selected by this template.

## Required contents for each validated model

Create a dedicated subdirectory named for the model and revision. Preserve:

1. Exact upstream model file, byte-for-byte, with source URL, immutable commit/tag, retrieval date, license/use review and SHA-256.
2. Model declaration name, exact subcircuit pin order, dependencies and simulator compatibility.
3. Manufacturer datasheet title, revision/date, source URL and the exact curves/tables digitized or transcribed. Retain the source image/page and transcription method.
4. Test fixture schematic/netlist and explicit test conditions.
5. Simulator name/version, directives, options, timestep/tolerances, logs and raw data.
6. Comparison script, tolerances, plots and a machine-readable result.
7. Review note stating the validated operating region and known limitations.

## Validation sequence

- Confirm model provenance and permitted use before copying it into the repository.
- Inspect the subcircuit definition and pin mapping; independently cross-check against the datasheet pinout.
- Establish datasheet test conditions and transcribe reference data with units.
- Run DC operating-point and characteristic-curve comparisons before AC/transient work.
- Compare only like-for-like conditions. Account for datasheet graph-reading uncertainty and stated tube tolerances.
- Define quantitative acceptance criteria before examining results; report absolute and relative errors.
- Test the intended operating region, not merely one convenient point.
- Record any model edits as a separate derived model; never modify the upstream original.

## Evidence boundary

A passing fixture supports only the model and operating region actually tested. It does not establish production spread, ageing, noise, microphonics, heater-cathode leakage, warm-up, fault behavior, physical layout behavior or safety compliance. Simulation is not measurement.

The template file `fixture.template.json` is a schema example, not a completed validation record.