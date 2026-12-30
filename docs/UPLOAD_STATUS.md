# Repository upload status

Audit updated: 30 December 2026.

## Present in GitHub

- Project overview, citation metadata, licence, dataset provenance and publication declarations.
- Python experiment scripts, direct requirements and transitive dependency lock.
- NASA C-MAPSS FD001 files and checksum manifests.
- Historical root-level outputs and compact fresh result snapshot in `results_52586504513/`.
- Reproducibility and reference-audit documentation.
- Earlier archived Word/PDF manuscript binaries. These are not the latest final-submission copies.

## Verified

- Initial fresh PR run 52586504513 passed and its artifact ZIP hash was independently verified.
- Final-main run [52711981779](https://github.com/hemant130384/TwinMaint-IoT/actions/runs/52711981779) completed successfully using `requirements-lock.txt`. Dependency installation, runtime capture, compilation, main benchmark, extended validation, repeated group validation and artifact upload all passed.
- Main-run artifact ID 18224023692 was downloaded and inspected. Its ZIP SHA-256 was independently recomputed and matches GitHub's digest: `e7ba958d0bbbcccbf5a6623426803d7b7e893763719badf228916985c9b4244c`.
- Main-run metrics reproduce the authoritative manuscript metrics to the reported precision. Dataset hashes match the repository manifests.
- README and reproducibility documentation distinguish authoritative fresh results from older root-level outputs.
- Workflow now runs on main pushes and relevant pull requests using the complete captured dependency lock.

## Not yet complete

- **Completed:** fresh-runner clean-environment reproduction [52717758883](https://github.com/hemant130384/TwinMaint-IoT/actions/runs/52717758883) passed all experiment stages. Artifact ID 18227810206; SHA-256 independently verified. Results and dataset hashes match the authoritative main run. Detailed evidence: `docs/CLEAN_ENVIRONMENT_REPRODUCTION_2026-12-30.md`.
- The local final-submission DOCX/PDF have not yet replaced the archived GitHub manuscript binaries; exact binary upload verification remains pending.
- Journal-specific formatting and a final target-journal check remain pending.
- No TwinMaint-IoT software release or software DOI has been created.

## Important DOI distinction

DOI `10.5281/zenodo.15346912` identifies the NASA C-MAPSS dataset. It is not a DOI for TwinMaint-IoT software. A software DOI should be minted only after the remaining release gates are closed.
