# 003C follow-up · Sample-level composition and sequencing batch

**28 December 2026 · Exploratory, AI-assisted, awaiting human review.** [Analysis plan](plan.md) · [Original results](../findings.md) · [Design](design.tsv) · [All label summaries](composition.tsv) · [Adjusted estimates](adjusted.tsv)

**The E14.5 pattern survives equal weighting and does not depend on a single sample or multiplex.** We recovered counts per sample from the public observation labels. The six Setd5 samples contributed 170–1,108 nuclei each and the six WT samples contributed 306–838. Giving each sample one vote reduced the radial-glia difference from +7.76 to +6.46 percentage points. The ranges overlap between groups. The evidence supports a difference in recovered composition. It leaves developmental timing and the contribution of batch unresolved.

![All twelve E14.5 sample fractions shown for four labels](samples.svg)

### E14.5 comparisons

All differences are Setd5+/− minus WT in percentage points. The last two columns give the minimum and maximum after deleting one unit at a time from the unadjusted comparison. These ranges are sensitivity checks, not confidence intervals.

| Label | WT mean | Setd5 mean | Difference | Delete one sample | Delete one multiplex |
| --- | ---: | ---: | ---: | ---: | ---: |
| Radial glia | 16.86% | 23.32% | +6.46 | +4.41 to +8.72 | +3.63 to +10.00 |
| Cortical plate | 48.73% | 41.65% | −7.07 | −9.80 to −5.31 | −10.77 to −2.68 |
| Intermediate progenitors | 5.79% | 7.54% | +1.75 | +1.43 to +2.11 | +1.42 to +2.23 |
| MGE interneurons | 8.13% | 5.85% | −2.28 | −3.07 to −1.41 | −3.86 to −0.64 |

Each difference also retained its sign within females and males (three samples per group per sex). The MGE difference was smaller in females (−0.73 points) than males (−3.83). These small strata cannot establish a sex interaction. The fractions share a denominator and cannot establish absolute cell loss or movement along a trajectory.

### What adjusting for multiplex changes

The direct E14.5 comparison fails the estimability check. Any difference can be assigned to genotype or to the six nonoverlapping multiplexes. Other genotypes occur across multiplexes and provide indirect comparisons. In a linear model using all 72 E14.5 samples, with separate terms for genotype, sex and multiplex, a Setd5–WT contrast is estimable **if each multiplex has the same additive effect across genotypes**. That assumption cannot be verified for the missing direct comparisons.

| E14.5 label | All-model estimate | Delete one multiplex | Delete one other genotype |
| --- | ---: | ---: | ---: |
| Radial glia | +7.41 | +4.75 to +10.77 | +4.46 to +9.89 |
| Cortical plate | −7.98 | −12.63 to −2.10 | −11.94 to −4.43 |
| Intermediate progenitors | +0.97 | +0.32 to +2.01 | +0.68 to +1.33 |
| MGE interneurons | −1.83 | −2.55 to −0.82 | −2.35 to −1.23 |

All 13 multiplex and 10 other-genotype deletions retained estimability in this model. Stability cannot exclude a shared bias, genotype-specific capture, litter effects or changing label expression. No independent litter key was recovered. The original gate remains closed.

At P14 the direct contrast is estimable but only two mutant samples share multiplexes with WT. OPCs made up 5.36% of the average Setd5 sample versus 6.90% of WT (−1.54 points). The direct adjusted difference was −2.41 points and the all-model estimate was −2.05. Pre-myelinating and post-mitotic oligodendrocyte shares were also lower in both fits. Interneuron differences varied by subtype. These secondary observations cannot distinguish altered representation from a maturation defect.

### The P4 discrepancy is localized

The portal contains 56,260 nuclei, exactly the article total. **All 3,986 nuclei of difference from Table 1 T9 are in Kmt5b+/−.** All 22 labels match for each of the other eleven groups, including WT and Setd5. Among all 15 pairs of the six Kmt5b samples, exactly one pair (2,573 and 1,413 nuclei, same multiplex) accounts for the complete 22-label difference. The article Fig. 1 caption and supplement list four Kmt5b samples. The GEO sample list and portal contain six.

This post hoc check explains the arithmetic. We found no documented reason for the exclusion or confirmation of which downstream analyses used that subset. P4 remains withheld from biological interpretation. Its design row uses the full portal sample list. The one shared Setd5–WT multiplex is essential for the direct P4 estimate.

### Audit and replay

[Schwarz et al., Nature 2026](https://doi.org/10.1038/s41586-026-10679-1) · [Author CELLxGENE index](https://adameykolab.hifo.meduniwien.ac.at/cellxgene/filecrawl/.2026_Nature_Schwarz) · [GSE328363](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE328363). These are new aggregate calculations. No individual identifiers or source objects are distributed.

The [plan](https://github.com/najasplus/chromatinopathies/commit/b0c0c2fec9b952399f90e7d0da1f99b98b51e5f0d7c920c66f0b760c2cac137a) followed the original pooled analysis and preceded sample-level counts. The portal sample key matched GEO multiplex plus hash number. We checked the full hash label, multiplex, genotype, sex, stage and tissue, with unique sample IDs within each age. C57BL6/J maps to WT and CTX-HC corresponds to postnatal cortex plus hippocampus. All 215 samples matched (72, 69 and 74). At E14.5 and P14 all 143 and 312 published totals matched. The one absent E14.5 genotype-label combination had zero observations in the portal. The denominator is all recovered nuclei per sample. The analysis uses the author's final_annotation_merged labels. It does not impose a new QC filter.

For each percentage outcome the design matrix X contains all observed genotype indicators, a male indicator and all multiplex indicators. For the Setd5 minus WT contrast c we solve Xᵀw = c by minimum-norm least squares. A maximum absolute residual above 10⁻⁹ marks the contrast nonestimable. Otherwise wᵀy is the equal-sample least-squares contrast. Missing estimates are never imputed. The deletion columns in design.tsv count nonestimable refits, including when the original fit was already nonestimable.

The private cache stores only requested byte ranges and derived metadata. No expression assay was queried. [Discovery requests](attempts.tsv) and [range ledger](ranges.tsv) cover 49 blocks of 128 KiB from files totaling about 18.9 GB. Total study charges were 73,394,533 bytes including discovery failures and the original run. Each range required HTTP 206 and exact bounds. The [offline replay](run.log) verified cached block hashes and reproduced the outputs. The original repository contains no cached blocks.

Use the parent [replay instructions](../README.md) first in a temporary working directory. Then run the following from the study directory with its virtual environment active. Use a fresh copy for online reacquisition because the script appends requests to ranges.tsv. Keep the original ledger for comparison. With a populated cache skip the download loop.

```bash
python -m pip install h5py==3.15.1 numpy==2.3.5
cd followup
for age in E14 P4 P14; do bash fetch.sh "$age" || break; done
python verify.py
sha256sum -c checksums.sha256
```

Discovery URLs are in sources.tsv. They are historical probes only. The reader builds the public download URLs in slices.py. The acquisition budget includes the parent ledger and all logged follow-up requests. Stop on changed hashes or missing keys and investigate version drift.

**Remaining evidence needed.** The most informative author clarification would identify any independent WT material processed alongside E14.5 Setd5, supply litter and preparation assignments, and document the P4 Kmt5b selection by analysis. No external correspondence was sent.
