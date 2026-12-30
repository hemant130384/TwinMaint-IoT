# Experiment, code and reproducibility reconciliation
**Audit date:** 30 December 2026  
**Repository:** https://github.com/hemant130384/TwinMaint-IoT

## Why this record exists
The manuscript's reported common-split, five-fold and 70/10/20 values match the downloaded outputs of GitHub Actions run [52586504513](https://github.com/hemant130384/TwinMaint-IoT/actions/runs/52586504513), while several older root-level result files still on `main` contain a prior set of metrics. The manuscript and repository outputs therefore remain out of sync until the fresh files are committed and the stale files are clearly superseded.

## Fresh run provenance
- Run: 52586504513; completed successfully.
- Event: pull request, not a push run on the current `main` commit.
- Head commit: `32d3fc7b9672ba7182531561fe5736dd6beab164`.
- PR base: `08aa5080bd0a2933c2c879d52cc7ee2dd5096ca5`.
- Current main inspected during this audit: `46f7d24c717dd08c7766b96ee32abc21fee1f5f3`.
- The workflow ran compilation, the three-model benchmark, extended validation and repeated grouped validation, and uploaded experiment outputs.
- This demonstrates execution in the recorded GitHub-hosted environment. It is not an independent clean-machine reproduction or external/industrial validation.

## Fresh common 80/20 three-model comparison
Seed 42; 100 training engines; 80 fitting and 20 model-selection engines; training RUL cap 125; five-cycle trailing features. Models were refitted on all 100 training engines for official terminal-snapshot test evaluation.

| Model | Validation MAE | Test MAE | Test RMSE | Test R² | NASA score |
|---|---:|---:|---:|---:|---:|
| Random Forest (400 trees) | 9.9394 | 13.7798 | 18.7723 | 0.7959 | 637.2233 |
| Extra Trees (400 trees) | 9.6191 | 13.6786 | 18.8026 | 0.7953 | 603.0076 |
| HistGradientBoosting (250 iterations) | 10.1939 | 14.7616 | 19.8090 | 0.7728 | 724.4210 |

Extra Trees is selected by validation MAE. Random Forest has slightly lower official-test RMSE and slightly higher test R². Test metrics are descriptive and do not alter model selection.

## Fresh grouped validation
Five-fold GroupKFold (Extra Trees, 100 trees):
- MAE 11.0806 ± 0.6914
- RMSE 16.2791 ± 0.7418
- R² 0.8471 ± 0.0136

Three repeated GroupShuffleSplit holdouts (seeds 11, 23, 37):
- MAEs 11.2042, 11.1226, 11.4773
- Mean MAE 11.2680; SD 0.1857
- Mean RMSE 16.6816; SD 0.4822
- Mean R² 0.8385; SD 0.0081

Validation engines may overlap across repeated holdouts; these are not independent replications.

## Fresh 70/10/20 calibration sensitivity
- 70 fitting / 10 auxiliary-validation / 20 calibration engines.
- Extra Trees, 400 trees.
- q90 143.2721 cycles; finite-sample rank 19/20.
- Official terminal-snapshot empirical coverage 100/100.
- Mean zero-clipped interval width 218.0538 cycles.
- Test MAE 13.8415; RMSE 18.7862; R² 0.7956.
- The 10 auxiliary-validation engines are descriptive only, not used for tuning or model selection.
- Calibration on complete run-to-failure trajectories and evaluation on truncated test prefixes makes exchangeability uncertain; 100% benchmark coverage is not a deployment guarantee.

## Historical 80/10/10 protocol clarification
The historical 80/10/10 experiment is an Extra Trees-only run, not a three-model selection experiment:
- 80 fitting / 10 auxiliary-validation / 10 calibration engines.
- Fixed 400-tree Extra Trees model.
- Auxiliary-validation MAE is descriptive only.
- Test terminal-snapshot MAE 13.8253; RMSE 18.9669; R² 0.7917; NASA asymmetric score 601.4121.
- q90 61.2679 cycles; mean interval width 111.3775 cycles; coverage 100/100.
- The 30-cycle alert analysis belongs to this historical protocol: 19 alerts in observed test prefixes; 11 first alerts at actual RUL ≤30; 8 earlier; 81 no alert within the observed prefix.
A separate 100-tree 80/10/10 rerun exists and must not be mixed with the 400-tree historical results.

## Dataset integrity
The three FD001 source-file hashes match the package checksum manifest:
- `train_FD001.txt`: `963b5e22825b34d8b21c69e1aeb4af3e647050eb672ee8834ba4b5d91d2de0f8`
- `test_FD001.txt`: `3cda7109ce17bafb5443f2ac926cfcf88154b941b8c4cf95eb55d1ddd6f52851`
- `RUL_FD001.txt`: `a19c8ec94931949d0485bdc35118206e9c81c4547b422efb9cf86f4ceddbceca`

NASA C-MAPSS FD001 is simulated turbofan run-to-failure data, not live industrial telemetry.

## Code-to-protocol map
- `twinmaint_fd001_validated.py`: common 80/20 three-model comparison.
- `rerun_extra_trees_fd001_400tree.py`: historical 80/10/10 Extra Trees 400-tree run.
- `rerun_extra_trees_fd001_100.py`: separate 100-tree sensitivity rerun.
- `extended_validation.py`: five-fold GroupKFold and 70/10/20 calibration sensitivity.
- `repeated_group_validation.py`: three repeated engine-disjoint holdouts.

## Still outstanding
1. Promote the fresh CI result files to the authoritative repository outputs and explicitly archive/supersede older metric files.
2. Update README and existing status documents to one consistent run/metric set.
3. Run the workflow on the final merged `main` commit and inspect its artifact.
4. Upload the corrected DOCX/PDF as binary files and verify their downloaded SHA-256 hashes against the local files. The GitHub actions available in this session accept text/base64 content but do not expose a verified local-file-to-binary upload path; no binary manuscript replacement is claimed here.
5. A transitive dependency lock and a separately documented clean-machine reproduction remain outstanding.

Journal-specific formatting is deferred. No TwinMaint-IoT software DOI has been created. DOI `10.5281/zenodo.15346912` identifies the NASA dataset only.
