# Results summary

The common-split 80/20 comparison used Random Forest (400 trees), Extra Trees (400 trees), and HistGradientBoosting (250 iterations). Extra Trees was selected using validation MAE (9.6203 cycles). Its official FD001 terminal-snapshot test metrics were MAE 13.7198 cycles, RMSE 18.8396 cycles, and R² 0.7945. Random Forest had slightly better test RMSE and R²; test metrics were not used to re-select the model.

Five-fold GroupKFold Extra Trees results: MAE 10.9372 (SD 1.1981), RMSE 16.0244 (SD 1.4523), and R² 0.8512 (SD 0.0261). A separate 70/10/20 calibration sensitivity had 100/100 empirical terminal coverage and mean zero-clipped interval width 218.0468 cycles. Calibration is exploratory and the wide intervals are weakly informative.

The archived outputs and dataset checksums were checked against documented results. A complete fresh end-to-end rerun of the full three-model comparison was not completed in the latest audit session.
