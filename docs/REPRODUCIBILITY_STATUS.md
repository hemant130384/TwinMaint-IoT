# Reproducibility status and interpretation

## Scope

TwinMaint-IoT is a digital-twin-oriented architecture with an offline predictive-maintenance prototype evaluated on NASA C-MAPSS FD001. It is not a fully operational digital twin: live telemetry, live physical-asset synchronisation, two-way control and industrial field validation have not been implemented.

## Distinct evaluation protocols

The manuscript distinguishes:
1. Original 80/10/10 fit/selection/calibration protocol, including the historical 30-cycle alert analysis.
2. Common-split 80/20 three-model comparison (Random Forest 400 trees, Extra Trees 400 trees, HistGradientBoosting 250 iterations).
3. Five-fold engine-grouped validation using Extra Trees.
4. Separate 70/10/20 calibration sensitivity using Extra Trees.

Metrics from these protocols must not be pooled. Extra Trees is selected by validation MAE; official test metrics are descriptive and must not be used to re-select the model.

## Reported benchmark results

For the common-split 80/20 comparison, Extra Trees validation MAE is 9.6203 cycles. Its official FD001 terminal-snapshot test metrics are MAE 13.7198 cycles, RMSE 18.8396 cycles and R² 0.7945. Random Forest has slightly better test RMSE and R², but this does not change validation-based model selection.

Five-fold GroupKFold Extra Trees results: MAE 10.9372 (SD 1.1981), RMSE 16.0244 (SD 1.4523), and R² 0.8512 (SD 0.0261). These are fold-dispersion summaries, not confidence intervals or independent external replications.

The separate 70/10/20 calibration sensitivity reports empirical terminal test coverage of 100/100 and mean zero-clipped interval width of 218.0468 cycles. The wide interval makes the calibration weakly informative; this is not a deployment guarantee.

## Audit qualification

The archived result files and dataset checksums were checked against documented outputs during the latest audit. A complete fresh end-to-end rerun of the full three-model comparison was not completed in that session. Do not describe the archived matched comparison as freshly independently reproduced.

## Dataset

The FD001 dataset is a simulated turbofan run-to-failure benchmark. The official test set contains 100 truncated test trajectories with one supplied terminal RUL label per engine. It is not live industrial telemetry.
