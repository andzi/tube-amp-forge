# SPICE Model Manager — Stage 1

A Python-standard-library utility for static inventory and basic structural checks of SPICE model files. It does not execute LTspice/ngspice, validate model equations, establish electrical accuracy, or modify source files.

## Requirements

- Python 3.10 or newer
- No third-party packages

## Run

From the repository root:

    python tools/spice-model-manager/model_manager.py models/upstream --json-out models/reports/inventory.json --markdown-out models/reports/inventory.md --strict

Run tests:

    python -m unittest discover -s tools/spice-model-manager/tests -v

## What it records

- SHA-256 and byte size for each recognized model file
- .SUBCKT names and declared pin tokens
- .MODEL names and model types
- .INCLUDE, .INC, and .LIB file references
- Structural diagnostics: missing/orphan/mismatched .ENDS, duplicate declarations, unresolved include paths

Recognized extensions: .cir, .lib, .mod, .model, .sp, .spi, .spice, .sub.

## Parser limitations

SPICE dialects differ. This first version is a conservative static scan. It does not fully parse parameter expressions, nested library sections, conditional directives, encrypted models, every continuation/comment convention, or all simulator-specific syntax. A reported pin list is the token sequence in the .SUBCKT declaration; it is not reconciled with a schematic symbol's pin order. Review parser output before using it in a schematic.

Include resolution checks paths relative to the including file and selected model root. It does not expand environment variables or simulator search paths. .LIB section-selection syntax may be interpreted as a file reference; review such warnings manually.

## Evidence status

Output is a static inventory, not a model validation report. Electrical validation is separate: inspect the exact subcircuit and pin mapping, run controlled test fixtures with a recorded simulator version, and compare simulated characteristics with applicable manufacturer data over the intended operating region. Tube production spread, ageing, noise and microphonics are not established by this tool.

The manager reads files only. It never rewrites, normalizes, or patches upstream model files.
