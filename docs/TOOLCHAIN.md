# Engineering Toolchain

## Purpose

Provide small, reviewable, reproducible tools that support project requirements and engineering rules. Tools are implementation aids; their existence or successful execution does not itself verify a design requirement or pass a project gate.

## Proposed roadmap

| Tool | Purpose | Status |
|---|---|---|
| SPICE Model Manager | Inventory model declarations, pin tokens, dependencies, checksums and structural diagnostics | Stage 1 implemented; electrical validation not implemented |
| SPICE Runner | Execute controlled LTspice jobs and archive simulator version, netlist, directives, logs and raw data | Proposed |
| SPICE Regression | Compare simulation outputs with explicit numerical acceptance criteria and baselines | Proposed |
| Design Calculator | Reusable, unit-aware calculations for tube stages, B+ supplies, heaters and RIAA networks | Proposed |
| Project Audit | Check document links, requirement IDs, decision status and artifact traceability | Proposed |

## SPICE Model Manager — current scope

See the tool README at ../tools/spice-model-manager/README.md. Stage 1 is a standard-library Python static scanner. It reads model files and emits JSON/Markdown inventory reports. It does not execute a simulator, parse every SPICE dialect, or assess electrical accuracy.

### Model source control

- Third-party sources remain byte-preserved under models/upstream/ after license and provenance review.
- Record immutable upstream commit/tag, retrieval date, original URL, license status, file checksum, simulator compatibility, model name and pin order in a manifest.
- Project-authored or adapted models belong under models/local/; document every change and retain the upstream original.
- Validation fixtures and datasheet comparisons belong under models/validation/.
- Do not use a model in design sign-off until its pin mapping and intended operating region have been reviewed against relevant manufacturer data.

### Next engineering increment

Build model-specific validation fixtures only after selecting candidate models and collecting exact manufacturer datasheet curves/tables. Each fixture must record subcircuit name and pin order, test circuit, bias conditions, simulator/version, analysis directives, expected data source and comparison method. Keep electrical model validation separate from parser tests.

## Reproducibility rules

- Prefer standard-library tools unless a dependency materially improves correctness.
- Record tool version, inputs, outputs and exit status.
- Never overwrite upstream model files.
- Keep generated reports distinct from source inputs and validation evidence.
- Passing unit tests validate only software behavior covered by those tests; they do not validate tube physics or hardware safety.
