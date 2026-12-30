# TwinMaint-IoT reproducibility and manuscript audit

Audit updated: 30 December 2026.

## 1. Repository state and authoritative verification

The compact fresh result snapshot is stored under `results_52586504513/`. Initial fresh CI run 52586504513 completed successfully on a pull-request merge ref. The final-main verification then ran on updated main: [GitHub Actions run 52711981779](https://github.com/hemant130384/TwinMaint-IoT/actions/runs/52711981779), head commit `9f283225fa101a1ae87866cd381896976c9fd3e1`. It completed successfully on 30 December 2026. Locked dependency installation, runtime capture, compilation, main three-model benchmark, extended validation, repeated grouped validation and artifact upload all passed.

Main-run artifact ID `18224023692`; size 132,843,939 bytes; independently recomputed ZIP SHA-256 `e7ba958d0bbbcccbf5a6623426803d7b7e893763719badf228916985c9b4244c`, matching GitHub's digest.

## 2. Authoritative metrics and protocol boundaries

Common 80/20 three-model comparison (seed 42; 80 fitting and 20 validation engines; RF 400 trees, ET 400 trees, HGB 250 iterations):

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

The main-branch run 52711981779 reproduced the authoritative fresh metrics to the reported precision. Its dataset hashes match the previous fresh run and repository checksum manifests.

## 3. Code and workflow

The primary runner implements engine-disjoint GroupShuffleSplit, training-only RUL cap 125, trailing five-cycle sensor features, median imputation, three model candidates, validation-MAE selection and refitting on all 100 training engines before official terminal-snapshot evaluation. The extended script implements five-fold GroupKFold and separate 70/10/20 sensitivity. The repeated script implements three engine-disjoint holdouts. The historical 400-tree and 100-tree rerun scripts remain distinct.

The fresh CI artifacts contain three fitted model files, test predictions, ground-truth evaluation-only data, model-generated sensor replay state and validation outputs. Replay rows are model estimates plus observed sensor snapshots; they are not live twin telemetry.

Direct dependencies are pinned in `requirements.txt`; `requirements-lock.txt` records transitive versions captured from the successful run. The updated workflow installs the lock and runs on main pushes and relevant pull requests. Main-branch CI passed. A separate clean-machine reproduction remains outstanding.

## 4. Dataset integrity

Both fresh runs recorded the same SHA-256 values as the repository manifests:
- train_FD001.txt: `963b5e22825b34d8b21c69e1aeb4af3e647050eb672ee8834ba4b5d91d2de0f8`
- test_FD001.txt: `3cda7109ce17bafb5443f2ac926cfcf88154b941b8c4cf95eb55d1ddd6f52851`
- RUL_FD001.txt: `a19c8ec94931949d0485bdc35118206e9c81c4547b422efb9cf86f4ceddbceca`

NASA C-MAPSS FD001 is simulated turbofan run-to-failure data, not live industrial telemetry. The official test set is a fixed set of 100 truncated engine trajectories.

## 5. Manuscript and references

The local final-submission DOCX and PDF contain six tables and three figures. The main comparison, five-fold, repeated holdout, 70/10/20 and historical 80/10/10 values match the appropriate authoritative or historical output files. Protocols are explicitly separated. The manuscript correctly states that the implementation is an offline predictive-maintenance prototype.

The eight bibliography entries have been checked for bibliographic identity and metadata. The claim-audit record documents the source support reviewed for each reference. This is not a substitute for a journal-specific citation-style review or independent scholarly judgement of every contextual sentence.

The local final-submission DOCX/PDF are not yet the GitHub repository's archived manuscript binaries. Those binaries must be replaced only with the exact final files and verified byte-for-byte after upload.

## 6. Release gates

- Perform a separate clean-environment reproduction if claiming that level of reproducibility.
- Upload final DOCX/PDF to GitHub and verify exact binary hashes.
- Apply target-journal formatting once the journal is selected.
- Create the versioned software release and software DOI only after these gates.

DOI `10.5281/zenodo.15346912` is the NASA dataset DOI, not the TwinMaint-IoT software DOI. No software DOI has been created.


## Final visual cross-check — 30 December 2026

A second page-by-page visual inspection identified a stale metric pair in Figure 3's workflow graphic: the graphic still displayed an earlier validation MAE and earlier Extra Trees test metrics, although the abstract and result tables already reflected the authoritative final-main run. The embedded graphic was corrected to validation MAE 9.6191 cycles and terminal test MAE 13.6786, RMSE 18.8026 and R² 0.7953.

The corrected local files were regenerated and checked:
- DOCX SHA-256: `8edeccfebf9c8f2163476e5609cf761ddea0b16dd8693eec081c9788ef9a6021`
- PDF SHA-256: `ca70f1e45d297bc8e7ab31662b1e7edf3dddcc39a0153ac0f26b688a1305705f`
- PDF: 9 A4 pages; DOCX: 6 tables and 3 embedded figures.
- Extracted PDF text contains the authoritative metrics and no longer contains the superseded Figure 3 values.

These corrected binaries are local outputs at this stage. The two existing root-level GitHub manuscript binaries have not yet been replaced or verified byte-for-byte. Do not cite the local hashes as GitHub archive hashes.
