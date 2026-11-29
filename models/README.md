# SPICE model storage policy

- upstream/ is reserved for byte-preserved third-party model sources after provenance and license review.
- local/ is reserved for project-authored models and explicitly documented adaptations. Never silently edit an upstream copy.
- manifests/ holds source provenance, immutable upstream revisions, checksums, license status, simulator compatibility and pin-order metadata.
- validation/ holds model-specific test fixtures, datasheet comparisons and validation reports.
- Generated inventory reports belong in reports/ and are not electrical validation evidence.

No third-party model is vendored in this initial tooling increment. The Koren source is identified in docs/RESEARCH_NOTES.md; record its exact upstream commit and review license/use conditions before copying it into upstream/.
