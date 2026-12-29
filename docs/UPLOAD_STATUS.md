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
- The pinned-run artifact SHA-256 is `3eecd9dbc26be75017da86c25a956a629fc6e68d720579f567860a28895384e4`.
- PR #1 was merged into main (merge commit `82afabc5a86d812770a6c81063122567bbd603c6`).
- Follow-up branch `audit-protocol-docs-2026-12-29` contains protocol/documentation corrections. Its changes are not yet merged. The 10-engine partition in the 70/10/20 calibration sensitivity is auxiliary validation, descriptive only, and not used for model selection or tuning.

## Revised manuscript status

A corrected local Word manuscript and regenerated nine-page A4 PDF are available in the working files, but they have not yet replaced the repository copies. During the final protocol check, the two passages that had called the 10-engine partition “selection” were corrected to “auxiliary validation”. The corrected manuscript's figures and tables were checked for sequential captions and page fit.

The eight bibliography entries have undergone a metadata cross-check. Sentence-level source support and journal-specific formatting remain outstanding. The review branch still requires a fresh CI run before merge; the earlier pinned run does not automatically validate later branch edits.

## Outstanding publication actions

- Run and pass CI on the follow-up branch/PR, then merge after review.
- Complete sentence-level claim-to-reference verification and apply the target journal's formatting requirements.
- Replace the GitHub manuscript files with the corrected local Word/PDF only after file-level verification.
- Create a GitHub release and software Zenodo archive/DOI only if desired, then verify the minted record.

DOI `10.5281/zenodo.15346912` is the NASA dataset DOI, not a TwinMaint-IoT software DOI. No software DOI or software archive has yet been created.

CI success establishes execution in the recorded GitHub-hosted environment, not independent external validation, deployment readiness or a fully operational digital twin.
