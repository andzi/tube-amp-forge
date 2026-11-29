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

A provisional JJ ECC83S candidate case now exists under `models/validation/jj-ecc83s/`, with a pinned Koren source revision, CC0 license review, a minimal extracted model, six datasheet operating-point references and an LTspice `.op` testbench. This is a prepared but unrun fixture, not electrical validation. The source library is legacy (upstream says superseded by SuusiTubes.Net); the datasheet table currently comes from a third-party hosted copy and must be confirmed against the current JJ PDF. Next: verify primary datasheet, run with recorded LTspice version, then digitize/compare plate curves. ECC83S is not approved as a project tube.

## Reproducibility rules

- Prefer standard-library tools unless a dependency materially improves correctness.
- Record tool version, inputs, outputs and exit status.
- Never overwrite upstream model files.
- Keep generated reports distinct from source inputs and validation evidence.
- Passing unit tests validate only software behavior covered by those tests; they do not validate tube physics or hardware safety.
