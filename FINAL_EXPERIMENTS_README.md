# Experimental results and reproduction — TwinMaint-IoT

All experiments use the authentic NASA C-MAPSS FD001 files included in the repository. The official test set is the same fixed 100-engine test set across protocols; repeated use of that set does not create independent external replications. The metrics below are from the fresh GitHub Actions run [52586504513](https://github.com/hemant130384/TwinMaint-IoT/actions/runs/52586504513). This run completed successfully on a pull-request branch; it is not a post-merge main-branch run or independent clean-machine reproduction. The compact machine-readable snapshot is in [`results_52586504513/`](https://github.com/hemant130384/TwinMaint-IoT/tree/main/results_52586504513), with protocol and provenance details in [`docs/RESULTS_RECONCILIATION_2026-12-30.md`](https://github.com/hemant130384/TwinMaint-IoT/blob/main/docs/RESULTS_RECONCILIATION_2026-12-30.md).

## 1. Common-protocol three-model comparison

- Split: GroupShuffleSplit, seed 42, 80 training engines / 20 validation engines.
- Features: 49 selected sensor/operating/cycle features, including five-cycle trailing means and standard deviations; current and past observations only.
- Training target: RUL capped at 125 cycles; official test labels remain uncapped.
- Preprocessing: median imputation in a pipeline.
- Models: Random Forest 400 trees, Extra Trees 400 trees, HistGradientBoosting 250 iterations; fixed model-specific configurations.
- Model selection: validation capped-target MAE only.
- After selection, each model is refit on all 100 training engines and evaluated on the official 100-engine terminal snapshots.

| Model | Validation MAE | Validation RMSE | Validation R² | Test MAE | Test RMSE | Test R² | Test NASA score |
|---|---:|---:|---:|---:|---:|---:|---:|
| Random Forest | 9.9394 | 14.9897 | 0.8709 | 13.7798 | 18.7723 | 0.7959 | 637.2233 |
| Extra Trees | **9.6191** | **14.4368** | **0.8802** | **13.6786** | 18.8026 | 0.7953 | **603.0076** |
| HistGradientBoosting | 10.1939 | 15.2125 | 0.8670 | 14.7616 | 19.8090 | 0.7728 | 724.4210 |

Extra Trees is selected by validation MAE. Random Forest has slightly lower test RMSE and slightly higher test R²; these test differences are descriptive and must not be used to re-select the model. Configurations are a common-protocol comparison, not a matched-compute comparison.

## 2. Five-fold grouped cross-validation

- GroupKFold with five folds, each fold 80 fit engines / 20 validation engines.
- Extra Trees 100 trees, min_samples_leaf=2, max_features=0.8, seed 42.
- Same features and 125-cycle training cap.
- Each training engine appears in validation exactly once; no engine crosses fit/validation within a fold.

The five-fold aggregate (mean ± sample SD) is MAE 11.0806 ± 0.6914; RMSE 16.2791 ± 0.7418; R² 0.8471 ± 0.0136. Fold-level values are retained in the pinned-run artifact rather than duplicated here. These are fold dispersion summaries, not confidence intervals or external validation.

These are fold dispersion summaries, not confidence intervals or external validation.

## 3. Larger engine-level calibration sensitivity

- Separate engine-disjoint 70 fit / 10 auxiliary validation / 20 calibration split.
- Extra Trees 400 trees, seed 42; calibration scores are per-engine maximum absolute residuals over complete run-to-failure trajectories.
- The 10-engine auxiliary validation partition is scored descriptively; it is not used for hyperparameter tuning or model selection.
- Nominal 90% finite-sample rank: ceil((20+1)*0.90)=19, q=143.2721 cycles.
- Official terminal test empirical coverage: 100/100; mean zero-clipped interval width: 218.0538 cycles.
- Under this separate 70/10/20 protocol, terminal test MAE 13.8415, RMSE 18.7862, R² 0.7956.

The resulting interval is very wide and should not be described as operationally informative. Calibration uses complete trajectories whereas official test trajectories are truncated; exchangeability is uncertain. Coverage on this one fixed benchmark is not a deployment guarantee. This sensitivity experiment is not a replacement for the original 80/10/10 headline protocol.

## 4. Repeated engine-level holdouts

Three GroupShuffleSplit holdouts (seeds 11, 23 and 37) produced mean ± sample SD MAE 11.2680 ± 0.1857, RMSE 16.6816 ± 0.4822, and R² 0.8385 ± 0.0081. These are training-engine validation holdouts, not official test results or independent external replications. The three validation partitions may overlap across repetitions.

## Reproduction

From the repository root, install the dependencies listed in `requirements.txt` and run:

```bash
python twinmaint_fd001_validated.py --data_dir . --output_dir results_fd001
python extended_validation.py
python repeated_group_validation.py --data_dir . --out_dir repeated_validation_outputs
```

The first command runs the three-model comparison. The second runs five-fold GroupKFold and the separate 70/10/20 calibration sensitivity protocol, writing outputs to `extended_validation_outputs/`. The third runs the repeated engine-disjoint validation script (three configured seeds: 11, 23 and 37) and writes outputs to `repeated_validation_outputs/`. These commands can be run independently; the extended scripts are additional validation protocols, not replacements for the main comparison.
