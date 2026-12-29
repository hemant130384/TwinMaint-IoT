# TwinMaint-IoT

**Manuscript:** *A Digital-Twin-Oriented Predictive Maintenance Framework for Industrial IoT: A Benchmark Evaluation Using NASA C-MAPSS FD001*

This repository is the reproducibility companion for an offline predictive-maintenance research prototype evaluated on the NASA C-MAPSS FD001 benchmark.

## Manuscript

- [Manuscript (Word)](TwinMaint-IoT%20Manuscript.docx)
- [Manuscript (PDF)](TwinMaint-IoT%20Manuscript.pdf)

These repository manuscript files are the currently archived versions. A separately revised manuscript is under editorial and experimental reconciliation and has not yet replaced these files.

## Scope and limitations

The digital-twin architecture is proposed; this work does not claim a fully operational digital twin, live physical-asset synchronisation, two-way control, live telemetry integration, or field-validated maintenance deployment.

## Evaluation protocols

The repository reports distinct protocols: the original 80/10/10 calibration and alert analysis, the common-split 80/20 three-model comparison, five-fold engine-grouped validation, the separate 70/10/20 calibration sensitivity, and three repeated engine-group holdouts. Results from these protocols must not be pooled. Extra Trees is selected using validation MAE in the three-model comparison; official test metrics are descriptive and are not used to re-select the model.

In the 70/10/20 sensitivity, the 10-engine partition is auxiliary validation only. It is reported descriptively and is not used for hyperparameter tuning or model selection. The official FD001 test set contains 100 test engines and is evaluated at each engine's terminal observed snapshot. Calibration results are exploratory; the resulting intervals are wide and benchmark coverage is not a deployment guarantee.

## Reproducibility status

The pinned-dependency GitHub Actions run [52575273897](https://github.com/hemant130384/TwinMaint-IoT/actions/runs/52575273897) completed successfully, including compilation, the three-model FD001 benchmark, five-fold grouped validation, the separate 70/10/20 calibration sensitivity, three repeated engine-group holdouts, and experiment-output artifact upload. The archived artifact is available from that run page. The direct Python dependencies are pinned; transitive dependency locking and a separate clean-machine reproduction have not been completed.

The dataset SHA-256 values were independently recomputed from the repository files and match both checksum manifests. The manuscript files currently in the repository have not been replaced by the separately revised local manuscript. CI demonstrates successful execution in the recorded GitHub-hosted environment; it is not independent external validation, proof of deployment performance, or evidence of a fully operational digital twin.

## Dataset

NASA C-MAPSS FD001 is a simulated turbofan run-to-failure benchmark, not live engine telemetry. The FD001 data files (`train_FD001.txt`, `test_FD001.txt`, `RUL_FD001.txt` and `readme.txt`) are stored in the repository root; dataset provenance and SHA-256 checksums are documented in the repository. Primary dataset record: https://doi.org/10.5281/zenodo.15346912. Reuse is subject to the source dataset terms.

## Repository contents

- **Manuscript:** Word and PDF files currently archived in the repository.
- **Dataset:** NASA C-MAPSS FD001 files and checksums.
- **Code:** Python scripts and `requirements.txt`.
- **Results:** benchmark metrics, predictions, validation outputs and diagnostic files.
- **Documentation:** data provenance, reproducibility status, reference-verification notes and publication declarations.

## Citation

See [CITATION.cff](CITATION.cff) for the software/repository citation metadata. Cite the NASA C-MAPSS dataset record (DOI: 10.5281/zenodo.15346912) where appropriate. This is the dataset DOI, not a DOI for a TwinMaint-IoT software release.

## License

The [MIT License](LICENSE) applies only to original source-code files authored for this project, as specified in the license file. It does not license the manuscript, NASA dataset, third-party materials, figures or other research outputs. Those remain subject to their respective terms.
