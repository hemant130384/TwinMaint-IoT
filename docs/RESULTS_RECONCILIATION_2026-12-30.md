# Results reconciliation and provenance — 30 December 2026

## Authoritative main-branch verification

The compact result snapshot under `results_52586504513/` records outputs from initial successful run 52586504513. The final-main locked verification [52711981779](https://github.com/hemant130384/TwinMaint-IoT/actions/runs/52711981779), head commit `9f283225fa101a1ae87866cd381896976c9fd3e1`, completed successfully on 30 December 2026. Locked dependency installation, runtime capture, compilation, main benchmark, extended validation, repeated group validation and artifact upload all passed.

The main-branch artifact is ID `18224023692`, size 132,843,939 bytes. Its ZIP SHA-256 was independently recomputed as `e7ba958d0bbbcccbf5a6623426803d7b7e893763719badf228916985c9b4244c`, matching GitHub's digest.

## Independent clean-environment reproduction

A separate run [52717758883](https://github.com/hemant130384/TwinMaint-IoT/actions/runs/52717758883) completed successfully on a fresh GitHub-hosted Ubuntu 26.04 VM with Python 3.11.18 and a newly created virtual environment. It installed the complete locked dependency set and passed compilation, the primary three-model benchmark, extended validation, repeated grouped validation and artifact upload.

- Artifact ID: `18227810206`
- Artifact size: 132,844,122 bytes
- Independently recomputed artifact ZIP SHA-256: `fef193e8d3396b38a0bec72f286af6cc12b26a54ebc78096f421921ffbc49a0c`
- Dataset hashes and experiment summaries match the authoritative main run to reported precision.

This is a clean-runner computational reproduction in the documented GitHub-hosted environment, not independent research-group replication, cross-platform validation or industrial validation.

## Main 80/20 three-model benchmark

Seed 42; 80 fit and 20 validation engines; training RUL cap 125; trailing five-cycle features. Candidates refitted on all 100 training engines before official 100-engine terminal-snapshot evaluation.

| Model | Validation MAE | Test MAE | Test RMSE | Test R² | NASA score |
|---|---:|---:|---:|---:|---:|
| Random Forest (400 trees) | 9.9394 | 13.7798 | 18.7723 | 0.7959 | 637.2233 |
| Extra Trees (400 trees) | 9.6191 | 13.6786 | 18.8026 | 0.7953 | 603.0076 |
| HistGradientBoosting (250 iterations) | 10.1939 | 14.7616 | 19.8090 | 0.7728 | 724.4210 |

Extra Trees is selected by validation MAE. Random Forest has slightly lower test RMSE and higher test R²; test results are descriptive and must not be used to reselect the model.

## Additional validation protocols

- Five-fold GroupKFold, Extra Trees 100 trees: MAE 11.0806 ± 0.6914; RMSE 16.2791 ± 0.7418; R² 0.8471 ± 0.0136 (mean ± sample SD).
- Three repeated GroupShuffleSplit holdouts (seeds 11, 23, 37), Extra Trees 100 trees: MAE 11.2680 ± 0.1857; RMSE 16.6816 ± 0.4822; R² 0.8385 ± 0.0081. Validation engines may overlap; these are not independent replications.
- Separate 70/10/20 calibration sensitivity, Extra Trees 400 trees: q90 143.2721 cycles; terminal test coverage 100/100; mean zero-clipped interval width 218.0538 cycles; test MAE 13.8415, RMSE 18.7862, R² 0.7956. Auxiliary validation is descriptive only. The interval is wide; exchangeability is uncertain because calibration uses complete trajectories and test trajectories are truncated.

The main-branch and clean-environment runs reproduced these metrics to reported precision. Both record the same dataset hashes as the repository manifests.

## Historical protocol separation

The historical 80/10/10 Extra Trees-only protocol is separate: 80 fit, 10 auxiliary-validation, 10 calibration engines; auxiliary validation is descriptive only. Historical terminal test MAE 13.8253, RMSE 18.9669, R² 0.7917; q90 61.2679 cycles; mean interval width 111.3775 cycles; 30-cycle alert analysis: 19 alerts (11 first alerts at actual RUL ≤30, 8 earlier) and 81 no-alert observed prefixes. No-alert cases are not confirmed misses because test trajectories are truncated. The separate 100-tree rerun is sensitivity-only. Older root-level files remain historical and must not be mixed with current fresh results.

## Dataset and scope

- train_FD001.txt SHA-256: `963b5e22825b34d8b21c69e1aeb4af3e647050eb672ee8834ba4b5d91d2de0f8`
- test_FD001.txt SHA-256: `3cda7109ce17bafb5443f2ac926cfcf88154b941b8c4cf95eb55d1ddd6f52851`
- RUL_FD001.txt SHA-256: `a19c8ec94931949d0485bdc35118206e9c81c4547b422efb9cf86f4ceddbceca`

NASA C-MAPSS FD001 is simulated turbofan run-to-failure data, not live industrial telemetry. TwinMaint-IoT remains an offline predictive-maintenance prototype, not a fully operational digital twin.

## Remaining release gates

1. Replace archived DOCX/PDF only with the exact final-submission files and verify their binary hashes after upload.
2. Complete journal-specific formatting after a target journal is selected.
3. Create the software release and software DOI only after the binary replacement and final release checks.

DOI `10.5281/zenodo.15346912` is the NASA dataset DOI, not a TwinMaint-IoT software DOI. No software DOI has been created.
