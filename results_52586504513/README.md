# Authoritative CI result snapshot — run 52586504513

This directory contains a compact, machine-readable summary of the fresh GitHub Actions run [52586504513](https://github.com/hemant130384/TwinMaint-IoT/actions/runs/52586504513). The run completed successfully on the fresh rerun branch.

The full Actions artifact contains prediction-level outputs, sensor replay data and fitted model files. Its recorded archive size is 132,843,533 bytes and SHA-256 is `027555b71ccdf6c8013ca576ea9e52a392c935399ab4f3d7141d319537902f24`.

Files:
- `metrics_summary.json` and `model_comparison.csv`: common 80/20 three-model benchmark.
- `five_fold_group_cv.csv` and `five_fold_group_cv_summary.json`: five-fold GroupKFold validation.
- `larger_calibration_diagnostic.json`: separate 70/10/20 calibration sensitivity.
- `repeated_group_validation_results.csv` and `repeated_group_validation_summary.csv`: repeated engine-disjoint validation.

Protocol separation:
- The common 80/20 comparison is not the historical 80/10/10 Extra Trees calibration and alert protocol.
- The 70/10/20 calibration sensitivity is separate, not a replacement for the 80/10/10 headline protocol.
- Repeated holdouts are training-engine validation estimates, not independent test replications.
- NASA C-MAPSS FD001 is simulated turbofan benchmark data, not live industrial telemetry.
- Successful GitHub-hosted execution is not independent clean-machine reproduction or field validation.

Existing root-level result files are retained as historical records until individual supersession and manuscript dependencies are reviewed. Do not cite them as the latest run after this snapshot is merged.
