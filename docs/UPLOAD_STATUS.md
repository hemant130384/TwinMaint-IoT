# Repository upload status

## Present in GitHub

- Project overview, citation metadata, licence, dataset provenance and publication declarations.
- Python source scripts and experiment runners.
- NASA C-MAPSS FD001 data files and checksum manifests.
- Archived experiment results, predictions, validation outputs and diagnostic plots.
- Reproducibility and manuscript-audit documentation.
- Word and PDF manuscript files from the earlier archived version. These have NOT yet been replaced by the corrected local revision.

## Verified

- SHA-256 values for train_FD001.txt, test_FD001.txt and RUL_FD001.txt were independently recalculated and match both repository checksum manifests.
- Pinned GitHub Actions run [52575273897](https://github.com/hemant130384/TwinMaint-IoT/actions/runs/52575273897) completed successfully, including compilation, the main benchmark, extended validation, repeated grouped validation and artifact upload.
- Fresh GitHub Actions run [52586504513](https://github.com/hemant130384/TwinMaint-IoT/actions/runs/52586504513) completed successfully on a PR branch based directly on the then-current `main` commit `08aa5080bd0a2933c2c879d52cc7ee2dd5096ca5`. All workflow steps passed: dependency installation, compilation, main three-model benchmark, extended validation, repeated group validation and artifact upload. The only source difference from the base was a comment-only path clarification in `extended_validation.py`; no experiment logic or parameters changed.
- Fresh artifact `twinmaint-fd001-experiment-outputs-52586504513` (artifact ID `18172607054`) was downloaded and inspected. ZIP SHA-256: `027555b71ccdf6c8013ca576ea9e52a392c935399ab4f3d7141d319537902f24`; 16 output files, including model metrics, predictions, five-fold CV, calibration diagnostics and repeated-holdout results. Artifact expires 29 March 2027.
- The pinned-run artifact SHA-256 is `3eecd9dbc26be75017da86c25a956a629fc6e68d720579f567860a28895384e4`.
- PR #1 was merged into main (merge commit `82afabc5a86d812770a6c81063122567bbd603c6`).
- PR #2 was merged into `main` on 29 December 2026 (squash merge commit `640be66f749a1ac9db2fa10bdae5be4fa8804114`). The merged changes correct protocol terminology and documentation. The 10-engine partition in the 70/10/20 calibration sensitivity is auxiliary validation, descriptive only, and not used for model selection or tuning.

## Revised manuscript status

A corrected local Word manuscript and regenerated nine-page A4 PDF are available in the working files, but they have not yet replaced the repository copies. The local reconciled revision now also records fresh GitHub Actions run 52586504513 and its verification scope; its scientific result tables were checked against the fresh artifact. During the final protocol check, the two passages that had called the 10-engine partition “selection” were corrected to “auxiliary validation”. The corrected manuscript's figures and tables were checked for sequential captions and page fit.

The eight bibliography entries have undergone a metadata cross-check. Sentence-level source support and journal-specific formatting remain outstanding. PR #2 is merged. No fresh GitHub Actions run is currently reported for merge commit `640be66f749a1ac9db2fa10bdae5be4fa8804114`; the earlier pinned run does not automatically validate the merged documentation/code changes.

## Outstanding publication actions

- The fresh reproducibility workflow passed on a PR branch based on the merged `main` head; the run is a successful rerun of the same experiment code, not a separate clean-machine reproduction.
- Complete sentence-level claim-to-reference verification and apply the target journal's formatting requirements.
- Replace the GitHub manuscript files with the corrected local Word/PDF only after file-level verification.
- Create a GitHub release and software Zenodo archive/DOI only if desired, then verify the minted record.

DOI `10.5281/zenodo.15346912` is the NASA dataset DOI, not a TwinMaint-IoT software DOI. No software DOI or software archive has yet been created.

CI success establishes execution in the recorded GitHub-hosted environment, not independent external validation, deployment readiness or a fully operational digital twin.
