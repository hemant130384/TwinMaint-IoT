# Reproducibility status and interpretation

Audit date: 30 December 2026  
Repository: https://github.com/hemant130384/TwinMaint-IoT

## Scope

TwinMaint-IoT is a digital-twin-oriented architecture with an offline predictive-maintenance prototype evaluated on NASA C-MAPSS FD001. It is not a fully operational digital twin: live telemetry, physical-asset synchronisation, two-way control and industrial field validation have not been implemented.

## Dataset identity

The repository contains the three FD001 source files. The SHA-256 values recorded in both checksum manifests are:

- train_FD001.txt: 963b5e22825b34d8b21c69e1aeb4af3e647050eb672ee8834ba4b5d91d2de0f8
- test_FD001.txt: 3cda7109ce17bafb5443f2ac926cfcf88154b941b8c4cf95eb55d1ddd6f52851
- RUL_FD001.txt: a19c8ec94931949d0485bdc35118206e9c81c4547b422efb9cf86f4ceddbceca

The successful main run 52711981779 and clean-environment run 52717758883 independently recorded matching dataset hashes. FD001 is simulated turbofan run-to-failure data; the 100 official test trajectories are truncated prefixes with one terminal RUL label each.

## Distinct evaluation protocols

1. Historical 80/10/10: 80 fitting, 10 auxiliary-validation and 10 calibration engines; fixed Extra Trees 400 trees; retrospective alert analysis. Auxiliary validation is descriptive only, not a model-family selection step.
2. Common 80/20: 80 fitting and 20 validation engines; Random Forest 400 trees, Extra Trees 400 trees and HistGradientBoosting 250 iterations; Extra Trees selected by validation MAE and each candidate refitted on all 100 training engines for terminal test evaluation.
3. Five-fold GroupKFold: Extra Trees 100 trees, five engine-disjoint folds.
4. Repeated GroupShuffleSplit: seeds 11, 23 and 37; Extra Trees 100 trees; validation engines may overlap across repeats.
5. Separate 70/10/20 calibration sensitivity: 70 fit, 10 auxiliary-validation and 20 calibration engines; Extra Trees 400 trees. The auxiliary partition is descriptive only.

These protocols are not interchangeable and their results must not be pooled.

## Authoritative fresh CI results

The locked main-branch run [52711981779](https://github.com/hemant130384/TwinMaint-IoT/actions/runs/52711981779) completed successfully on 30 December 2026. It passed dependency installation, runtime capture, compilation, the main three-model benchmark, extended validation, repeated group validation and artifact upload.

A separate clean-environment reproduction [52717758883](https://github.com/hemant130384/TwinMaint-IoT/actions/runs/52717758883) also completed successfully on a fresh GitHub-hosted Ubuntu 26.04 VM using Python 3.11.18 and a newly created virtual environment. It installed the locked dependencies and passed compilation, the primary benchmark, extended validation, repeated grouped validation and artifact upload. Artifact ID 18227810206 (132,844,122 bytes) was downloaded and its SHA-256 independently recomputed as `fef193e8d3396b38a0bec72f286af6cc12b26a54ebc78096f421921ffbc49a0c`, matching GitHub's digest.

The clean-environment results and dataset hashes match the authoritative main run to reported precision. This supports computational reproducibility in the documented GitHub-hosted environment; it is not independent research-group replication, cross-platform validation or industrial validation.

## Historical outputs

Older root-level metric files are retained for traceability. They do not all represent the current main-branch run and must not be treated as the current headline results. The compact historical snapshot remains under results_52586504513/; the historical 80/10/10 results remain separately labelled.

## Final manuscript binary verification

The final-submission DOCX/PDF now replace the archived manuscript binaries at the repository root. The GitHub file blobs were compared with the locally finalized files using Git blob SHA-1 and matched exactly. Independently recorded local SHA-256 values:

- DOCX: `804e39854efa3040d14e447332336a2ed69b84ebee4079706c0e8c3f00d5ea46`
- PDF: `6150bf990cbe59c660ce488dc84b24fbc8e31cb6bfd5ba57585d0550c416ee94`

## Remaining release gates

- Create and verify a versioned software release with a release archive containing the intended source, data/provenance, documentation and manuscript files.
- Mint the software DOI only from the verified versioned release and then add the resulting DOI to the repository citation metadata and release documentation.
- Journal-specific formatting remains outside this repository-finalisation step and can be completed after a target journal is selected.

DOI 10.5281/zenodo.15346912 is the NASA dataset DOI, not a software DOI. No TwinMaint-IoT software DOI has been created.
