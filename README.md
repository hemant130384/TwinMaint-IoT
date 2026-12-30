# TwinMaint-IoT

**Manuscript:** *A Digital-Twin-Oriented Predictive Maintenance Framework for Industrial IoT: A Benchmark Evaluation Using NASA C-MAPSS FD001*

This repository is the reproducibility companion for an offline predictive-maintenance research prototype evaluated on NASA C-MAPSS FD001.

## Manuscript

The Word/PDF copies currently stored in this repository are an earlier archived revision. The separately prepared final-submission copies have been cross-checked against the fresh experiment artifact but have not yet replaced the repository binaries. Do not cite the archived repository copies as the final manuscript.

## Scope and limitations

The digital-twin architecture is proposed; the implemented work is an offline predictive-maintenance prototype. It does not claim live telemetry ingestion, physical-asset synchronisation, two-way control, or field-validated maintenance deployment.

## Evaluation protocols

The repository reports distinct protocols: the historical 80/10/10 Extra Trees calibration and alert analysis; the common-split 80/20 three-model comparison; five-fold engine-grouped validation; the separate 70/10/20 calibration sensitivity; and three repeated engine-group holdouts. Results from these protocols must not be pooled. Extra Trees is selected using validation MAE in the three-model comparison; official test metrics are descriptive and are not used to re-select the model.

In the 70/10/20 sensitivity, the 10-engine partition is auxiliary validation only and is not used for tuning or model selection. The official FD001 test set contains 100 truncated test engines and is evaluated at each engine's terminal observed snapshot. Calibration intervals are wide; benchmark coverage is not a deployment guarantee.

## Authoritative experiment record

The current compact result snapshot is in results_52586504513/, from GitHub Actions run https://github.com/hemant130384/TwinMaint-IoT/actions/runs/52586504513. That run succeeded on a pull-request merge ref based on main, not on the final main commit. The artifact ZIP was downloaded and its SHA-256 independently recomputed as 027555b71ccdf6c8013ca576ea9e52a392c935399ab4f3d7141d319537902f24, matching GitHub's recorded digest. The detailed protocol and provenance record is in docs/RESULTS_RECONCILIATION_2026-12-30.md.

Older root-level metric and prediction files are retained as historical outputs and must not be substituted for the authoritative results_52586504513/ snapshot. See the reconciliation document for protocol distinctions.

## Reproducibility

Direct dependencies are listed in requirements.txt; requirements-lock.txt records the complete transitive package versions captured from the successful CI environment. The workflow is configured to run on pushes to main and pull requests affecting experiment code or dependency/workflow files. A successful GitHub-hosted CI run is not independent clean-machine reproduction or external validation. The final main-branch run and its artifact must be inspected before software release.

## Dataset

NASA C-MAPSS FD001 is simulated turbofan run-to-failure data, not live engine telemetry. The repository includes train_FD001.txt, test_FD001.txt, RUL_FD001.txt and readme.txt. SHA-256 checksums are recorded in DATA_SHA256SUMS.txt and NASA_CMAPSS_FD001_DATA_SHA256SUMS.txt. Primary dataset record: https://doi.org/10.5281/zenodo.15346912. Reuse is subject to the source dataset terms.

## Citation and licence

See CITATION.cff for repository citation metadata. DOI 10.5281/zenodo.15346912 identifies the NASA dataset, not TwinMaint-IoT software. The MIT License applies only to original source-code files authored for this project; it does not license the manuscript, NASA dataset, third-party materials, figures or other research outputs.
