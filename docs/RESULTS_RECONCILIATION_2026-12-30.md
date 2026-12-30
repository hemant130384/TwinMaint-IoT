# Results reconciliation and provenance — 30 December 2026

## Authoritative run

The current compact result snapshot is stored under `results_52586504513/` and corresponds to GitHub Actions run [52586504513](https://github.com/hemant130384/TwinMaint-IoT/actions/runs/52586504513). The workflow completed successfully on a pull-request branch. It is evidence of successful execution in that recorded GitHub-hosted environment; it is not yet a post-merge run on the final `main` branch and is not independent clean-machine reproduction.

The full Actions artifact was retrieved and its archive listing inspected. It contains 16 files, including three fitted model files, prediction-level outputs, sensor replay state, and validation outputs. Recorded artifact size: 132,843,533 bytes. Recorded SHA-256: `027555b71ccdf6c8013ca576ea9e52a392c935399ab4f3d7141d319537902f24`. The compact summaries committed here are transcribed from the artifact outputs; the archive's recorded digest is not represented as an independently recomputed digest.

## Main 80/20 three-model benchmark

Seed 42; 100 training engines split into 80 fit and 20 validation engines; RUL cap 125 for training; trailing five-cycle features. Each candidate is refitted on all 100 training engines before evaluation on the official 100-engine test terminal snapshots.

| Model | Validation MAE | Test MAE | Test RMSE | Test R² | NASA score |
|---|---:|---:|---:|---:|---:|
| Random Forest (400 trees) | 9.9394 | 13.7798 | 18.7723 | 0.7959 | 637.2233 |
| Extra Trees (400 trees) | 9.6191 | 13.6786 | 18.8026 | 0.7953 | 603.0076 |
| HistGradientBoosting (250 iterations) | 10.1939 | 14.7616 | 19.8090 | 0.7728 | 724.4210 |

Extra Trees is selected by validation MAE. Random Forest has slightly lower test RMSE and higher test R²; these test-set differences are descriptive and must not be used to reselect the model.

## Additional validation protocols

- Five-fold GroupKFold, Extra Trees 100 trees: MAE 11.0806 ± 0.6914; RMSE 16.2791 ± 0.7418; R² 0.8471 ± 0.0136. These are fold mean ± sample SD, not confidence intervals.
- Three repeated engine-disjoint GroupShuffleSplit holdouts (seeds 11, 23, 37), Extra Trees 100 trees: MAE 11.2680 ± 0.1857; RMSE 16.6816 ± 0.4822; R² 0.8385 ± 0.0081. Validation engines may overlap across repeats; these are not independent external replications.
- Separate 70/10/20 calibration sensitivity, Extra Trees 400 trees: q90 143.2721 cycles; terminal test empirical coverage 100/100; mean zero-clipped interval width 218.0538 cycles; test MAE 13.8415, RMSE 18.7862, R² 0.7956. The interval is wide, exchangeability is uncertain because calibration uses complete run-to-failure trajectories while test trajectories are truncated, and benchmark coverage is not a deployment guarantee.

## Historical results and protocol separation

Older root-level outputs remain unchanged and are preserved as historical records. They must not be silently mixed with this run. In particular, the historical 80/10/10 Extra Trees calibration/alert protocol is distinct from the 80/20 model comparison and the 70/10/20 sensitivity protocol. Existing manuscript binaries are not replaced by this results-only change.

## Data and scope

The three source dataset hashes in `results_52586504513/metrics_summary.json` match the checksum values recorded in the repository's manifests. The benchmark is simulated turbofan run-to-failure data, not live industrial telemetry. The project remains an offline predictive-maintenance prototype; no live asset synchronisation, bidirectional control, or industrial field validation is claimed.

## Remaining release gates

1. Reconcile the manuscript's tables, figures, text and citations against the selected protocol and this exact result set.
2. Replace the archived DOCX/PDF only after the revised manuscript binaries are supplied and verified byte-for-byte.
3. Establish a transitive dependency lock and perform a separately documented clean-machine reproduction.
4. Run the workflow on the final merged `main` branch and inspect its new artifact.
5. Only after those checks, create the software release and software DOI. The NASA dataset DOI is not a software DOI.
