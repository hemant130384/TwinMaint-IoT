# TwinMaint-IoT reproducibility and manuscript audit

Audit updated: 30 December 2026.

## 1. Repository state and authoritative run

The current main branch contains the compact authoritative result snapshot under results_52586504513/. GitHub Actions run 52586504513 completed successfully on a pull-request merge ref (head 32d3fc7b9672ba7182531561fe5736dd6beab164; merge ref 105d7be777587938033284bf66c7e18ae3ac14c2). It is not a run on the final main commit and is not an independent clean-machine reproduction.

The run installed the direct requirements, recorded the complete pip environment, compiled all three experiment scripts, ran the main three-model benchmark, extended validation and repeated group validation, and uploaded an artifact. All steps completed successfully. Artifact ID: 18172607054; size: 132,843,533 bytes; GitHub digest and independently recomputed downloaded ZIP SHA-256: 027555b71ccdf6c8013ca576ea9e52a392c935399ab4f3d7141d319537902f24.

## 2. Authoritative metrics and protocol boundaries

Common 80/20 three-model comparison (seed 42; 80 fitting and 20 validation engines; 400-tree RF and ET; 250-iteration HGB):

| Model | Validation MAE | Test MAE | Test RMSE | Test R² | NASA score |
|---|---:|---:|---:|---:|---:|
| Random Forest | 9.9394 | 13.7798 | 18.7723 | 0.7959 | 637.2233 |
| Extra Trees | 9.6191 | 13.6786 | 18.8026 | 0.7953 | 603.0076 |
| HistGradientBoosting | 10.1939 | 14.7616 | 19.8090 | 0.7728 | 724.4210 |

Extra Trees is selected by validation MAE. Random Forest has slightly lower official-test RMSE and higher R²; test metrics are descriptive and do not change model selection.

Five-fold GroupKFold, Extra Trees 100 trees: MAE 11.0806 ± 0.6914; RMSE 16.2791 ± 0.7418; R² 0.8471 ± 0.0136 (mean ± sample SD).

Three repeated GroupShuffleSplit holdouts, seeds 11, 23, 37, Extra Trees 100 trees: MAE 11.2680 ± 0.1857; RMSE 16.6816 ± 0.4822; R² 0.8385 ± 0.0081. Validation engines may overlap across repeats; these are not independent replications.

Separate 70/10/20 calibration sensitivity: 70 fit, 10 auxiliary-validation, 20 calibration engines; Extra Trees 400 trees; q90 143.2721 cycles; terminal test coverage 100/100; mean zero-clipped interval width 218.0538 cycles; test MAE 13.8415, RMSE 18.7862, R² 0.7956. Auxiliary validation is descriptive only. The interval is wide and exchangeability is uncertain because calibration trajectories are complete while official test trajectories are truncated.

Historical 80/10/10 Extra Trees-only protocol is separate: 80 fit, 10 auxiliary-validation, 10 calibration engines; terminal test MAE 13.8253, RMSE 18.9669, R² 0.7917; q90 61.2679; interval width 111.3775; 30-cycle alert count 19/100 observed prefixes. It is not the 80/20 three-model comparison. The separate 100-tree rerun is sensitivity-only.

## 3. Code and workflow

The primary runner implements engine-disjoint GroupShuffleSplit, training-only RUL cap 125, trailing five-cycle sensor features, median imputation, three model candidates, validation-MAE selection and refitting on all 100 training engines before official terminal-snapshot evaluation. The extended script implements five-fold GroupKFold and separate 70/10/20 sensitivity. The repeated script implements three engine-disjoint holdouts. The historical 400-tree and 100-tree rerun scripts remain distinct.

The 52586504513 artifact contains the three fitted model files, test predictions, ground-truth evaluation-only data, model-generated sensor replay state and validation outputs. Replay rows are explicitly model estimates plus observed sensor snapshots; they are not live twin telemetry.

Direct dependencies are pinned in requirements.txt. requirements-lock.txt now records the transitive versions captured from the successful run. The workflow has been updated to install the lock and trigger on main pushes as well as pull requests. A post-update main-branch run still needs to be observed and inspected. A separate clean-machine reproduction remains outstanding.

## 4. Dataset integrity

Run 52586504513 recorded the same SHA-256 values as the repository manifests:

- train_FD001.txt: 963b5e22825b34d8b21c69e1aeb4af3e647050eb672ee8834ba4b5d91d2de0f8
- test_FD001.txt: 3cda7109ce17bafb5443f2ac926cfcf88154b941b8c4cf95eb55d1ddd6f52851
- RUL_FD001.txt: a19c8ec94931949d0485bdc35118206e9c81c4547b422efb9cf86f4ceddbceca

NASA C-MAPSS FD001 is simulated turbofan run-to-failure data, not live industrial telemetry. The official test set is a fixed set of 100 truncated engine trajectories.

## 5. Manuscript and references

The local final-submission DOCX and PDF contain six tables and three figures. The main comparison, five-fold, repeated holdout, 70/10/20 and historical 80/10/10 values match the appropriate authoritative or historical output files. Protocols are explicitly separated. The manuscript correctly states that the implementation is an offline predictive-maintenance prototype and that the CI run was on a pull-request branch, not post-merge main or clean-machine reproduction.

The eight bibliography entries have been checked for bibliographic identity and metadata. The claim-audit record documents the source support reviewed for each reference. This is not a substitute for a journal-specific citation style review or independent scholarly judgement of every contextual sentence.

The local final-submission DOCX/PDF are not yet the GitHub repository's archived manuscript binaries. Those binaries must be replaced only with the exact final files and verified byte-for-byte after upload.

## 6. Release gates

- Observe and inspect a successful run on the updated final main branch using requirements-lock.txt.
- Confirm its metrics and data hashes match the final manuscript and compact snapshot.
- Perform a separate clean-environment reproduction if claiming that level of reproducibility.
- Upload final DOCX/PDF to GitHub and verify exact binary hashes.
- Create the versioned software release and software DOI only after these gates.

DOI 10.5281/zenodo.15346912 is the NASA dataset DOI, not the TwinMaint-IoT software DOI. No software DOI has been created.
