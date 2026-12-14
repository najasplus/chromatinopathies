# 001B | Broad SETD5 detection with cell-type differences and uncertain week effects

Executed exploratory analysis, 14 December 2026. **SETD5 was detected in every supported donor stratum.** Absolute detection depended strongly on sequencing depth. Several within-tissue differences held across donors and technical checks. The data give little support for reproducible changes between weeks 16 and 17 in lung.

## Coverage before expression

The [complete scan](results/replay.log) covered 4,062,980 primary sci-RNA-seq3 observations, 28 source donor labels, 15 tissues, 18 recorded developmental days and eight annotated weeks. All libraries were positive. We separated 264,795 cells and excluded 16,900 trisomy 18 nuclei and 359 normal nuclei of unknown cell type. The remaining 3,780,926 normal nuclei represented 17 donor labels and 889 donor strata. Each label mapped to one day. All stage names and HsapDv IDs agreed with completed weeks from source days. This checks internal consistency only. A shared week can cover several days.

Of [525 annotated populations](results/coverage.csv), 99 had no donor contributing 30 nuclei, 256 had one, 138 had two, 23 had three and nine had four. Thus only **32/525** passed. The 105 eligible donor strata contained 158,371 nuclei from ten distinct donor labels. Both frozen samples contained 16,511 nuclei, with 24,971 unique rows across draws. Repeated donors contribute to multiple populations. The very large cerebellum and telencephalon samples never reached three qualifying donors in a single type and week. Intestine, stomach, kidney and pancreas contributed cells only. Neither broad brain coverage nor whole-fetus generalization is possible.

| Tissue | Week post-fertilization | Eligible populations | Donors across populations | Sampled nuclei |
|---|---:|---:|---:|---:|
| Heart | 17 | 9 | 3 | 3,893 |
| Lung | 16 | 7 | 3 | 3,506 |
| Lung | 17 | 9 | 4 | 5,703 |
| Spleen | 16 | 5 | 3 | 2,379 |
| Thymus | 16 | 2 | 4 | 1,030 |

![Donor coverage after metadata filtering](results/coverage.png)

## H1 | Broad expression, limited uniformity

SETD5 contributed 2,358 counts across 1,941 positive nuclei (11.8% pooled, for accounting). Median donor detection ranged from 5.9% to 19.0% and median donor CPM from 177 in week-17 heart endocardial cells to 501 in week-16 spleen stromal cells. Those extrema differ along multiple axes. Detection in every stratum supports broad RNA presence within this restricted frame. The range and paired differences weaken a strict uniformity interpretation.

[Threshold counts](results/breadth.csv) use **32 populations per gene**. Each population carries one vote. CPM below is the median of population medians.

| Gene | ≥5% | ≥10% | ≥20% | Median CPM |
|---|---:|---:|---:|---:|
| SETD5 | 32 | 20 | 0 | 302 |
| CHD8 | 8 | 0 | 0 | 103 |
| ARID1B | 32 | 32 | 19 | 642 |
| KMT2D | 0 | 0 | 0 | 39 |
| KDM6A | 25 | 10 | 0 | 206 |
| EHMT1 | 24 | 5 | 0 | 156 |
| NSD1 | 31 | 8 | 0 | 213 |
| CREBBP | 32 | 19 | 1 | 313 |

SETD5 most closely resembled CREBBP in these summaries. ARID1B was more frequently detected and KMT2D much less. Differences in transcript capture and abundance remain plausible explanations. Undetected nuclear RNA does not establish absence of expression.

![Eight-gene detection and SETD5 donor distributions](results/landscape.png)

## H2 | Some paired differences withstand controls

All 104 within-tissue cell-type pairs had at least three shared labels. For SETD5, 63 retained CPM direction under every single-donor omission, 73 agreed in sign with detection, 92 with nucleus weighting and 88 with the alternate draw. A stricter 50-nucleus eligibility rule retained 73 contrasts, of which 71 agreed. Thinning retained 89, of which 64 agreed. Only 27/104 met every directional check, and only 15 of those had all primary donor differences in the same direction. This exploratory screen involves overlapping comparisons and donors. The following examples were chosen after analysis.

* **Heart, week 17.** Vascular tree endothelial versus endocardial cells had median CPM 371 versus 177 (2.10-fold), with 600 nuclei per side from the same three labels. Individual differences were +68, +225 and +232 CPM. Detection was 13.0% versus 9.5%. Omitting one donor left differences of +146 to +228 CPM. The alternate seed gave +244 and thinning gave +308. The direction persisted across donors and measured controls.
* **Lung, week 16.** Stromal versus lymphatic endothelial cells had 430 versus 228 CPM (1.89-fold, three pairs, 600 nuclei per side). The gap fell from +202 to +53 CPM after thinning and one donor reversed. The estimated magnitude is sensitive to depth.

Seven exact-type, exact-week tissue pairs passed the original three-per-side gate. Lung and spleen shared only one qualifying donor in each of three contrasts at week 16. Heart and lung shared only two in each of four at week 17. None supports a three-pair tissue effect. [SETD5 tau](results/tau.csv) ranged from 0.055 to 0.387 across these two-tissue sets. Such values depend on tissue availability, donor mix and within-week age. Anatomy-specific enrichment remains unresolved. Source annotations, including the unusual dermis lymphatic label in heart, were preserved without biological reassignment.

## H3 | Weak evidence for a stage effect

Seven lung cell types supported week 17 versus 16, with four versus three distinct labels per comparison. CPM ratios ranged from 0.89 to 1.28. Six contrasts lost direction on omitting a donor. The exception, lymphatic endothelial cells, changed from +65 CPM to −58 after thinning. No week contrast passed every check. Other tissues lacked two supported stages. The lung observations are cross-sectional and donor cohorts differ by week. These data cannot establish trajectories, rule out timing effects elsewhere or separate all age and cohort effects.

![Lung stage contrasts and donor ranges](results/stages.png)

## Technical limitations and next questions

Across 105 donor strata, Spearman correlation of SETD5 detection with median library size was 0.167 and with CPM was 0.766. Median library sizes ranged from 262 to 564. Correlations mix biological and technical variation. Weighting donor means by sampled nuclei moved detection by at most 1.84 percentage points. At 10% detection, breadth was 20/32 in the primary draw, 24/32 with seed 1003 and 18/27 at the 50-nucleus gate. After removing 2,043 shallow nuclei, thinning to 250 and reapplying gates, 14,017 nuclei remained. Breadth fell to 26/30 at 5% and 1/30 at 10%. Both depth and changed composition affect that check. Seeds overlap and thinning is one stochastic draw per gene. Neither provides independent replication.

The [comparisons](results/comparisons.csv) and [robustness table](results/robustness.csv) prioritize independent tests of the heart contrast. Whether these cell types respond differently to reduced SETD5 dosage remains open. Normal expression alone cannot explain syndrome specificity, establish dosage sensitivity or disease causality, or demonstrate a chromatinopathy-specific pattern. Experiment 001C should test matched background genes and independent, assay- and stage-matched samples.

[Protocol](protocol.md) · [Reproduction and data dictionary](README.md) · [Source attribution, CC BY 4.0 and resource record](provenance.md)
