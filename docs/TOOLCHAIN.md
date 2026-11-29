# Engineering Toolchain

## Purpose

Provide small, reviewable, reproducible tools that support project requirements and engineering rules. Tools are implementation aids; their existence or successful execution does not itself verify a design requirement or pass a project gate.

## Proposed roadmap

| Tool | Purpose | Status |
|---|---|---|
| SPICE Model Manager | Inventory model declarations, pin tokens, dependencies, checksums and structural diagnostics | Stage 1 implemented; electrical validation fixtures scaffolded, no model validated |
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

### Electrical validation fixture scaffold

The validation package contract is defined in `models/validation/README.md`, with a machine-readable blank template in `models/validation/fixture.template.json`. This is documentation/scaffolding only: it does not select a tube, vendor a third-party model, run LTspice, or validate electrical behavior.

The next model-specific step is blocked until a candidate tube/model is explicitly selected and its immutable source revision, license/use conditions, exact manufacturer datasheet curves and intended operating region are available. Each fixture must record subcircuit name and pin order, test circuit, bias conditions, simulator/version, analysis directives, reference-data provenance, comparison method and quantitative acceptance criteria. Keep electrical model validation separate from parser unit tests.

## Reproducibility rules

- Prefer standard-library tools unless a dependency materially improves correctness.
- Record tool version, inputs, outputs and exit status.
- Never overwrite upstream model files.
- Keep generated reports distinct from source inputs and validation evidence.
- Passing unit tests validate only software behavior covered by those tests; they do not validate tube physics or hardware safety.
