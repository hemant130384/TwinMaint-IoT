# TwinMaint-IoT

**Manuscript:** *A Digital-Twin-Oriented Predictive Maintenance Framework for Industrial IoT: A Benchmark Evaluation Using NASA C-MAPSS FD001*

This repository is the reproducibility companion for an offline predictive-maintenance research prototype evaluated on the NASA C-MAPSS FD001 benchmark.

## Manuscript

- [Manuscript (Word)](TwinMaint-IoT%20Manuscript.docx)
- [Manuscript (PDF)](TwinMaint-IoT%20Manuscript.pdf)

Use the PDF for convenient reading and the Word file for editorial review.

## Scope and limitations

The digital-twin architecture is proposed; this work does not claim a fully operational digital twin, live physical-asset synchronisation, two-way control, live telemetry integration, or field-validated maintenance deployment.

## Evaluation protocols

The manuscript distinguishes the original 80/10/10 calibration and alert analysis, the common-split 80/20 three-model comparison, five-fold engine-grouped validation, and the 70/10/20 calibration sensitivity. Results from these protocols must not be pooled. Extra Trees is selected using validation MAE; official test metrics are descriptive and are not used to re-select the model.

The official FD001 test set contains 100 test engines and is evaluated at each engine's terminal observed snapshot. Calibration results are exploratory; reported intervals can be wide and benchmark coverage is not a deployment guarantee.

## Reproducibility status

A fresh GitHub Actions run on the review branch completed all three experiment scripts successfully (Python 3.11). The run executed the three-model FD001 benchmark, five-fold grouped validation, the separate 70/10/20 calibration sensitivity, and three repeated engine-group holdouts. Fresh benchmark metrics differ slightly from the archived metrics; both are retained pending documented reconciliation. The run's console logs are available in the [GitHub Actions run](https://github.com/hemant130384/TwinMaint-IoT/actions/runs/52572544696). A subsequent verification run is configured to pin direct Python dependencies and upload generated experiment outputs as a workflow artifact; that artifact-enabled run must pass before claiming archived downloadable outputs.

The dataset SHA-256 values were independently recomputed from the repository files and match both checksum manifests. The manuscript files were not modified. The CI run demonstrates successful execution in its recorded environment; it is not independent external validation, proof of deployment performance, or evidence of a fully operational digital twin.

## Dataset

NASA C-MAPSS FD001 is a simulated turbofan run-to-failure benchmark, not live engine telemetry. The FD001 data files (`train_FD001.txt`, `test_FD001.txt`, `RUL_FD001.txt` and `readme.txt`) are currently stored in the repository root; dataset provenance and SHA-256 checksums are documented in the repository. Primary dataset record: https://doi.org/10.5281/zenodo.15346912. Reuse is subject to the source dataset terms.

## Repository contents

- **Manuscript:** Word and PDF files linked above.
- **Dataset:** NASA C-MAPSS FD001 files and checksums.
- **Code:** Python scripts and `requirements.txt`.
- **Results:** benchmark metrics, predictions, validation outputs and diagnostic files.
- **Documentation:** data provenance, reproducibility status, reference-verification notes and publication declarations.

## Citation

See [CITATION.cff](CITATION.cff) for the software/repository citation metadata. Cite the NASA C-MAPSS dataset record (DOI: 10.5281/zenodo.15346912) where appropriate.

## License

The [MIT License](LICENSE) applies only to original source-code files authored for this project, as specified in the license file. It does not license the manuscript, NASA dataset, third-party materials, figures or other research outputs. Those remain subject to their respective terms.
