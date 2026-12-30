# Results reconciliation and provenance — 30 December 2026

## Authoritative main-branch verification

The compact result snapshot under `results_52586504513/` records the fresh experiment outputs from run 52586504513. A second verification was then run on the updated final `main` branch with the complete dependency lock: GitHub Actions run [52711981779](https://github.com/hemant130384/TwinMaint-IoT/actions/runs/52711981779), head commit `9f283225fa101a1ae87866cd381896976c9fd3e1`. It completed successfully on 30 December 2026. All steps passed: locked dependency installation, runtime capture, compilation, main three-model benchmark, extended validation, repeated group validation and artifact upload.

The main-branch artifact is ID `18224023692`, named `twinmaint-fd001-experiment-outputs-52711981779`, size 132,843,939 bytes. Its ZIP SHA-256 was independently recomputed as `e7ba958d0bbbcccbf5a6623426803d7b7e893763719badf228916985c9b4244c`, matching GitHub's recorded digest. The prior PR-run artifact 52586504513 was also downloaded, inspected and hash-verified.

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

The successful main-branch run 52711981779 reproduced these metrics to the reported precision. The fresh artifact records the same three dataset SHA-256 values as the prior fresh run and repository manifests.

## Historical results and protocol separation

The historical 80/10/10 Extra Trees-only protocol is distinct from the common 80/20 three-model comparison and the 70/10/20 sensitivity. It uses 80 fit, 10 auxiliary-validation and 10 calibration engines; the auxiliary-validation result is descriptive only. Its historical terminal test metrics are MAE 13.8253, RMSE 18.9669 and R² 0.7917; q90 is 61.2679 cycles, mean interval width is 111.3775 cycles, and the 30-cycle alert rule generated 19 alerts in 100 observed prefixes (11 first alerts at actual RUL ≤30; 8 earlier; 81 no alert within observed prefix). No-alert cases are not confirmed misses because test trajectories are truncated. The separate 100-tree 80/10/10 rerun is sensitivity-only. Older root-level files are retained for traceability and must not be mixed with the current result snapshot.

## Data and scope

The source dataset hashes recorded in both fresh CI runs match the repository manifests:
- train_FD001.txt: `963b5e22825b34d8b21c69e1aeb4af3e647050eb672ee8834ba4b5d91d2de0f8`
- test_FD001.txt: `3cda7109ce17bafb5443f2ac926cfcf88154b941b8c4cf95eb55d1ddd6f52851`
- RUL_FD001.txt: `a19c8ec94931949d0485bdc35118206e9c81c4547b422efb9cf86f4ceddbceca`

The benchmark is simulated turbofan run-to-failure data, not live industrial telemetry. The project remains an offline predictive-maintenance prototype; no live asset synchronisation, bidirectional control or industrial field validation is claimed.

## Remaining release gates

1. Complete a separate clean-environment reproduction if claiming independent clean-machine reproducibility.
2. Replace the archived DOCX/PDF only with the exact final-submission files and verify their binary hashes after upload.
3. Complete journal-specific formatting after the target journal is selected.
4. Create the software release and software DOI only after these checks.

DOI `10.5281/zenodo.15346912` is the NASA dataset DOI, not a TwinMaint-IoT software DOI. No software DOI has been created.
