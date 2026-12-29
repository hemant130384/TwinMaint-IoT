# Repository upload status

## Present in the GitHub repository

- Repository overview, citation metadata, licence, data provenance and publication declarations.
- Python source scripts and experiment runners.
- NASA C-MAPSS FD001 data files and checksum manifests.
- Archived experiment result tables, JSON metrics, prediction exports, validation outputs and diagnostic plots.
- Supporting documentation, including digital-twin scope, results summary, reproducibility notes and reference-verification notes.
- Manuscript DOCX and PDF (inventory only; unchanged).

## Completed verification

- Independently recomputed SHA-256 values for `train_FD001.txt`, `test_FD001.txt`, and `RUL_FD001.txt`; all three match both repository checksum manifests.
- GitHub Actions run [52572544696](https://github.com/hemant130384/TwinMaint-IoT/actions/runs/52572544696) completed successfully on Python 3.11.
- All three experiment scripts executed successfully: the main three-model benchmark, extended validation (five-fold GroupKFold and 70/10/20 calibration sensitivity), and repeated group validation (seeds 11, 23, 37).
- Python syntax compilation passed.
- Manuscript DOCX and PDF blob identities are unchanged between `main` and the review branch.

## Remaining

- The fresh metrics differ slightly from archived results. The discrepancy is documented in `FINAL_EXPERIMENTS_README.md`; archived files have not been overwritten.
- A follow-up CI run is configured to pin the direct dependencies and upload all fresh output folders as a 90-day GitHub Actions artifact. Its completion and artifact availability must be checked before marking output archival complete.
- Final manuscript-to-results and reference verification still require a separate line-by-line audit. No manuscript edits are included in this branch.

A successful run confirms that the scripts executed in the recorded environment; it does not establish independent external validation, deployment readiness, or a fully operational digital twin.
