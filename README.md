# TwinMaint-IoT

**Manuscript:** *A Digital-Twin-Oriented Predictive Maintenance Framework for Industrial IoT: A Benchmark Evaluation Using NASA C-MAPSS FD001*

This repository is the reproducibility companion for an offline predictive-maintenance research prototype evaluated on the NASA C-MAPSS FD001 benchmark.

## Scope and limitations

The digital-twin architecture is proposed; this work does not claim a fully operational digital twin, live physical-asset synchronisation, two-way control, live telemetry integration, or field-validated maintenance deployment.

## Evaluation protocols

The manuscript distinguishes the original 80/10/10 calibration and alert analysis, the common-split 80/20 three-model comparison, five-fold engine-grouped validation, and the 70/10/20 calibration sensitivity. Results from these protocols must not be pooled. Extra Trees is selected using validation MAE; official test metrics are descriptive and are not used to re-select the model.

The official FD001 test set contains 100 test engines and is evaluated at each engine's terminal observed snapshot. Calibration results are exploratory; reported intervals can be wide and benchmark coverage is not a deployment guarantee.

## Reproducibility status

The archived result files and dataset checksums were checked against the documented outputs during the latest audit. A complete fresh end-to-end rerun of the full three-model comparison was **not** completed in that audit session. Do not interpret the archived outputs as a fresh independent reproduction.

## Dataset

NASA C-MAPSS FD001 is a simulated turbofan run-to-failure benchmark, not live engine telemetry. Dataset provenance and SHA-256 checksums are documented alongside the data files. Primary dataset record: https://doi.org/10.5281/zenodo.15346912. Reuse is subject to the source dataset terms.

## Repository contents

The repository is intended to contain the audited manuscript, dataset and provenance/checksums, experiment scripts/configurations, result files, and supporting documentation. Each item should be traceable to the protocols described in the manuscript.

## Citation

See `CITATION.cff` when available. Cite the NASA C-MAPSS dataset record (DOI: 10.5281/zenodo.15346912) where appropriate.

## License

No software or manuscript reuse license is declared here. The absence of a license does not grant permission to reuse copyrighted material. Dataset reuse remains subject to its source terms.
