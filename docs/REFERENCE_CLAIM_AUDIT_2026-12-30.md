# Reference claim audit — 30 December 2026

Manuscript: *A Digital-Twin-Oriented Predictive Maintenance Framework for Industrial IoT: A Benchmark Evaluation Using NASA C-MAPSS FD001*

## Scope
The eight numbered references were checked for bibliographic identity (title, author order, venue, year, volume/issue/article number and DOI) against publisher, IEEE, PubMed/PMC and Zenodo records. In-text citation order and the claim attached to each citation were reviewed. Journal-specific style is deliberately deferred.

## Claim-to-source findings

| Ref. | Manuscript claim/use | Evidence checked | Finding |
|---|---|---|---|
| [1] | Section 1: distributed digital-twin architecture for IIoT predictive maintenance, including fog computing. | MDPI *Sensors* full text and abstract describe a distributed fog-computing DT framework for wind-turbine predictive maintenance, real-time monitoring and health management. | Supported. |
| [2] | Section 1: PdM/DT integration and implementation challenges; background on maintenance approaches. | PeerJ systematic review (34 studies) discusses PdM/DT modelling, real-time monitoring, data integration and implementation. | Broadly supported. Citation [2] added to the introductory maintenance-strategy context. Avoid implying every listed challenge is a verbatim finding without pinpoint citation. |
| [3] | Section 1: review context for DT-inspired rotating-machinery fault diagnosis and RUL prediction. | Bibliographic record confirms title, authors, *Mechanical Systems and Signal Processing* 232, article 112770 (2025), DOI. | Appropriate review-context citation; does not validate this study's results. |
| [4] | Section 2: comparative ML study using NASA C-MAPSS for RUL estimation. | MDPI publisher page confirms title/authors/DOI; abstract describes LR, RF and Gradient Boosting comparison on FD001. | Supported. Its reported metrics are not this study's results. |
| [5] | Section 2: linear classification–regression with nominal, warning and failure regions. | MDPI publisher page and methods describe LDA hyperplane regions and regression-based RUL estimation. | Supported. |
| [6] | Section 4: simulation methodology underlying FD001/C-MAPSS. | IEEE Xplore confirms title/authors/PHM 2008/DOI; abstract describes simulated engine degradation, sensor time series and run-to-failure generation. | Supported for simulation methodology. |
| [7] | Section 4: NASA PCoE Zenodo dataset record, version 2. | Zenodo record identifies NASA as creator and C-MAPSS turbofan degradation simulation; DOI verified. | Supported as dataset provenance. This DOI is for the dataset, not TwinMaint-IoT software. |
| [8] | Section 4: PHM08 prognostic performance metric framework. | IEEE Xplore confirms title/authors/PHM 2008/DOI; abstract surveys prognostics metrics and RUL performance evaluation. | Supported as metric-methodology context. |

## Citation inventory
- Section 1: [1], [2], [3]
- Section 2: [4], [5]
- Section 4: [6], [7], [8]
- All eight bibliography entries are cited; first-appearance order is [1]–[8].

## Manuscript corrections made in the local reference-audited revision
1. Added [2] to the introductory maintenance-strategy background statement.
2. Standardised bibliography punctuation and DOI presentation.
3. Added Denver, CO, USA to both PHM 2008 proceedings references.
4. Retained verified source titles, author order, years, venues, volume/issue/article numbers and DOI identifiers.

## DOI/source links
1. https://doi.org/10.3390/s24082663
2. https://doi.org/10.7717/peerj-cs.1943
3. https://doi.org/10.1016/j.ymssp.2025.112770
4. https://doi.org/10.3390/engproc2026150075
5. https://doi.org/10.3390/app15189945
6. https://doi.org/10.1109/PHM.2008.4711414
7. https://doi.org/10.5281/zenodo.15346912
8. https://doi.org/10.1109/PHM.2008.4711436

## Limits
This is a targeted audit of the eight citations used in the manuscript, not an exhaustive literature review. Journal-specific reference styling is deferred. Literature citations do not validate the manuscript's experimental results; those require separate code/data/artifact reconciliation. No software DOI has been created.
