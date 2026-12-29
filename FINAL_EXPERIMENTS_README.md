# Final experimental extensions — TwinMaint-IoT

All experiments use the authentic NASA C-MAPSS FD001 files included in the repository. The official test set is the same fixed 100-engine test set across the reported protocols; repeated use of that set does not create independent external replications.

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
| Random Forest | 9.9346 | 14.9830 | 0.8710 | 13.7511 | 18.7415 | 0.7966 | 633.1492 |
| Extra Trees | **9.6203** | **14.4329** | **0.8803** | **13.7198** | 18.8396 | 0.7945 | **606.3925** |
| HistGradientBoosting | 10.2299 | 15.2945 | 0.8656 | 14.8817 | 20.2958 | 0.7615 | 795.9402 |

Extra Trees is selected by validation MAE. Random Forest has slightly lower test RMSE and slightly higher test R²; these test differences are descriptive and must not be used to re-select the model. Configurations are a common-protocol comparison, not a matched-compute comparison.

## 2. Five-fold grouped cross-validation

- GroupKFold with five folds, each fold 80 fit engines / 20 validation engines.
- Extra Trees 100 trees, min_samples_leaf=2, max_features=0.8, seed 42.
- Same features and 125-cycle training cap.
- Each training engine appears in validation exactly once; no engine crosses fit/validation within a fold.

| Fold | MAE | RMSE | R² |
|---|---:|---:|---:|
| 1 | 11.6107 | 16.4552 | 0.8441 |
| 2 | 11.6265 | 16.8294 | 0.8369 |
| 3 | 9.3352 | 13.7636 | 0.8909 |
| 4 | 12.1098 | 17.5284 | 0.8231 |
| 5 | 10.0036 | 15.5455 | 0.8608 |

Mean ± sample SD: MAE 10.9372 ± 1.1981; RMSE 16.0244 ± 1.4523; R² 0.8512 ± 0.0261. These are fold dispersion summaries, not confidence intervals or external validation.

## 3. Larger engine-level calibration sensitivity

- Separate engine-disjoint 70 fit / 10 model-selection / 20 calibration split.
- Extra Trees 400 trees, seed 42; calibration scores are per-engine maximum absolute residuals over complete run-to-failure trajectories.
- Nominal 90% finite-sample rank: ceil((20+1)*0.90)=19, q=143.2721 cycles.
- Official terminal test empirical coverage: 100/100; mean zero-clipped interval width: 218.0468 cycles.
- Under this separate 70/10/20 protocol, terminal test MAE 13.8581, RMSE 18.8084, R² 0.7951.

The larger calibration sample yields a substantially wider interval than the earlier 10-engine calibration (q=61.2679; mean width 111.3775). This demonstrates that nominal coverage is not enough: the interval is too wide to be operationally informative. Calibration uses complete trajectories whereas official test trajectories are truncated; exchangeability is uncertain. Coverage on this one fixed benchmark is not a deployment guarantee. This sensitivity experiment is not a replacement for the original 80/10/10 headline protocol.

## Reproduction

From the repository root, install the dependencies listed in `requirements.txt` and run:

```bash
python twinmaint_fd001_validated.py --data_dir . --output_dir results_fd001
python extended_validation.py
python repeated_group_validation.py --data_dir . --out_dir repeated_validation_outputs
```

The first command runs the three-model comparison. The second runs five-fold GroupKFold and the separate 70/10/20 calibration sensitivity protocol, writing outputs to `extended_validation_outputs/`. The third runs the repeated engine-disjoint validation script (three configured seeds: 11, 23 and 37) and writes outputs to `repeated_validation_outputs/`. These commands can be run independently; the extended scripts are additional validation protocols, not replacements for the main comparison.
