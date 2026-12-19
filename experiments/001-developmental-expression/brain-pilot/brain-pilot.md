# Experiment 001 · Exploratory fetal brain results · 19 December 2026

AI-assisted, exploratory analysis of Cao et al. via CZ CELLxGENE Census 2025-11-08. [Attribution and CC BY 4.0](../data_sources.md). This analysis combines ages within each region. No exact-week brain group met [001B](../001b/findings.md) coverage. This is a separate descriptive analysis of overlapping data.

SETD5 RNA was broadly detected, with variation by tissue and cell label.
Oligodendrocyte-labelled nuclei had the highest median donor SETD5 counts
per million (CPM) among eligible labels in each region. The maximum detection
fraction instead occurred in the generic neuron category in both regions.
Detection depends on sequencing depth and does not measure the fraction of
cells biologically expressing the gene.

| Region | Oligodendrocyte donors | Median detected (donor range) | Median CPM (range) | Next highest median CPM |
|---|---:|---:|---:|---|
| Cerebellum | 5 | 28.7% (22.9–34.1%) | 484 (461–520) | Astrocyte 330 |
| Telencephalon | 7 | 30.3% (19.9–41.4%) | 506 (484–541) | Microglial cell 369 |

Of 2,843,246 primary nuclei, 16,900 from one trisomy 18 donor were excluded.
The 2,826,346 remaining nuclei represent ten donors, two shared across regions,
with reported stages spanning weeks 12–17 post-fertilization. All profiles
used sci-RNA-seq3. There were 33,648 normal-labelled oligodendrocyte nuclei.
The telencephalic megakaryocyte group did not meet coverage requirements.

All eight genes had positive median detection in all 20 eligible region ×
cell-type groups (13 cerebellar, 7 telencephalic). Ranges below describe
variation across group medians, not confidence intervals.

| Gene | Median donor detection across groups |
|---|---:|
| SETD5 | 12.4–34.3% |
| ARID1B | 26.7–57.8% |
| CHD8 | 4.4–13.9% |
| CREBBP | 12.4–25.5% |
| EHMT1 | 8.5–29.3% |
| KDM6A | 7.1–16.0% |
| KMT2D | 1.4–5.2% |
| NSD1 | 9.0–24.3% |

Increasing the minimum from 100 to 500 nuclei per donor retained all 20
groups and both oligodendrocyte CPM rankings. Telencephalic oligodendrocyte
coverage fell to five donors (32.4% detection, 517 CPM). The ranking is
descriptive and was examined after seeing the data. Differences in RNA
composition, depth, age and cell annotation remain possible explanations.
The broad label cannot distinguish precursor from mature states. Neither
dosage sensitivity nor a maturation delay can be inferred.

[Protocol](README.md) · [Source and reproduction](data-provenance.md) ·
[Cao et al.](https://doi.org/10.1126/science.aba7721) ·
[Census schema](https://chanzuckerberg.github.io/cellxgene-census/cellxgene_census_schema.html)

Local outputs in results/ include coverage.csv (before exclusions), donors.csv
(raw numerators and denominators), summary.csv (both thresholds) and
SHA256SUMS. Peak RSS was 1,253,900 KiB for metadata, 3,169,572 KiB for
counts and 1,368,652 KiB for analysis. Retained Parquet inputs total
73,847,656 bytes. Next, check source annotations for lineage resolution and
compare within donors at similar depth before interpreting the ranking.
