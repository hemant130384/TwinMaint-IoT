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
- GitHub Actions run [52572544696](https://github.com/hemant130384/TwinMaint-IoT/actions/runs/52572544696) completed successfully, executing all three experiment scripts.
- Artifact-enabled run [52573506353](https://github.com/hemant130384/TwinMaint-IoT/actions/runs/52573506353) completed successfully and uploaded fresh experiment outputs.
- Pinned-dependency run [52574018303](https://github.com/hemant130384/TwinMaint-IoT/actions/runs/52574018303) completed successfully, including compilation, all experiment protocols and artifact upload.
- Fresh headline metrics reproduced to displayed precision across the artifact-enabled and pinned-dependency runs.
- Direct dependencies are pinned in `requirements.txt`.
- Manuscript DOCX and PDF blob identities are unchanged between `main` and the review branch.

## Findings and remaining publication actions

- Fresh experiment metrics differ slightly from the previously archived manuscript results. The differences and authoritative fresh metrics are documented in `docs/REPRODUCIBILITY_AND_MANUSCRIPT_AUDIT.md`; the old manuscript and archived result files have not been overwritten.
- The manuscript's abstract, results tables, discussion and conclusion still need author-approved alignment to one selected results set. No manuscript edits are included in this branch.
- Reference metadata was cross-checked; sentence-level support and target-journal citation formatting remain to be confirmed.
- No GitHub release or TwinMaint-IoT software Zenodo archive/DOI has been created. DOI `10.5281/zenodo.15346912` is the NASA dataset DOI, not the software DOI.
- PR #1 remains a draft review PR and has not been merged into `main`.

A successful CI run confirms execution and repeatability in the recorded GitHub-hosted environment. It does not establish independent external validation, deployment readiness, or a fully operational digital twin.
