# TwinMaint-IoT reproducibility and manuscript audit

Audit updated: 29 December 2026.

## 1. Repository and execution status

PR #1 was merged into `main` (merge commit `82afabc5a86d812770a6c81063122567bbd603c6`). PR #2, from `audit-protocol-docs-2026-12-29`, was subsequently squash-merged into `main` on 29 December 2026 (merge commit `640be66f749a1ac9db2fa10bdae5be4fa8804114`).

Pinned GitHub Actions run [52575273897](https://github.com/hemant130384/TwinMaint-IoT/actions/runs/52575273897) completed successfully. It compiled and ran the main FD001 benchmark, five-fold grouped validation, the 70/10/20 calibration sensitivity and three-seed repeated grouped holdouts, then uploaded experiment outputs. Artifact SHA-256: `3eecd9dbc26be75017da86c25a956a629fc6e68d720579f567860a28895384e4`. This confirms execution in that GitHub-hosted environment; it is not an independent clean-machine reproduction or external validation. Direct dependencies are pinned, but transitive dependency locking and a separate clean-machine reproduction remain outstanding.

## 2. Pinned-run results

### Common-split three-model comparison

| Model | Validation MAE | Validation RMSE | Validation R² | Test MAE | Test RMSE | Test R² | Test NASA score |
|---|---:|---:|---:|---:|---:|---:|---:|
| Random Forest | 9.9394 | 14.9897 | 0.8709 | 13.7798 | 18.7723 | 0.7959 | 637.2233 |
| Extra Trees | 9.6191 | 14.4368 | 0.8802 | 13.6786 | 18.8026 | 0.7953 | 603.0076 |
| HistGradientBoosting | 10.1939 | 15.2125 | 0.8670 | 14.7616 | 19.8090 | 0.7728 | 724.4210 |

Extra Trees is selected by validation MAE. Random Forest has slightly lower official-test RMSE and slightly higher test R²; official-test metrics are descriptive and were not used for model selection. The model configurations are not a matched-compute comparison.

### Five-fold GroupKFold

Extra Trees: MAE 11.0806 ± 0.6914; RMSE 16.2791 ± 0.7418; R² 0.8471 ± 0.0136 (mean ± sample SD). The official test set was not used in this cross-validation.

### Repeated grouped holdouts

Seeds 11, 23 and 37 produced MAEs 11.2042, 11.1226 and 11.4773; mean ± SD 11.2680 ± 0.1857. Mean RMSE 16.6816 ± 0.4822; mean R² 0.8385 ± 0.0081. Validation groups may overlap across repetitions; these are not independent replications.

### 70/10/20 calibration sensitivity

The split is 70 fitting / 10 auxiliary-validation / 20 calibration engines. The 10 auxiliary-validation engines are scored descriptively only and are not used for hyperparameter tuning or model selection. q90 = 143.2721 cycles (finite-sample rank 19/20); official terminal-snapshot test coverage 100/100, with mean zero-clipped interval width 218.0538 cycles. Under this separate protocol, test MAE 13.8415, RMSE 18.7862 and R² 0.7956. The interval is very wide. Calibration uses complete trajectories while official test trajectories are truncated; exchangeability is uncertain and benchmark coverage is not a deployment guarantee.

## 3. Manuscript reconciliation

The revised local manuscript is `TwinMaint-IoT_Manuscript_Revised_Results_2026-12-29.docx` with a corresponding nine-page A4 PDF. Its abstract, common-split model comparison, five-fold summary, repeated holdouts, 70/10/20 calibration sensitivity, alert analysis and conclusion were checked against the pinned metrics and protocol descriptions. During this audit, two manuscript passages incorrectly called the 10-engine 70/10/20 partition “selection”; these were corrected to “auxiliary validation” and explicitly state that this partition is descriptive only. The PDF was regenerated from the corrected DOCX.

The revised local manuscript has NOT yet replaced the Word/PDF files in GitHub. A further local reconciliation pass added the successful fresh GitHub Actions verification run (52586504513) to Section 6.6; the manuscript's common-split, GroupKFold, repeated-holdout and 70/10/20 calibration values were checked against the fresh run artifact. The regenerated PDF remains nine A4 pages and a page-boundary text check found no overflow. Local reconciled files: `TwinMaint-IoT_Manuscript_FreshCI_Reconciled_2026-12-30.docx` and `TwinMaint-IoT_Manuscript_FreshCI_Reconciled_2026-12-30.pdf`. Do not treat the GitHub manuscript binaries as the revised copy until replacement and verification are completed. Figure and table captions run sequentially (Figures 1–3; Tables 1–6); the regenerated PDF is nine A4 pages and visual inspection found no page-edge overflow in the figures/tables. Final journal-specific formatting cannot be confirmed without a target journal.

## 4. Reference audit — scope and limits

The eight bibliography records were checked for bibliographic identity (title, author list, venue/year and DOI) against publisher, PubMed/PMC, IEEE and Zenodo records. The metadata for references [1]–[8] is consistent with the records located. Representative source records include PubMed for [1], the university repository/PeerJ record for [2], ScienceDirect for [3], MDPI for [4] and [5], IEEE Xplore for [6] and [8], and Zenodo for [7].

This is a bibliographic metadata check, not a complete sentence-by-sentence assessment that every source supports every claim in the manuscript. The manuscript's broad contextual statements still require scholarly judgement and a target-journal style pass. No claim of a completed full claim-to-source audit is made.

## 5. Data, scope and publication declarations

The repository FD001 data checksums were independently recalculated and match both checksum manifests. NASA C-MAPSS FD001 is a simulated turbofan run-to-failure benchmark, not live industrial telemetry. The manuscript correctly limits the implemented work to an offline predictive-maintenance prototype and model-generated state replay; live telemetry, physical-to-virtual synchronisation, two-way control, edge profiling and industrial maintenance validation were not implemented.

DOI `10.5281/zenodo.15346912` identifies the NASA dataset, not the TwinMaint-IoT software. No TwinMaint-IoT software Zenodo archive/DOI or GitHub release has yet been created. The code licence does not license the manuscript, dataset or third-party materials.

## 6. Outstanding checks before submission

- Trigger and inspect a fresh CI run on merged `main` commit `640be66f749a1ac9db2fa10bdae5be4fa8804114`; no run is currently reported for that commit.
- Upload the corrected local DOCX/PDF to GitHub only after final file-level verification; then verify downloaded GitHub blobs match the local files.
- Complete sentence-level claim-to-reference review and apply the selected journal's author instructions.
- Create and verify a versioned software release/archive and software DOI only if the authors choose to publish one.

A successful CI run does not establish independent external validation, deployment readiness or a fully operational digital twin.
