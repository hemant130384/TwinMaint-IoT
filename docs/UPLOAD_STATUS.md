# Repository upload status

## Present in the GitHub repository

The following categories are present in the repository root or the `docs/` directory:

- Repository overview, citation metadata, licence, data provenance and publication declarations.
- Python source scripts and experiment runners.
- NASA C-MAPSS FD001 data files: `train_FD001.txt`, `test_FD001.txt`, `RUL_FD001.txt`, and `readme.txt`.
- Dataset checksum manifests: `DATA_SHA256SUMS.txt` and `NASA_CMAPSS_FD001_DATA_SHA256SUMS.txt`.
- Experiment result tables, JSON metrics, prediction exports, validation outputs and diagnostic plots.
- Supporting documentation, including the digital-twin scope, results summary, reproducibility status and reference-verification notes.
- Manuscript files: `TwinMaint-IoT Manuscript.docx` and `TwinMaint-IoT Manuscript.pdf`.

## Verification still outstanding

- Independently recompute SHA-256 for the three dataset files in the current GitHub repository and compare them with the checksum manifests.
- Run fresh Python syntax checks and execute the documented scripts in a suitable environment.
- Complete a fresh end-to-end rerun of the full three-model experiment and reconcile generated outputs with the archived results.
- Complete final reference and publication-readiness checks.

A file being present in GitHub does not by itself establish that its contents have been independently reproduced or scientifically validated. A complete fresh end-to-end rerun is not claimed. Manuscript files are listed for inventory only; this audit does not authorize editing or replacing them.
