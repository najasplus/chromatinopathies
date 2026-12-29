# 003B · Historical prefix-level exploratory calculations — biological-unit gate blocked

**Current status: STOP — unverified biological units (30 December 2026).** The following calculations were executed on 27 December under v0.3 and are retained for transparency, not as verified fetal-sample results. [Amendment v0.4](protocol.md#14-amendment-v04--30-december-2026--post-outcome-review-correction) withdraws the execution exception. Throughout this historical report, W1/W2/H1/H2 and references to samples mean matrix prefix groups only; contrasts and means are descriptive at that level. They cannot establish animal-level effects. The published sample design motivated the grouping but cannot verify the crosswalk or independence.

In the sorted E18.5 mouse cortical dataset, **22.72%** of recovered WT cells and **17.10%** of recovered heterozygous cells met the exclusive inhibitory marker rule, averaging the two prefix groups per genotype equally. Both heterozygous prefixes fell below both WT prefixes. The four comparisons reuse the same four prefixes.

![Coverage and sample fractions](results/composition.svg)

The v0.2 [strict audit](results/sample_audit.tsv) stopped because the records do not establish which fetus or pool contributed to each prefix. After reviewing Fig. 3, we [amended the protocol](protocol.md#13-amendment-v03--27-december-2026--before-genotype-outcomes) before calculating effects. We assumed one fetus per prefix for descriptive comparisons only. Pooling, independence, litter, sex and preparation batch remain unresolved. The exact prefix-to-GSM permutation within genotype cannot affect these group means.

## How much does classification matter?

| Inhibitory marker fraction | W1 | W2 | H1 | H2 | Het − WT, points |
|---|---:|---:|---:|---:|---:|
| All retained cells, exclusive | 21.95% | 23.49% | 17.25% | 16.96% | −5.62 |
| Among exclusive excitatory and inhibitory calls | 41.06% | 51.34% | 38.26% | 33.29% | −10.42 |
| All retained cells, allowing overlapping calls (post hoc) | 31.18% | 32.60% | 26.32% | 23.81% | −6.83 |

The frozen rule requires at least two of Dlx1, Dlx2, Gad1 and Gad2. Competing calls affected 2,127 of 6,562 cells and 607 had no supported call. The [post hoc check](results/posthoc_overlap.tsv) counts competing cells in each group they match. The direction persists, although all definitions depend on the same markers. The excitatory fraction increased by 4.02 points among all cells, with mixed signs across sample comparisons.

## What the inhibitory markers tell us

**Dlx1 and Dlx2** encode transcription factors involved in the development and migration of cortical interneurons. **Gad1 and Gad2** encode GAD67 and GAD65, enzymes that make the neurotransmitter GABA. A developing cell can meet our two-marker rule through Dlx1 and Dlx2 alone. The label therefore includes potential precursors and does not establish mature inhibitory function.

[Moore et al., Fig. 3 and accompanying results](https://pmc.ncbi.nlm.nih.gov/articles/PMC6336863/#Fig3) reported the most differentially expressed genes by genotype in cluster 3. Their [Supplemental Sheet 2](https://pmc-oa-opendata.s3.amazonaws.com/PMC6336863.1/41398_2018_344_MOESM3_ESM.xlsx) lists Dlx1 and Dlx2 among the top 20 markers of **both clusters 3 and 6**, and Gad2 in clusters 6 and 7. We used the same dataset and knew the published result when choosing markers. Without the authors’ cell-level assignments we cannot attribute the lower fraction to cluster 3 or treat this analysis as independent replication.

The key question is whether fewer cells of this lineage reached or survived in the sampled cortex, or whether similar numbers of cells expressed the markers differently. Altered maturation could shift cells below the classification threshold. Sorting, dissociation and capture could also change the recovered fraction. Both our exclusive and overlapping rules rely on the same RNA markers. Comparing lineage counts measured independently of these four genes with marker expression in the same tissue would help distinguish these explanations.

## Expression within marker groups

[Coverage](results/state_coverage.tsv) supported excitatory and inhibitory comparisons at ≥100 cells per sample. Progenitors had 93–232 cells and qualified only at the relaxed threshold. Glial candidates had 1–7 per sample and were excluded from expression comparisons.

| Mean supplied Setd5 expression | W1 | W2 | H1 | H2 | Het − WT |
|---|---:|---:|---:|---:|---:|
| Excitatory | 0.529 | 0.442 | 0.256 | 0.275 | −0.220 |
| Inhibitory | 0.566 | 0.545 | 0.300 | 0.320 | −0.246 |
| Progenitor (relaxed) | 0.645 | 0.596 | 0.327 | 0.320 | −0.297 |

Setd5 was lower in both heterozygous samples in each group. The direct excitatory minus inhibitory difference in its genotype contrasts was +0.026 supplied log units. These are averages of transformed RNA values. They cannot establish protein dosage or rank the transcriptome-wide response.

Across all cells, [differentiation, cycling and stress module](results/modules.tsv) shifts were −0.009, −0.026 and −0.013 respectively. Each had mixed signs across the four comparisons. Within inhibitory calls the cycling score rose by 0.083 on average, also with mixed signs. These descriptive markers cannot calibrate developmental age.

[All effects](results/effects.tsv) contains 16,600 genes × three groups and three signed group differences. With a blank subtract_state, sample columns give the mean supplied expression in that group. Otherwise they give state minus subtract_state within each sample. The final column always subtracts the two-sample WT mean from the two-sample Het mean. Comparisons involving progenitors are exploratory.

## Interpretation and next test

The historical prefix-level composition observation motivates an independent check of H3 using separately identified animals and an orthogonal lineage measurement; it is not evidence of an animal-level effect. H1, H2 and H4 remain unresolved. The normalized-only design excludes count modeling, Q, response ranking, candidate selection and Stages E–F. No animal-level significance or independent replication is claimed.

[Composition and all cross-comparisons](results/composition.tsv) · [QC](results/qc_summary.tsv) · [Measurement audit](results/matrix_audit.tsv) · [Evidence](provenance.md) · [Replay](README.md)
