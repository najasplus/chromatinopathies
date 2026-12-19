# Experiment 001 — Developmental expression landscape of chromatinopathy genes


See also the [age-pooled brain pilot](brain-pilot/brain-pilot.md), [001B](001b/findings.md) and [001C](001c/findings.md).
Status: 001A completed. Coverage insufficient for 001B. See [findings and reproduction commands](findings.md) and [source record](data_sources.md).
Date: 2026-12-13
Scope: cloud-only feasibility and small exploratory pilot.

## Scientific rationale

See [Founding Research Memorandum](../../FOUNDING_RESEARCH_MEMORANDUM.md), especially H1 (Selective Developmental Vulnerability). Test the prerequisite assumption that SETD5 and other chromatinopathy-associated genes are broadly expressed during human development. Normal expression is not a direct measure of dosage sensitivity, mutant response, protein activity, or phenotypic severity. This experiment cannot distinguish developmental vulnerability mechanisms by itself.

Primary question: How heterogeneous are the expression abundance and detection of SETD5 across annotated human fetal tissues and cell types, compared with other chromatinopathy genes and suitable expression-matched controls?

Candidate gene panel (provisional): SETD5, CHD8, ARID1B, KMT2D, KDM6A, EHMT1, NSD1, CREBBP. Resolve gene symbols to stable identifiers. Record missing genes, not as zero expression.

## Original candidate sources

- Cao et al., A human cell atlas of fetal gene expression (2020): https://doi.org/10.1126/science.aba7721 ; GEO https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE156793
- CELLxGENE Census: https://chanzuckerberg.github.io/cellxgene-census/

The [source record](data_sources.md) documents the selected Census input. The following plan predates execution. Check the paper, accession, dataset identifiers, availability in a pinned Census release, licensing, data modality and metadata before analysis. If the atlas is unavailable, document the blocker and propose an equivalent public fetal dataset; do not silently substitute it.

## Prespecified milestones

### 001A — Technical feasibility
Use a fixed seed (001) and sample round-robin across donor × tissue × cell type × age strata within one assay and suspension type. Restrict to primary, normal fetal observations. Record exclusions and repeated donors. Require complete donor, tissue, cell type, developmental age, assay and positive full-library counts for retained cells. For progression require verified SETD5 coverage and at least two tissues with a shared age band and cell type, each with ≥3 independent donors contributing ≥30 cells each in that stratum. These are provisional feasibility thresholds, not a power calculation. Report failures even if aggregation succeeds.

### 001B — Expression landscape
For a larger representative sample, compare like cell types within overlapping age bands and assays. Report age coverage and depth by donor. Do not separate tissue and age effects where confounded. Define breadth as the proportion of eligible tissue strata with median donor detection ≥10% (repeat at 5% and 20%). Report numerator and denominator. For ≥2 tissues report specificity tau = sum(1 − x/max(x))/(n − 1) using median donor pseudobulk CPM per tissue, undefined if all zero. Weight donors equally. Avoid population conclusions from 001A.

### 001C — Comparative analysis
In an independent, assay- and stage-matched reference, exclude panel genes and select up to ten protein-coding controls per target within 0.25 log2(CPM+1), five percentage points of detection and 20% of transcript length. Rank by scaled Euclidean distance with stable ID tie-breaks. Defer if fewer than five matches or reference metadata are insufficient. Compare breadth and tau descriptively.

Uniform expression motivates testing differential sensitivity. Tissue enrichment motivates replication in matched populations. Stage restriction motivates a timing study. Weak detection requires depth and assay checks and independent validation before interpreting absence. None establishes a dosage mechanism.

The original cloud task and handoff remain in commit 6e54368. See [findings](findings.md) for deviations, including block sampling before round-robin selection.
