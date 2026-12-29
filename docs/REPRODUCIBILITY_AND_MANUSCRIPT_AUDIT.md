# TwinMaint-IoT reproducibility and manuscript audit

Audit scope: repository review branch, successful GitHub Actions execution, archived outputs, and the nine-page manuscript text indexed in the project Library. The manuscript DOCX/PDF in GitHub were not edited.

## 1. Execution evidence

Initial full execution: [GitHub Actions run 52572544696](https://github.com/hemant130384/TwinMaint-IoT/actions/runs/52572544696), completed successfully on Python 3.11.18. The job installed NumPy 2.4.6, pandas 3.1.2, scikit-learn 1.9.1, matplotlib 3.11.2 and joblib 1.6.0; compiled all three scripts; ran the main three-model benchmark, extended validation, and three-seed repeated group validation.

The follow-up workflow pins the direct dependencies and is configured to upload the generated output directories as a 90-day Actions artifact. Its successful completion and artifact availability are a separate check; the initial run did not upload artifacts.

## 2. Fresh run metrics

### Main three-model terminal-snapshot test results

| Model | MAE | RMSE | R² | NASA asymmetric score |
|---|---:|---:|---:|---:|
| Random Forest | 13.7798 | 18.7723 | 0.7959 | 637.2233 |
| Extra Trees | 13.6786 | 18.8026 | 0.7953 | 603.0076 |
| HistGradientBoosting | 14.7616 | 19.8090 | 0.7728 | 724.4210 |

Extra Trees remains selected using validation MAE, not official test outcomes.

### Five-fold GroupKFold

Fresh execution summary: MAE 11.0806 (SD 0.6914), RMSE 16.2791 (SD 0.7418), R² 0.8471 (SD 0.0136). These values differ from the archived five-fold summary (MAE 10.9372 ± 1.1981; RMSE 16.0244 ± 1.4523; R² 0.8512 ± 0.0261). Do not combine the two. The archived fold table remains archived; the fresh run outputs should be retained as a distinct execution record.

### 70/10/20 calibration sensitivity

Fresh run: 70 fit / 10 selection / 20 calibration engines; q90 = 143.2721 cycles; terminal test MAE 13.8415, RMSE 18.7862, R² 0.7956; empirical coverage 100/100; mean zero-clipped interval width 218.0538 cycles. Archived values were MAE 13.8581, RMSE 18.8084, R² 0.7951 and width 218.0468. Both versions show a very wide interval and must be described as exploratory, not a deployment guarantee.

### Three repeated engine-group holdouts

| Seed | MAE | RMSE | R² |
|---|---:|---:|---:|
| 11 | 11.2042 | 16.8797 | 0.8360 |
| 23 | 11.1226 | 16.1319 | 0.8476 |
| 37 | 11.4773 | 17.0331 | 0.8319 |
| Mean ± SD | 11.2680 ± 0.1857 | 16.6816 ± 0.4822 | 0.8385 ± 0.0081 |

These are training-engine validation holdouts, not official test results or independent external replications.

## 3. Manuscript consistency findings

The manuscript's headline three-model results are consistent with the archived main comparison, not the fresh run above. The manuscript's five-fold GroupKFold values also match the archived table, not the fresh run. The 70/10/20 calibration point estimates differ slightly from the fresh execution. Before submission, choose one authoritative results set, retain its exact run outputs, and update all affected abstract, Results, Conclusion, tables and repository records together. Do not cherry-pick the better values or mix protocols.

The manuscript's RQ2 asks about sensitivity across repeated grouped partitions. The methods and discussion mention the three-seed repeated GroupShuffleSplit check, but the main results section does not present the three seed-level values. The new table above should be incorporated only if the authors decide to report that supplementary experiment in the manuscript.

The manuscript clearly distinguishes the proposed five-layer architecture from the implemented offline predictive-maintenance prototype. It explicitly states that live telemetry, physical-to-virtual synchronisation, two-way control, operational maintenance validation and edge profiling were not implemented. Preserve these scope limitations.

## 4. Reference verification

The eight reference records were checked against publisher, PubMed/PMC, ScienceDirect, Zenodo or conference metadata available during this audit:

1. Abdullahi, Longo and Samie (2024), Sensors 24(8), 2663, DOI 10.3390/s24082663 — title, authors, journal, year and DOI agree with publisher metadata.
2. Abd Wahab et al. (2024), PeerJ Computer Science 10:e1943, DOI 10.7717/peerj-cs.1943 — title, seven authors, year, volume/article number and DOI agree with PubMed/PMC metadata.
3. Ma et al. (2025), Mechanical Systems and Signal Processing 232, 112770, DOI 10.1016/j.ymssp.2025.112770 — title, six authors, journal, year and article number agree with ScienceDirect metadata.
4. Tezcan and Kuscu (2026), Engineering Proceedings 150(1), 75, DOI 10.3390/engproc2026150075 — title, two authors, proceedings publication, year and article number agree with MDPI metadata.
5. Yıldırım and Afşer (2025), Applied Sciences 15(18), 9945, DOI 10.3390/app15189945 — title, two authors, year, volume/issue, article number and DOI agree with indexed bibliographic metadata.
6. Saxena, Goebel, Simon and Eklund (2008), PHM conference proceedings, pp. 1–9, DOI 10.1109/PHM.2008.4711414 — title, authors, venue and DOI agree with bibliographic metadata.
7. NASA PCoE Turbofan Engine Degradation Simulation, Zenodo record 15346912, version 2, DOI 10.5281/zenodo.15346912 — record title, NASA creator, version and DOI agree with Zenodo.
8. Saxena et al. (2008), “Metrics for evaluating performance of prognostic techniques,” PHM conference proceedings, pp. 1–17, DOI 10.1109/PHM.2008.4711436 — title, author list, venue and DOI agree with conference bibliographic metadata.

This is a metadata cross-check, not a full scholarly assessment of whether every cited source supports each surrounding sentence. Publisher style and final citation formatting still depend on the target journal.

## 5. Submission readiness and controlled items

- Dataset checksums were independently recalculated from the GitHub dataset files and match both repository manifests.
- The GitHub manuscript DOCX/PDF blobs were confirmed unchanged between main and the review branch.
- No manuscript edits are included in this review branch.
- The software DOI is not yet available. DOI 10.5281/zenodo.15346912 is the NASA dataset DOI, not the TwinMaint-IoT software DOI.
- No GitHub release or software Zenodo archive has been created in this audit.
- PR #1 remains a draft review PR; it has not been merged to main.

A successful CI run establishes execution in the recorded environment. It does not establish independent external validation, deployment readiness, or a fully operational digital twin.


## 6. Pinned-dependency reproduction confirmation

A second complete GitHub Actions run, [52574018303](https://github.com/hemant130384/TwinMaint-IoT/actions/runs/52574018303), completed successfully using the direct dependency versions pinned in `requirements.txt`. Python compilation, the main three-model benchmark, five-fold GroupKFold, the 70/10/20 calibration sensitivity, repeated group validation, and artifact upload all passed. The resulting artifact is `twinmaint-fd001-experiment-outputs-52574018303` (132,843,407 bytes; SHA-256 digest `4b70af058a64e008873400cf061d1ff84e1ba1c28c5c8bee518baa2639cb3ea7`) and is retained by GitHub Actions until 29 March 2027.

The pinned run's headline metrics reproduce the preceding artifact to displayed precision: Extra Trees official-test MAE 13.6785708, RMSE 18.8025810, R² 0.7952729; five-fold GroupKFold MAE 11.0805810 ± 0.6913988, RMSE 16.2791079 ± 0.7418232, R² 0.8471455 ± 0.0136341; repeated three-seed holdout MAE 11.2680235 ± 0.1857348, RMSE 16.6815539 ± 0.4821514, R² 0.8385169 ± 0.0081360. This establishes repeatability across these two runs with the pinned direct dependencies and same GitHub-hosted runner environment; it is not independent replication on a separate machine or proof of deployment performance.

The downloadable pinned-run artifact is linked from the run page above. The earlier artifact-enabled run [52573506353](https://github.com/hemant130384/TwinMaint-IoT/actions/runs/52573506353) also completed successfully. The direct requirements are pinned; transitive dependency locking and a separate clean-machine reproduction remain outside the current verification.
