# 001D · Independent replication of a fetal heart expression contrast

**Proposed open challenge · one contrast, independent cohort.** Can a new cohort reproduce higher SETD5 RNA abundance in vascular tree endothelial than endocardial cells near week 17 post-fertilization? Follow the [standards](../../../RESEARCH_STANDARDS.md) and use a separate [investigation package](../../../CONTRIBUTING.md#investigation-package).

## Discovery and predictions

In [001B](../001b/findings.md), median donor pseudobulk expression was 371 versus 177 counts per million (CPM) across three paired labels. All three differences were positive. This example was selected after examining 104 within-tissue cell-type comparisons. The discovery magnitude may be inflated. A reproducible cell-type difference predicts the same direction in independent hearts. Sampling, dissection, mixed endothelial subtypes, library depth or annotation may explain the ranking. No result here establishes cardiac dosage sensitivity or disease causation.

## Stage A · eligibility before expression

1. Start with [REF-008, Developing Heart Cell Atlas](https://www.heartcellatlas.org/foetal.html). The portal describes a 4–20 post-conception week euploid atlas and lists raw and log-normalized RNA objects. Verify current version, terms, bounded processed count access, labels and age metadata. Exclude the trisomy comparison, spatial spots and mixed status groups. Check source studies and actual donor independence from [Cao REF-000](../001b/provenance.md), including reused material and duplicate regions. Another portal copy cannot replicate 001B.
2. Inventory region × assay × suspension × age × cell label support by donor. Verify age origin, units and rounding against the [001B protocol](../001b/protocol.md). Primary window is completed week 17 post-fertilization. Do not equate gestational and post-conception weeks. If exact-week support fails, freeze a biologically justified alternative band from metadata before viewing expression. Report it separately as a related test.
3. Map both original labels using published ontology and anatomy independently of SETD5. Identify ambiguous subtypes and regional imbalance. Freeze an inclusion table, QC, sampling and exclusions. Use comparable nuclei and one assay within the primary comparison. A whole-cell analysis is a separate sensitivity study. Require **at least three independent paired donors, each with ≥30 observations on each side** after QC. Regions and technical replicates within a donor do not create pairs. Do not replace a failed contrast with another cell type.

## Stage B · test and interpretation

- Pin the gene identifier, integer count layer, full-library denominator, seeds, sample hashes, decision margin and uncertainty method before target access. Follow 001B's capped draw (up to 200 per donor and type). Verify raw-library totals, distinguish measured zeros from an absent gene and reject log values as counts.
- For each donor and label compute one million times summed SETD5 counts divided by summed full libraries, and the fraction detected. With the same paired donors on both sides, use **difference of donor medians** (vascular minus endocardial), matching [001B code](../001b/analyze.py). Also report the median of within-donor differences, sign agreement, detection differences, uncertainty and eligible pair count. These two medians need not agree. Use paired resampling only with adequate support. At three pairs show ranges and fragility without claiming decisive inference.
- Check alternate draw, leave-one-donor-out, ≥50 observations, thinning to 250 counts with re-applied gates, comparable region restriction and alternative independent annotations. Report attrition, including failed checks. Alternative estimators are welcome alongside the original target.
- Freeze a meaningful margin and precision criterion before outcomes. Distinguish robust directional agreement from precise replication. Call nonreplication only with a comparable, sufficiently precise result excluding the prespecified effect. Report imprecise, method-sensitive, incompatible and insufficient-coverage outcomes separately. No significance fishing across windows.

## Completion, limits and open questions

Submit the design, cohort overlap and annotation audit, public-safe feasibility coverage and resource budget in a [protocol PR](../../../CONTRIBUTING.md#investigation-lifecycle). After approval, merge and authorization, report the resource ledger and any stop in a separate results PR. If eligible, include reproducible code, pinned environment, commands, tests for pairing, duplicate specimens, CPM and missing features, aggregate contrasts, sensitivity figure and limitations. Stop for uncertain reuse, donor identity, label equivalence, age, denominator or pairing. A documented inability to replicate is complete even without counts.

Start with a small metadata screen. Stream verified ranges or use authorized summaries within [shared limits](../../ROADMAP.md#shared-resource-limits). Do not fetch an oversized atlas. Can anatomical sampling explain the contrast? Is comparable exact-week nuclear material accessible independently of Cao?
