# Chromatinopathy Virtual Lab — Dataset catalog

Initial search 2026-12-15, status updated through the 003C comparative follow-up. Candidate inventory with study-specific checks only. Priorities are provisional. PCW means weeks post-conception; do not silently equate with gestational weeks. Samples, libraries, cells and donors are distinct units. Check licenses, donor metadata, feature presence, raw-count semantics, independence and bounded acquisition before use. No individual genotype or clinical records requested.

## Reference datasets

| ID | Resource / access | Use | Main limitation / next check |
|---|---|---|---|
| REF-000 | Cao et al. 2020, [GSE156793](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE156793), DOI 10.1126/science.aba7721 | Discovery data for 001A/001B and the age-pooled brain pilot | Brain failed exact-week donor gate; not independent validation of 001B |
| REF-001 | Velmeshev et al. 2023, [CELLxGENE](https://cellxgene.cziscience.com/collections/bacccb91-066d-4453-b70e-59de0b4598cd) | >700k nuclei, 106 donor labels across prenatal and postnatal development | 001C screened metadata and analyzed Ramos nuclei. Includes Herring and Ramos (REF-003/004). Four exact-week populations passed, all week 23 |
| REF-002 | Braun et al. 2023, [HCA](https://explore.data.humancellatlas.org/projects/cbd2911f-252b-4428-abde-69e270aefdfc), [data](https://github.com/linnarsson-lab/developing-human-brain), DOI 10.1126/science.adf1226 | Early brain, 5–14 PCW; processed matrices available | 001C metadata screen of 26 labels found 27 supported completed-week populations. Earlier cells cannot validate later nuclei |
| REF-003 | Herring et al. 2022, [GSE168408](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE168408) | PFC maturation; 29 RNA samples, 17 ATAC samples | Check prenatal strata, paired donors, raw matrices |
| REF-004 | Ramos et al. 2022, [GSE217511](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE217511), DOI 10.1038/s41467-022-34975-2 | 15 prenatal samples, 3 adult controls; gliogenesis | Ramos subset used in 001C via REF-001. Verify donor overlap before reuse |
| REF-005 | Molecular and cellular dynamics of the developing human neocortex (2025), [CELLxGENE](https://cellxgene.cziscience.com/collections/ad2149fc-19c5-41de-8cfe-44710fbada73), DOI 10.1038/s41586-024-08351-7 | 38 samples; RNA/ATAC across development | [001E](../../experiments/001-developmental-expression/001e/findings.md) found two donor labels in band, one possible pair at ≥100 per side |
| REF-006 | Polioudakis et al. 2019, DOI 10.1016/j.neuron.2019.06.011 | ~40k cortical cells; midgestation | Small donor count; public processed access to verify |
| REF-007 | [BrainSpan](https://brain-map.org/support/documentation/developing-human-reference-atlases) | Orthogonal bulk developmental expression | Composition confounds; confirm age and count/normalization metadata |
| REF-008 | [Developing Heart Cell Atlas](https://www.heartcellatlas.org/foetal.html), DOI 10.1038/s41586-026-11125-y | Euploid heart 4–20 PCW; target independent endothelial/endocardial comparison | [001D](../../experiments/001-developmental-expression/001d/README.md) candidate. Portal lists raw and normalized RNA objects. Verify weekly support, assay and independent donors |
| REF-009 | Human Developmental Cell Atlas, [2026 preprint](https://doi.org/10.64898/2026.03.30.714220) | Integrated ~4.6M observations, 186 reported individuals, 4–22 PCW | Integrated source overlaps; confirm availability and counts; not automatically independent |

## SETD5 perturbation

| ID | Resource | Use | Main limitation |
|---|---|---|---|
| PERT-001 | [GSE103912](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE103912) | Mouse neural progenitors, 3 WT and 3 heterozygous clones | Clone independence and count availability |
| PERT-002 | [GSE120960](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE120960) | E18.5 mouse neuronal scRNA-seq, 2 samples/genotype, processed CSV 121.9 MB | [003B](../../experiments/003b-mouse-perturbation/findings.md) retains historical prefix-level calculations on LogNormalize-compatible values. Strict biological-unit audit STOP; downstream analysis requires verified independence and approved crosswalk |
| PERT-003 | [GSE222188](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE222188) | Mouse NSCs, high oxygen, 3 samples/genotype; DESeq2 table 2 MB | Related to PERT-001; not independent by default; processed results not raw counts |
| PERT-004 | [GSE127004](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE127004) | Chromatin-bound RNA time series after DRB release | Related to Sessa study; mechanistic assay |
| PERT-005 | [GSE278070](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE278070) | Human iPSC-derived astrocyte multiome, SETD5 missense variant | Non-isogenic comparison; variant mechanism uncertain; do not assume haploinsufficiency |
| PERT-006 | Deliu et al. 2018, [GSE119498](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE119498), DOI 10.1038/s41593-018-0266-2 | 35 samples, E9.5 embryos and home-cage or fear-conditioning conditions (003C metadata audit) | Audit exact factorial design, biological replicates and stages |

**[003C audit](../../experiments/003c-developmental-trajectories/provenance.md), 27 December 2026.** MOUSEOME · Schwarz et al., [GSE328363](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE328363), [Nature 2026](https://doi.org/10.1038/s41586-026-10679-1). Mouse forebrain and cerebellum multiome, 251 retained tissue samples across 45 multiplexes. Metadata and published tables audited. Setd5 and WT share no E14.5 multiplex. The [follow-up](../../experiments/003c-developmental-trajectories/followup/README.md) matched 215 cortical samples across three CELLxGENE objects. Two Kmt5b samples account for the P4 total discrepancy. The reason for their omission is unknown. RNA matrix layers and reuse terms remain unchecked.

## Comparative perturbation and regulatory resources

| ID | Resource | Use | Main limitation |
|---|---|---|---|
| COMP-001 | Li et al. 2023 CHOOSE, [Zenodo 7083558](https://zenodo.org/records/7083558), E-MTAB-13148/13140/13144, DOI 10.1038/s41586-023-06473-y | Mosaic human organoid perturbation including SETD5, ARID1B, CHD8, KDM6A. [DataCite metadata](https://api.datacite.org/dois/10.5281/zenodo.7083558) identify the supplementary deposit. | Zenodo file inspection was blocked during planning. [003E](../../experiments/003e-human-neural-perturbation/README.md) needs guide assignment, nesting, access and dose checks. |
| COMP-002 | Fernandez Garcia et al. 2026, [GSE319096](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE319096), [resource table](https://doi.org/10.5281/zenodo.19457279), DOI 10.1038/s41593-026-02247-7 | SETD5 and eight other genes perturbed across four induced neural states; compare response patterns | [003A](../../experiments/003a-novelty/README.md) checked published summaries. 4.9 GB GEO archive exceeds budget. Verify dose, biological replication and line/stage confounding |
| COMP-003 | Gordon et al., [GSE271853](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE271853) | 70 iPSC lines, eight ASD-associated mutation classes, four organoid timepoints | Some raw data controlled; public processed bulk matrix 13.4 MB, scRNA RDS 9.3 GB; confirm genes and sample design |
| COMP-004 | Lattke et al. 2026, [GSE305146](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE305146), DOI 10.1038/s41591-026-04211-1 | 15 control and 15 trisomy-21 fetal cortical samples, 10–20 PCW | Multigene dosage perturbation, not a chromatinopathy-specific control; large files |
| COMP-005 | [Andersen et al.](https://doi.org/10.1038/s41586-026-11236-6), [GSE332574](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE332574) | [GSE307246](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE307246) mosaic cerebral organoids and [GSE305954](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE305954) human neural progenitors, knockdown designs | Check SETD5 coverage separately per arm, shared line, independent differentiations, guide controls, terms and file sizes. |
| REG-001 | Mannens et al. 2024, DOI 10.1038/s41586-024-07234-1 | Brain accessibility and paired RNA, 6–13 PCW | Verify overlap with Braun; accessibility is not SETD5 occupancy |
| REG-002 | Sessa et al., [GSE104274](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE104274) | Mouse NSC ChIP-seq, SETD5 binding and histone marks | Related to PERT-001/004; evaluate assay specificity and conflicting catalytic interpretations |

## Additional candidates and decisions

Planning checks on 30 December 2026 used GEO Series metadata, the Andersen article and data availability statement, the heart atlas portal, DataCite and the HPO release listing. No biological files were acquired.

- **REF-010** · [GSE153164](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE153164), [GSE153162 RNA](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE153162), [article](https://doi.org/10.1038/s41586-021-03670-5). GEO design includes embryonic mouse somatosensory cortex around E14.5. [003D](../../experiments/003d-heterochrony/README.md) candidate only. Verify independent animals, coverage, age–batch separation and transfer to nuclei. The [Mouseome comparison](../../experiments/003c-developmental-trajectories/comparative/README.md) leaves direct E14.5 Setd5–WT confounding unresolved.
- **PHENO-001** · [HPO release v2026-12-09](https://github.com/obophenotype/human-phenotype-ontology/releases/tag/v2026-12-09). Asset listing only. [006A](../../experiments/006a-phenotypic-specificity/README.md) requires separate ontology, annotation and upstream source rights checks and an audit of curation independence.
- **001E candidates** · Consult the [screen register](../../experiments/001-developmental-expression/001e/results/sources.csv) and [coverage decisions](../../experiments/001-developmental-expression/001e/findings.md) before repeating a cohort search. The Wang, Zhu and Lattke screens were metadata only.

These additions reflect record and metadata checks, not new biological analyses. Inclusion implies no legal permission, successful download, independence or suitability. Follow the [roadmap](../../experiments/ROADMAP.md) and each study's latest gates.
