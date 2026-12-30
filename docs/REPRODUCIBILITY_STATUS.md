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

The successful run 52586504513 independently computed the same hashes and wrote them to its metrics output. FD001 is simulated turbofan run-to-failure data; the 100 official test trajectories are truncated prefixes with one terminal RUL label each.

## Distinct evaluation protocols

1. Historical 80/10/10: 80 fitting, 10 auxiliary-validation and 10 calibration engines; fixed Extra Trees 400 trees; retrospective alert analysis. Auxiliary validation is descriptive only, not a model-family selection step.
2. Common 80/20: 80 fitting and 20 validation engines; Random Forest 400 trees, Extra Trees 400 trees and HistGradientBoosting 250 iterations; Extra Trees selected by validation MAE and each candidate refitted on all 100 training engines for terminal test evaluation.
3. Five-fold GroupKFold: Extra Trees 100 trees, five engine-disjoint folds.
4. Repeated GroupShuffleSplit: seeds 11, 23 and 37; Extra Trees 100 trees; validation engines may overlap across repeats.
5. Separate 70/10/20 calibration sensitivity: 70 fit, 10 auxiliary-validation and 20 calibration engines; Extra Trees 400 trees. The auxiliary partition is descriptive only.

These protocols are not interchangeable and their results must not be pooled.

## Authoritative fresh CI results

GitHub Actions run 52586504513 completed successfully on a pull-request merge ref. All steps passed: dependency installation, Python compilation, the main three-model benchmark, extended validation, repeated grouped validation and artifact upload. It is not a post-merge main-branch run or independent clean-machine reproduction.

- Common 80/20 Extra Trees: validation MAE 9.6191; terminal test MAE 13.6786, RMSE 18.8026, R² 0.7953, NASA score 603.0076.
- Five-fold GroupKFold: MAE 11.0806 ± 0.6914; RMSE 16.2791 ± 0.7418; R² 0.8471 ± 0.0136 (mean ± sample SD).
- Repeated holdouts: MAE 11.2680 ± 0.1857; RMSE 16.6816 ± 0.4822; R² 0.8385 ± 0.0081 (mean ± sample SD).
- 70/10/20: q90 143.2721 cycles; empirical terminal test coverage 100/100; mean zero-clipped interval width 218.0538 cycles; test MAE 13.8415, RMSE 18.7862, R² 0.7956. The interval is wide and exchangeability is uncertain because calibration trajectories are complete while test trajectories are truncated.

The artifact ZIP SHA-256 was independently recomputed as 027555b71ccdf6c8013ca576ea9e52a392c935399ab4f3d7141d319537902f24, matching GitHub's recorded artifact digest. The artifact contains 16 files, including fitted model files, predictions, replay state and validation outputs.

## Historical outputs

Older root-level metric files are retained for traceability. They do not all represent run 52586504513 and must not be treated as the current headline results. The current compact snapshot is under results_52586504513/; the historical 80/10/10 results remain separately labelled and reported.

## Remaining release gates

- Run and inspect the reproducibility workflow on the final merged main commit using the complete dependency lock.
- Confirm the new run's metrics and data hashes match the final manuscript and repository snapshot.
- Complete a separately documented clean-environment reproduction if claiming clean-machine reproducibility.
- Replace the archived GitHub DOCX/PDF with the final-submission copies and verify the uploaded binaries byte-for-byte.
- Create a versioned software release and software DOI only after these gates. DOI 10.5281/zenodo.15346912 is the NASA dataset DOI, not a software DOI.
