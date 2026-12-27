# 003C · Setd5 forebrain composition and developmental timing

**27 December 2026 · Executed exploratory secondary analysis · AI-assisted, awaiting human review.** [Protocol](protocol.md) · [Frozen choices](config.yaml) · [Source audit](provenance.md) · [Replay](README.md)

## Main result

At E14.5, radial glia accounted for **25.66%** of recovered Setd5+/− forebrain nuclei and **17.90%** of WT nuclei. The cortical plate accounted for **39.48%** and **47.15%**, respectively. These shifts are compatible with earlier developmental states. **The data cannot distinguish a developmental delay from batch or recovery differences in this comparison.** Every E14.5 Setd5 sample was processed in a different multiplex from every WT sample.

![Differences in pooled fractions across all twelve E14.5 labels](figures/e14.svg)

These are ratios of pooled counts from Schwarz et al., Supplementary Table 1, T8. Each group has six samples. Samples contributing more nuclei have more weight. The differences are compositional and dependent. The radial-glia label combines states and cannot measure progression within RG1. Per-animal variability and absolute cell numbers cannot be recovered from these totals.

| E14.5 label | Setd5+/− out of 3,726 | WT out of 3,319 | Difference in percentage points |
| --- | ---: | ---: | ---: |
| Radial glia | 956 | 594 | +7.76 |
| Intermediate progenitors | 293 | 193 | +2.05 |
| Cortical plate | 1,471 | 1,565 | −7.67 |
| MGE interneurons | 187 | 268 | −3.06 |

The MGE interneuron share was 5.02% versus 8.07%. The direction resembles [003B](https://github.com/najasplus/chromatinopathies/pull/13), which measured a broader four-marker rule in sorted E18.5 cells. Age, label, assay and denominator differ. This comparison cannot establish replication, migration or cell loss. At P14 the individual interneuron labels have mixed signs. OPC and pre-myelinating oligodendrocyte shares differ by −1.06 and −1.29 points, respectively. These are exploratory observations from the [full composition table](results/composition.tsv).

## What the published expression tables support

**RG1 at E14.5.** All 11 Table 2 sheets contain the same 14,057 gene keys. The smallest Setd5 adjusted p-value was 0.686. The median absolute log2 fold change was 0.277. The root mean square effect (0.632) was smaller than the root mean square reported standard error (0.678). These are descriptive scales. There is insufficient evidence here to quantify a biological alignment fraction or rule out a shift. In particular, Mki67 had log2 fold change +0.287 (SE 0.150, adjusted p 0.997). The pooled RG fraction and the within-RG1 expression estimates answer different questions.

[Across models](results/rg1.tsv), raw Pearson correlations with Setd5 ranged from 0.514 to 0.738 excluding self. The common WT comparison, low-expression genes and unequal noise can induce similarity. The alleles include a homozygous knockout and a male hemizygote. These correlations do not establish convergence. [Prespecified gene panel](results/rg1_panel.tsv).

**Published pathway results.** In the excitatory subclass, the same GO term, synapse organization (GO:0050808), appeared among the frozen leading terms at both ages. Its normalized enrichment score was −2.12 at E14.5 (author adjusted p = 2.12 × 10⁻⁸) and +1.88 at P14 (1.95 × 10⁻⁵). Highlighting that overlap was exploratory after extraction. The selected terms overlap in genes. Differences in subclass membership and separate ranked gene lists prevent interpreting the sign change as recovery or a tested age interaction. [Table 5 summaries](results/pathways.tsv).

**Selected DE rows.** Table 3 reports Unc5c in E14.5 MGE interneurons (log2 fold change −1.54, adjusted p 0.010). At P14 the reported Setd5 rows include layer II/III and IV neurons. Tables 3 and 4 provide selected results at different label resolutions. An absent row means unreported. We did not reconstruct complete effects or rank vulnerability from DEG counts. [Reported strata](results/reported_de.tsv).

## Why the experiment stopped after supplementary analysis

| Cortical stage | Setd5 / WT samples | Shared multiplexes | Setd5 / WT in shared multiplexes |
| --- | ---: | ---: | ---: |
| E14.5 | 6 / 6 | 0 | 0 / 0 |
| P4 | 6 / 6 | 1 | 2 / 2 |
| P14 | 6 / 7 | 2 | 2 / 3 |

The implementation required at least three samples per arm in overlapping multiplexes before acquiring matrices. This conservative rule was chosen after metadata review and frozen before reading workbook effects. A model borrowing batch information across genotypes would require additional assumptions. No age passed. Litter IDs were also unavailable. We did not download expression matrices, fit a WT axis, run displacement simulations, estimate residual distortion or perform specificity tests.

**P4 is quarantined.** Supplementary Table 1 T9 totals 52,274 nuclei across all 22 labels and 12 groups. The paper reports 56,260. The 3,986 difference remains unexplained. The methods describe exclusion of striatal clusters without quantifying this discrepancy. Other regional totals match exactly. We excluded all P4 cortical biological summaries. [Calibration](results/source_reproduction.tsv) · [Gate log](results/gate_log.tsv).

**Smallest useful follow-up.** Request an animal-by-label count table before and after exclusions, a litter and preparation key, clarification of P4 attrition and any WT bridge samples processed in the Setd5 batches. A sample-level table would test whether a small number of samples drive the pooled pattern. Resolving E14.5 batch confounding requires independent overlap or a separately justified design. A larger download alone cannot supply that evidence.
