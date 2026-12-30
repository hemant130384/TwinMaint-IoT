# Independent clean-environment reproduction record

**Date:** 30 December 2026  
**Status:** PASS

## Run provenance

- GitHub Actions workflow: [Clean-environment reproduction](https://github.com/hemant130384/TwinMaint-IoT/actions/runs/52717758883)
- Run ID: `52717758883`
- Run conclusion: `success`
- Source branch: `main`
- Exact source commit: `bdf38664e481e685d07d1451be6d8386dbfbe3a7`
- Runner: GitHub-hosted `ubuntu-26.04` fresh VM
- Python: `3.11.18`
- Environment: newly created virtual environment; no project cache used
- Dependencies: installed from `requirements-lock.txt`; captured `pip freeze` matches the earlier main-branch run.

## Completed steps

All steps passed: checkout of the exact main commit, Python setup, creation of a fresh virtual environment, locked dependency installation, runtime capture, compilation of all three experiment scripts, primary three-model benchmark, extended validation, repeated grouped validation, and artifact upload.

## Artifact integrity

- Artifact ID: `18227810206`
- Artifact name: `twinmaint-clean-environment-reproduction-52717758883`
- Size: 132,844,122 bytes
- GitHub artifact digest: `sha256:fef193e8d3396b38a0bec72f286af6cc12b26a54ebc78096f421921ffbc49a0c`
- Downloaded ZIP SHA-256 independently recomputed: `fef193e8d3396b38a0bec72f286af6cc12b26a54ebc78096f421921ffbc49a0c`
- Contents: 17 files, including model outputs, metrics, predictions, replay state, five-fold validation, repeated grouped validation and runtime versions.

## Reproduction comparison

The clean run was compared with the earlier successful final-main run `52711981779` (commit `9f283225fa101a1ae87866cd381896976c9fd3e1`).

- Python and all captured dependency versions match.
- SHA-256 values for `train_FD001.txt`, `test_FD001.txt`, and `RUL_FD001.txt` match exactly.
- All three model families, validation metrics, official-test metrics and selected model (Extra Trees by validation MAE) match to the manuscript's reported precision.
- Five-fold GroupKFold and repeated grouped validation summaries match to reported precision.
- Differences at the last floating-point digits in some CSV values are numerical representation noise (approximately 1e-12 or smaller), not substantive metric differences.

## Conclusion and boundary

The repository's primary experiment, extended validation and repeated grouped validation have now passed an independent fresh GitHub-hosted runner reproduction using the locked environment. This supports computational reproducibility on the documented GitHub-hosted Ubuntu environment. It is not an external replication by an independent research group, a different operating-system validation, or industrial/physical digital-twin validation.

This record does not by itself close the separate manuscript-archive binary replacement gate or authorize minting a software DOI.
