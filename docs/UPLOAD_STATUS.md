# Repository upload status

Audit updated: 30 December 2026.

## Present in GitHub

- Project overview, citation metadata, licence, dataset provenance and publication declarations.
- Python experiment scripts and direct dependency requirements.
- Transitive dependency lock captured from successful CI run 52586504513.
- NASA C-MAPSS FD001 files and checksum manifests.
- Historical root-level outputs and authoritative compact result snapshot in results_52586504513/.
- Reproducibility and reference-audit documentation.
- Earlier archived Word/PDF manuscript binaries. These are not the latest final-submission copies.

## Verified

- Run 52586504513 completed successfully on a pull-request merge ref; all dependency, compile, benchmark, extended-validation, repeated-validation and artifact-upload steps passed.
- Artifact ID 18172607054 was downloaded and inspected. Its ZIP SHA-256 was independently recomputed and matches GitHub's digest: 027555b71ccdf6c8013ca576ea9e52a392c935399ab4f3d7141d319537902f24.
- The artifact contains 16 files, including three fitted model files, prediction-level outputs, replay state and validation results.
- Dataset hashes in the run metrics match the repository manifests.
- The main README and reproducibility status have been updated to distinguish authoritative fresh results from older root-level outputs.
- The workflow has been updated to run on main pushes and use requirements-lock.txt.

## Not yet complete

- A post-update final-main workflow run has not yet been confirmed and inspected.
- A separate clean-machine reproduction remains outstanding.
- The local final-submission DOCX/PDF have not yet replaced the archived GitHub manuscript binaries; exact binary upload verification remains pending.
- Journal-specific formatting and a final target-journal check remain pending.
- No TwinMaint-IoT software release or software DOI has been created.

## Important DOI distinction

DOI 10.5281/zenodo.15346912 identifies the NASA C-MAPSS dataset. It is not a DOI for TwinMaint-IoT software. A software DOI should be minted only after the remaining release gates are closed.
