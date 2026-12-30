# Repository upload status

Audit updated: 30 December 2026.

## Present in GitHub

- Project overview, citation metadata, licence, dataset provenance and publication declarations.
- Python experiment scripts, direct requirements and transitive dependency lock.
- NASA C-MAPSS FD001 files and checksum manifests.
- Historical root-level outputs and compact fresh result snapshot in `results_52586504513/`.
- Reproducibility and reference-audit documentation.
- Final-submission Word/PDF manuscript binaries at repository root.

## Verified

- Initial fresh PR run 52586504513 passed and its artifact ZIP hash was independently verified.
- Final-main run [52711981779](https://github.com/hemant130384/TwinMaint-IoT/actions/runs/52711981779) completed successfully using `requirements-lock.txt`.
- Separate clean-environment reproduction [52717758883](https://github.com/hemant130384/TwinMaint-IoT/actions/runs/52717758883) passed on a fresh GitHub-hosted Ubuntu 26.04 VM. Its artifact was downloaded and independently SHA-256 verified.
- Clean-runner experiment summaries and dataset hashes match the authoritative main run to reported precision.
- The final-submission DOCX/PDF are present in GitHub and their Git blob identifiers match the locally finalized files byte-for-byte. Local SHA-256 values are recorded in `docs/REPRODUCIBILITY_STATUS.md`.
- README and reproducibility documentation identify the uploaded manuscripts as final-submission copies and preserve the prototype limitations and distinct experiment protocols.

## Remaining release gates

- Create and verify a versioned GitHub software release with the intended release assets.
- Archive that release through Zenodo and verify the resulting software DOI and metadata.
- Journal-specific formatting and final target-journal compliance remain pending until a journal is selected.

## Important DOI distinction

DOI `10.5281/zenodo.15346912` identifies the NASA C-MAPSS dataset. It is not a DOI for TwinMaint-IoT software. No TwinMaint-IoT software DOI has yet been created.
