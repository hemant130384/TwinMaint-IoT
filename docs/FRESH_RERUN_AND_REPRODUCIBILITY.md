# Fresh rerun and reproducibility status

The repository preserves the documented experiment outputs and scripts. The archived result files and dataset checksums were checked against the documented outputs during the latest audit. A complete fresh end-to-end rerun of the full three-model comparison was not completed in that session. Do not describe this as a fresh independent reproduction.

The common-split comparison used Random Forest 400 trees, Extra Trees 400 trees, and HistGradientBoosting 250 iterations. Extra Trees was selected on validation MAE. Five-fold GroupKFold and calibration sensitivity analyses are separate protocols; their metrics must not be pooled.

The proposed digital-twin architecture is not a fully operational twin: no live telemetry, physical-asset synchronisation, two-way control, or industrial field validation is claimed.
