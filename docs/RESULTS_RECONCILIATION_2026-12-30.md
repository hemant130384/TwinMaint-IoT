# Results reconciliation and provenance — 30 December 2026

## Authoritative run

The compact authoritative result snapshot is stored under `results_52586504513/` and corresponds to GitHub Actions run [52586504513](https://github.com/hemant130384/TwinMaint-IoT/actions/runs/52586504513). The run completed successfully on a pull-request merge ref based on main. It is not a post-merge run on the final main commit and is not independent clean-machine reproduction.

The full Actions artifact was downloaded and inspected. It contains 16 files, including three fitted model files, prediction-level outputs, model-generated sensor replay state, five-fold validation, calibration diagnostics and repeated-holdout outputs. Artifact ID: 18172607054; size: 132,843,533 bytes. The ZIP SHA-256 was independently recomputed as `027555b71ccdf6c8013ca576ea9e52a392c935399ab4f3d7141d319537902f24`, matching GitHub's recorded digest.

## Main 80/20 three-model benchmark

Seed 42; 100 training engines split into 80 fit and 20 validation engines; training RUL cap 125; trailing five-cycle features. Each candidate is refitted on all 100 training engines before evaluation on the official 100-engine test terminal snapshots.

| Model | Validation MAE | Test MAE | Test RMSE | Test R² | NASA score |
|---|---:|---:|---:|---:|---:|
| Random Forest (400 trees) | 9.9394 | 13.7798 | 18.7723 | 0.7959 | 637.2233 |
| Extra Trees (400 trees) | 9.6191 | 13.6786 | 18.8026 | 0.7953 | 603.0076 |
| HistGradientBoosting (250 iterations) | 10.1939 | 14.7616 | 19.8090 | 0.7728 | 724.4210 |

Extra Trees is selected by validation MAE. Random Forest has slightly lower test RMSE and higher test R²; official-test differences are descriptive and must not be used to reselect the model.

## Additional validation protocols

- Five-fold GroupKFold, Extra Trees 100 trees: MAE 11.0806 ± 0.6914; RMSE 16.2791 ± 0.7418; R² 0.8471 ± 0.0136. These are fold mean ± sample SD, not confidence intervals.
- Three repeated engine-disjoint GroupShuffleSplit holdouts (seeds 11, 23, 37), Extra Trees 100 trees: MAE 11.2680 ± 0.1857; RMSE 16.6816 ± 0.4822; R² 0.8385 ± 0.0081. Validation engines may overlap across repeats; these are not independent external replications.
- Separate 70/10/20 calibration sensitivity, Extra Trees 400 trees: q90 143.2721 cycles; terminal test empirical coverage 100/100; mean zero-clipped interval width 218.0538 cycles; test MAE 13.8415, RMSE 18.7862, R² 0.7956. The interval is wide; exchangeability is uncertain because calibration uses complete run-to-failure trajectories while test trajectories are truncated.

## Historical results and protocol separation

The historical 80/10/10 Extra Trees-only protocol is distinct from the common 80/20 three-model comparison and the 70/10/20 sensitivity. It uses 80 fit, 10 auxiliary-validation and 10 calibration engines; the auxiliary-validation result is descriptive only. Its historical terminal test metrics are MAE 13.8253, RMSE 18.9669 and R² 0.7917; q90 is 61.2679 cycles, mean interval width is 111.3775 cycles, and the 30-cycle alert rule generated 19 alerts in 100 observed prefixes (11 first alerts at actual RUL ≤30; 8 earlier; 81 no alert within observed prefix). No-alert cases are not confirmed misses because test trajectories are truncated. The separate 100-tree 80/10/10 rerun is sensitivity-only. Older root-level files are retained for traceability and must not be mixed with the current result snapshot.

## Data and scope

The three source dataset hashes recorded in the fresh run metrics match the repository manifests:
- train_FD001.txt: `963b5e22825b34d8b21c69e1aeb4af3e647050eb672ee8834ba4b5d91d2de0f8`
- test_FD001.txt: `3cda7109ce17bafb5443f2ac926cfcf88154b941b8c4cf95eb55d1ddd6f52851`
- RUL_FD001.txt: `a19c8ec94931949d0485bdc35118206e9c81c4547b422efb9cf86f4ceddbceca`

The benchmark is simulated turbofan run-to-failure data, not live industrial telemetry. The project remains an offline predictive-maintenance prototype; no live asset synchronisation, bidirectional control or industrial field validation is claimed.

## Remaining release gates

1. Run and inspect the updated reproducibility workflow on the final merged main branch using `requirements-lock.txt`.
2. Confirm the new run's metrics and data hashes match the manuscript and compact result snapshot.
3. Complete a separate clean-environment reproduction if claiming that level of reproducibility.
4. Replace the archived DOCX/PDF only with the exact final-submission files and verify their binary hashes after upload.
5. Create the software release and software DOI only after these checks.

DOI `10.5281/zenodo.15346912` is the NASA dataset DOI, not a TwinMaint-IoT software DOI. No software DOI has been created.
