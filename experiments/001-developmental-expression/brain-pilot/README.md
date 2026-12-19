# Experiment 001 — Developmental expression landscape of chromatinopathy genes

**Research question.** How broadly and uniformly are SETD5 and other chromatinopathy-associated genes expressed across human fetal cell types and tissues?

**Status.** Exploratory brain pilot complete. See [pilot findings](brain-pilot.md). See the [exploratory follow-up](followup.md) for depth, lineage and other tissues. The phenotype and perturbation studies in the [founding memorandum](../../../FOUNDING_RESEARCH_MEMORANDUM.md) and [scoping review](../../../literature/chromatinopathies-scoping-review-2026-12-12.md) motivate this reference-atlas study. Baseline RNA abundance cannot establish which cell types are vulnerable to altered dosage or explain a disease mechanism.

**Panel.** SETD5, CHD8, ARID1B, KMT2D, KDM6A, EHMT1, NSD1, CREBBP. See [configuration](config.toml) and the [source inventory and acquisition plan](data-provenance.md).

## Preliminary protocol

1. Audit coverage by donor, specimen, tissue, cell type and cell versus nucleus assay before examining panel values. Reconcile label granularity, quality filters, disease status, and repeated specimen or reaction identifiers. Confirm whether numeric age can be joined using documented keys. Keep source labels alongside any harmonized labels.
2. Resolve and record one stable human gene ID per symbol against the source annotation. Check feature presence for each selected dataset and distinguish unavailable features from measured zero counts. Report mapping ambiguities and missing strata.
3. Use donor as the biological unit. Compute detection fraction within donor × tissue × cell type × assay as cells or nuclei with a positive raw UMI count divided by all eligible measured cells or nuclei. Keep specimen and reaction identifiers for QC. Combine only verified same-donor observations within a prespecified stratum, with a documented rule for repeated specimens. Treat measurements from the same donor across tissues as paired where applicable.
4. Describe **breadth** using the distribution of detection fractions across eligible tissue–cell type strata. A threshold-based breadth measure would need a prespecified detection threshold, minimum cell and donor coverage, and a stated weighting rule. Describe **uniformity** using between-stratum dispersion of donor-balanced expression summaries and report within-stratum donor variation and coverage. Evaluate detection and abundance separately.
5. For abundance, sum panel counts within donor strata and use a verified all-feature UMI total for the same cells as a candidate normalization denominator. The sum of the eight selected genes is unsuitable as a library-size denominator. Summarize donors with equal weight within a stratum and surface unbalanced tissue, age, or assay coverage. Assess sensitivity to depth and assay and report sparsity as a measurement limitation.

## Decisions for scientific review

- Choose the atlas release and reference population. Resolve the handling of the trisomy 18 donor, maternal-origin cells, and cell versus nucleus preparations before forming a baseline.
- Choose annotation resolution, eligible strata, minimum donor and cell coverage, and rules for repeated specimens, label harmonization, and matched comparisons.
- Choose a normalization denominator, breadth threshold and weighting, and dispersion metric. Decide whether an expression-matched background panel is needed for comparative claims about the eight selected genes.
- Establish whether donor-linked numeric age, tissue coverage and assay overlap support an age comparison. Review whether to stratify by sex when interpreting KDM6A expression, subject to donor coverage.
- Treat patterns from this atlas as descriptive. Any later confirmatory claim requires a reviewed, prespecified protocol and an explicit validation dataset or held-out design.

## Exploratory brain pilot · 2026-12-19

After the metadata audit and before inspecting expression, select primary,
normal-labelled nuclei in the two brain tissues separately. Exclude the
trisomy 18 donor. Use the Census cell labels unchanged. No separate precursor
label was observed. Do not assign maturity from the oligodendrocyte label.
Specimen, reaction and maternal origin cannot be independently resolved here.
Estimate the fraction among this donor's captured nuclei in each tissue and
cell type, weighting repeated captures by nucleus within that donor. This is
a capture-level description within donors, not a specimen-balanced estimate.

Retain all coverage, summarize groups with at least 100 nuclei per donor and
at least three such donors by equal-donor median and range. These pragmatic
pilot cutoffs limit sparse summaries and do not guarantee precision. Repeat
with 500 nuclei. Describe positive raw counts and counts per million summed
Census raw counts separately. No significance tests, age trends or pooled
regional comparisons. Measure breadth by reporting the number of eligible
groups with nonzero median detection and dispersion by the range of medians.
