# TwinMaint-IoT

**Manuscript:** *A Digital-Twin-Oriented Predictive Maintenance Framework for Industrial IoT: A Benchmark Evaluation Using NASA C-MAPSS FD001*

This repository is the reproducibility companion for an offline predictive-maintenance research prototype evaluated on NASA C-MAPSS FD001.

## Manuscript

The final-submission Word and PDF manuscripts are now present at the repository root. Their uploaded Git blobs were checked against the locally finalized files and match byte-for-byte:

- `TwinMaint-IoT Manuscript.docx` — SHA-256 `804e39854efa3040d14e447332336a2ed69b84ebee4079706c0e8c3f00d5ea46`
- `TwinMaint-IoT Manuscript.pdf` — SHA-256 `6150bf990cbe59c660ce488dc84b24fbc8e31cb6bfd5ba57585d0550c416ee94`

The repository copies are the final-submission versions; journal-specific formatting remains for the target-journal stage.

## Scope and limitations

The digital-twin architecture is proposed; the implemented work is an offline predictive-maintenance prototype. It does not claim live telemetry ingestion, physical-asset synchronisation, two-way control, or field-validated maintenance deployment.

## Evaluation protocols

The repository reports distinct protocols: the historical 80/10/10 Extra Trees calibration and alert analysis; the common-split 80/20 three-model comparison; five-fold engine-grouped validation; the separate 70/10/20 calibration sensitivity; and three repeated engine-group holdouts. Results from these protocols must not be pooled. Extra Trees is selected using validation MAE in the three-model comparison; official test metrics are descriptive and are not used to re-select the model.

In the 70/10/20 sensitivity, the 10-engine partition is auxiliary validation only and is not used for tuning or model selection. The official FD001 test set contains 100 truncated test engines and is evaluated at each engine's terminal observed snapshot. Calibration intervals are wide; benchmark coverage is not a deployment guarantee.

## Authoritative experiment record

The compact result snapshot in `results_52586504513/` records the initial fresh experiment outputs. The final-main locked verification is run [52711981779](https://github.com/hemant130384/TwinMaint-IoT/actions/runs/52711981779), which completed successfully on 30 December 2026. A separate clean-environment reproduction on a fresh GitHub-hosted Ubuntu 26.04 VM also passed: [run 52717758883](https://github.com/hemant130384/TwinMaint-IoT/actions/runs/52717758883). Its artifact ZIP SHA-256 was independently recomputed and matched GitHub's recorded digest. Detailed provenance and protocol distinctions are documented in `docs/RESULTS_RECONCILIATION_2026-12-30.md` and `docs/CLEAN_ENVIRONMENT_REPRODUCTION_2026-12-30.md`.

Older root-level metric and prediction files are retained as historical outputs and must not be substituted for the fresh result snapshot.

## Reproducibility

Direct dependencies are listed in `requirements.txt`; `requirements-lock.txt` records the complete transitive package versions captured from the successful CI environment. Both the final-main locked run and the separate clean-environment reproduction passed. This supports computational reproducibility in the documented GitHub-hosted environment, not external research-group replication, cross-platform validation or industrial validation.

## Dataset

NASA C-MAPSS FD001 is simulated turbofan run-to-failure data, not live engine telemetry. The repository includes `train_FD001.txt`, `test_FD001.txt`, `RUL_FD001.txt` and `readme.txt`. SHA-256 checksums are recorded in `DATA_SHA256SUMS.txt` and `NASA_CMAPSS_FD001_DATA_SHA256SUMS.txt`. Primary dataset record: https://doi.org/10.5281/zenodo.15346912. Reuse is subject to the source dataset terms.

## Citation and licence

See `CITATION.cff` for repository citation metadata. DOI `10.5281/zenodo.15346912` identifies the NASA dataset, not TwinMaint-IoT software. The MIT License applies only to original source-code files authored for this project; it does not license the manuscript, NASA dataset, third-party materials, figures or other research outputs.
