# 001B | Donor-aware developmental expression

AI-assisted exploratory protocol, 14 December 2026. Frozen after the full metadata screen and before panel extraction. See design.json and the unchanged [source pins and gene IDs](../config.json). Follow [001A](../README.md) with no age pooling. The following hypotheses concern RNA only.

* H1 predicts broad detection and little dispersion. Report fractions of supported tissue × cell type × exact ontology stage populations with median donor detection ≥5%, ≥10% (primary) and ≥20%, alongside ranges and matched differences. Breadth alone cannot establish uniformity.
* H2 predicts population differences consistent across donors, metrics, seeds and depth checks. Compare every pair differing only in tissue or cell type. Report tissue tau within type and week using median donor CPM, sum(1 − x/max x)/(number of tissues − 1), undefined for fewer than two tissues or zero maximum.
* H3 predicts substantial between-week differences within tissue and type. Compare every supported stage pair as independent cross-sections. Donor cohorts and exact day composition can confound associations. No trajectories or causal tests.

## Sampling frame

Verify Census dataset version, DOI, feature presence, CSR schema, exact stage ID and label against recorded day (integer day divided by seven, rounded down). Retain source terms. Exclude unknown or missing required annotations, other assays, cells, nonprimary, disease and nonpositive libraries. Check Census raw_sum against explicit complete raw rows and nnz against CSR boundaries. Use complete H5AD raw sums for fallback or verified Census totals. Never normalize by panel totals or source n_counts. Stop on alignment failure.

Keep donors with ≥30 nuclei per population and populations with ≥3 such labels. These feasibility gates carry no power guarantee. Reuse labels across tissues. Draw without replacement within every retained donor stratum in sorted order using NumPy default_rng for each seed. Cap equally at 200 or floor(200000 / number of strata), whichever is lower. Preserve all strata, reduce cap uniformly if transfer requires it, never below 30. The alternate draw is a sensitivity check. Freeze selected row hashes before counts. Keep linkable records in private/ only.

## Estimation

Sum raw counts and libraries by donor and population. Record depth quartiles, detection fraction, mean of per-nucleus CP10K and pseudobulk CPM (million × sum counts / sum libraries). Absent features are unavailable. Preserve measured zeros. Report donor medians, dispersion and sample sizes for all eight genes. Compare median CPM differences and ratios (undefined at zero denominator), detection differences and individual donor differences where paired. Use common donors when ≥3 overlap, flag weaker overlap as descriptive only and report partial pairs. No inferential tests. Distinct donor cohorts alone cannot isolate tissue effects. Retain the landscape when matching fails.

Check detection against depth and CPM, nucleus weighting versus equal donor weighting, eligibility at ≥50 available nuclei, alternate seed and leave-one-label-out effects. For depth sensitivity thin each gene marginally by hypergeometric sampling to 250 counts among nuclei deep enough, repeat gates on retained nuclei. Report sensitivity failures. Controls and independent validation belong to 001C.

## Acquisition

CPU only. Use the official API via metered loopback with bounded reads, then pinned HTTP ranges where selective SOMA is impractical. Benchmark first. Separate cumulative ceilings of 210 MB for SOMA and 1690 MB for ranges include headroom for preflight. Count requested payloads including failed reservations. Keep the same private cache and ledger across invocations. Enforce 3900000000 bytes of address space and 1800 seconds per invocation. No complete H5AD, clinical records or genotypes. Publish only aggregates without source donor IDs, alias keys or individual libraries.
