# Repository upload status

## Present in the GitHub repository

- Repository overview, citation metadata, licence, data provenance and publication declarations.
- Python source scripts and experiment runners.
- NASA C-MAPSS FD001 data files and checksum manifests.
- Archived experiment result tables, JSON metrics, prediction exports, validation outputs and diagnostic plots.
- Supporting documentation, including digital-twin scope, results summary, reproducibility notes and reference-verification notes.
- Manuscript DOCX and PDF (currently archived versions; not replaced by the separately revised local manuscript).

## Completed verification

- Independently recomputed SHA-256 values for `train_FD001.txt`, `test_FD001.txt`, and `RUL_FD001.txt`; all three match both repository checksum manifests.
- GitHub Actions run [52575273897](https://github.com/hemant130384/TwinMaint-IoT/actions/runs/52575273897) completed successfully using pinned direct dependencies, including compilation, all experiment protocols and artifact upload.
- Fresh headline metrics reproduced to displayed precision across the artifact-enabled and pinned-dependency runs documented in the audit report.
- Direct dependencies are pinned in `requirements.txt`.
- The manuscript DOCX/PDF source blobs were byte-identical to the versions previously archived in the repository; revised local copies have not yet been uploaded.

## Findings and remaining publication actions

- The current fresh results are documented in `FINAL_EXPERIMENTS_README.md` and the reproducibility audit. Historical archived results are not silently overwritten or mixed with the fresh run.
- The separately revised manuscript is being reconciled to the selected experiment record; it is not yet the repository manuscript.
- Reference metadata was cross-checked. Sentence-level source support and target-journal citation formatting remain to be confirmed.
- No GitHub release or TwinMaint-IoT software Zenodo archive/DOI has been created. DOI `10.5281/zenodo.15346912` is the NASA dataset DOI, not the software DOI.
- PR #1 was merged into `main` (merge commit `82afabc5a86d812770a6c81063122567bbd603c6`). This review branch contains follow-up corrections to the auxiliary-validation protocol description and stale documentation.

A successful CI run confirms execution and repeatability in the recorded GitHub-hosted environment. It does not establish independent external validation, deployment readiness, or a fully operational digital twin.
