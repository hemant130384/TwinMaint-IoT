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
- Final-main run [52711981779](https://github.com/hemant130384/TwinMaint-IoT/actions/runs/52711981779) completed successfully using `requirements-lock.txt`.
- Separate clean-environment reproduction [52717758883](https://github.com/hemant130384/TwinMaint-IoT/actions/runs/52717758883) passed on a fresh GitHub-hosted Ubuntu 26.04 VM. Its artifact was downloaded and independently SHA-256 verified.
- Clean-runner experiment summaries and dataset hashes match the authoritative main run to reported precision.
- README, results reconciliation and reproducibility status distinguish the fresh results from historical outputs and accurately document the clean-environment reproduction.

## Remaining release gates

- The final-submission DOCX/PDF have not yet replaced the archived GitHub manuscript binaries; exact binary upload verification remains pending.
- Journal-specific formatting and a final target-journal check remain pending.
- No TwinMaint-IoT software release or software DOI has been created.

## Important DOI distinction

DOI `10.5281/zenodo.15346912` identifies the NASA C-MAPSS dataset. It is not a DOI for TwinMaint-IoT software. A software DOI should be minted only after the final manuscript binaries are replaced and the release contents are verified.
