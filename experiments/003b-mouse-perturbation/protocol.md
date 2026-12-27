# Experiment 003B — Cell-state response to heterozygous Setd5 loss in the developing mouse cortex

**Version:** 0.2 · 2026-12-27  
**Status:** Proposed, AI-assisted; not executed, not human-reviewed.  
**Pre-outcome amendment (v0.2):** Make direct state comparisons primary, define fallback and influence analyses, and separate the core pilot from conditional extensions. With two animals per genotype, the aim is exploratory effect estimation and consistency assessment.

## 1. Rationale and scope

The laboratory's central question is whether syndrome specificity follows from regulator-specific molecular effects, developmental architecture, or their interaction. Experiments 001A–D measured normal SETD5 expression, but expression is not a measure of vulnerability. 001E stopped at the independent donor-coverage gate. Experiment 003A found stronger within-state than same-target cross-state similarity in published human perturbation summaries; its centered SETD5 signature was weak and sensitive to inclusion of iGABA. These observations motivate a direct examination of heterozygous loss in vivo, not another expression atlas survey.

003B asks: **Does heterozygous Setd5 loss produce reproducibly different transcriptional responses among the sampled E18.5 cortical cell states, and can baseline expression, state composition or developmental programs explain the observed differences?**

The principal contribution would be a sample-aware audit and quantitative reanalysis of an existing experiment, not discovery of cell-state specificity de novo. Moore et al. already reported a particularly affected cluster. The analysis tests how much of that finding is supported by biological-unit consistency rather than the number of cells or DE calls.

This is independent of 001E and of access to the full 003A human perturbation archive. It cannot establish a causal mechanism, organism-wide vulnerability, SETD5 specificity relative to other regulators, or clinical syndrome specificity. Oligodendrocytes are not the primary target: the source is neuron-enriched, and the absence of a lineage after sorting is uninformative about the intact cortex.

## 2. Source inventory and prior evidence

| Role | Source | Design / current verification | Limitation |
|---|---|---|---|
| Primary | PERT-002, [GSE120960](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE120960), Moore et al. 2019, [DOI](https://doi.org/10.1038/s41398-018-0344-y) | E18.5 CD24+ CD45− sorted cortical cells; article reports two fetuses per genotype; four 10x v2 libraries, GSM3422133–36. GEO lists a 121.9 MB compressed cell-expression CSV; sample record describes sample_barcode column names. | Exact litter, sex, preparation and count semantics not yet audited. Original cluster labels may not be included. |
| Companion | [GSE121099](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE121099), same study; parent [GSE121100](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE121100) | Parent lists five WT and five heterozygous bulk RNA samples; article describes sorted E18.5 neuronal bulk RNA-seq and a repeated dissection for scRNA-seq. | Bulk series/file semantics and animal independence not yet confirmed. Can test aggregate direction, not state specificity. |
| Reference, conditional | Di Bella et al. 2021, [GSE153162](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE153162), [DOI](https://doi.org/10.1038/s41586-021-03670-5) | Wild-type developmental cortical atlas with E18.5 among sampled stages; earlier/later states support reference marker and maturation definitions. | Verify regional, stage and assay comparability, sample/animal mapping and bounded processed access. Full atlas is not required. |
| Independent-context candidate | PERT-001, Sessa et al. 2019, [GSE103912](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE103912), [DOI](https://doi.org/10.1016/j.neuron.2019.07.013) | Three WT and three heterozygous edited neural stem-cell clones. | Culture/clone context differs; public supplementary TAR is BIGWIG (~747 MB), not a ready count matrix. Do not fetch it for count analysis. Seek usable processed counts or unfiltered effects; check clone lineage. |
| Independent-context candidate | PERT-006, Deliu et al. 2018, [GSE119498](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE119498), [DOI](https://doi.org/10.1038/s41593-018-0266-2) | Three E9.5 whole-embryo replicates per genotype; separate fear-conditioning time-course with four to five replicates per condition/genotype. | Stage/tissue/activity differ; do not pool settings. Sample names use KO, while series describes heterozygotes; verify actual allele. |

Moore et al., Fig. 3, describes 14 clusters and emphasizes cluster 3, marked in part by Dlx1/Dlx2 and Cdca7. Published analysis selected six clusters (0, 1, 3, 4, 5, 8) and used cell-level MAST (GSM metadata). The original result is known before this protocol, so testing cluster 3 is a targeted reanalysis, not blinded independent confirmation. The paper also reported bulk expression changes and neuronal phenotypes. Neither establishes that the affected cluster has the greatest true transcriptomic response.

Primary sources checked at draft time: repository [roadmap](https://github.com/najasplus/chromatinopathies/blob/main/experiments/ROADMAP.md), [dataset catalog](https://github.com/najasplus/chromatinopathies/blob/main/research/datasets/catalog.md), [003A prior-art assessment](https://github.com/najasplus/chromatinopathies/blob/main/literature/003a-prior-art-2026-12-20.md), GEO series/sample metadata and relevant Moore methods/results/figure caption. No matrices or supplementary workbooks were downloaded. Related context datasets are candidates, not an exhaustive search. Sample-aware analysis is motivated by Squair et al. 2021, [DOI](https://doi.org/10.1038/s41467-021-25960-2).

## 3. Competing hypotheses and predictions

| ID | Model | Prediction | Result weakening the model |
|---|---|---|---|
| H1 | State-selective molecular response | Within-animal differences between states show consistent genotype contrasts across independent animal comparisons. | Apparent differences disappear under direct comparison or depend on one animal, depth or annotation. |
| H2 | Baseline dosage-demand model | Across matched states, higher WT Setd5 abundance predicts larger genotype response after accounting descriptively for detection/depth. | Weak, inverse or unstable association, particularly with independent WT reference. |
| H3 | Altered developmental state or composition | Genotype changes recovered state proportions and/or within-lineage developmental marker scores, with response aligned to independent developmental programs. | Stable composition and developmental scores alongside persistent within-state effects. |
| H4 | Broad shared response | Signed perturbation effects recur across distinct states, with only limited state-specific residual response. | Little cross-state directional agreement among reliable effects or reproducible distinct state-by-genotype contrasts. |

These are not mutually exclusive. Failure to resolve an effect with two fetuses per group is inconclusive, not evidence of absence. A differentiation-score shift is not direct evidence of a change in developmental rate. H2 concerns relative RNA abundance and response, not absolute SETD5 protein, occupancy, or regulatory capacity.

## 4. Stage A — Design and acquisition gate

1. Read repository instructions and the completed 001/003 records. Start a dedicated branch from current `main`; record its SHA. Before opening expression outcomes, commit this protocol, frozen settings and a source manifest.
2. Retrieve GEO family/sample metadata, the article methods, available supplements and related SRA metadata. Construct a four-library map with accession, original sample prefix, genotype, age, tissue, allele, strain, animal/pool, litter, sex, library/preparation batch, sorting, chemistry and evidence source. Record unknowns explicitly. Confirm whether each fetus maps to one independent library and whether genotype is confounded with preparation, litter or sex. Do not infer independence from a replicate suffix. If litter matching is documented, preserve it; never invent pairings from rep1/rep2.
3. Check public-access terms, reuse/redistribution and compressed size; record download URL, timestamp, hash and upstream identifiers. Fetch only the processed matrix. Stream gzip CSV; inspect header and a bounded range to establish orientation, unique sample-barcode identifiers, missing values, numeric range, integer status and gene identifiers. Do not inspect genotype effects. Validate expression units against GEO processing notes and file semantics. Integer-looking values alone do not prove raw counts. Verify whether matrix is full-feature or filtered; document denominator implications. Seek author cluster assignments and cell-level QC metadata separately.
4. If sample membership cannot be mapped uniquely, stop sample-aware analysis. If genotypes are perfectly confounded with technical/biological block, report only the combined genotype/block contrast and do not claim a genotype effect. Unknown confounding reduces the evidence grade. If source contains only normalized expression, do not round, reconstruct counts, compute count-based pseudobulk CPM, apply NB models or count thinning. A separate fallback may compare sample-average expression in the documented units; if units cannot be determined, stop expression analysis.

   **Normalized-only path.** Require comparable per-cell units across libraries. Use the cell thresholds in §5 and only QC measures supported by metadata. Retain composition and compatible marker scores. For each consistently measured gene, report the mean of supplied values within each sample-state, equal-animal Het–WT differences and signed differences between states in those units. Keep transformed values on their supplied scale. Skip UMI gates, count-derived QC, detection estimates, CPM filtering, thinning, count models, Q, response rankings, candidate selection and Stages E–F. If scales are incompatible, restrict reporting to the audit and independently supported composition.
5. Audit cell counts, mapping, missingness and distribution of library totals, detected genes and mitochondrial fraction by sample, with genotype masked while QC settings are finalized. Confirm identifier species/build (GEO reports mm10); fix gene mapping/version. Never assign sample membership by expression or cluster.

**Go:** all four libraries unambiguously mapped to documented biological units and interpretable expression units; at least two units per genotype survive. **Conditional:** incomplete litter/sex metadata or normalized data; continue only with explicit restricted estimands. **Stop:** unresolvable sample/units, invalid design, infeasible resource limits or no supported shared states. Preserve the audit even if no biological result is possible.

## 5. Stage B — QC and genotype-blind cell-state annotation

Use original author labels if reliable and joined exactly; independently annotate broad states using a frozen marker hierarchy or E18.5 reference. If labels are absent, do not call a newly computed cluster 'cluster 3'; report marker-compatible candidates and the mapping uncertainty. Use genotype masking for annotation and retain original, broad and refined labels. The primary comparisons are broad shared states, not selectively chosen high-DE clusters.

Candidate hierarchy: radial glia (Pax6, Sox2, Hes1), intermediate progenitors (Eomes), cycling state (Mki67, Top2a), excitatory neuronal lineage (Slc17a7, Neurod2/6, Tbr1, Bcl11b, Satb2 as age-appropriate), inhibitory lineage (Dlx1/2, Gad1/2, with maturation-dependent expression), and candidate OPC/glia only if multiple coherent markers (Pdgfra, Olig1/2, Sox10) and adequate coverage. Cycling may be an orthogonal state, not a disjoint lineage. Confirm markers from the reference/literature before freezing. Use unknown/ambiguous labels rather than forcing identity. Avoid Setd5, prior candidate response genes and genotype effects as classification features where feasible. Do not use expression integrated across genotype in the effect estimation; no regression of genotype or presumed downstream mediators.

Before unmasking, freeze the exact marker lists, score scale, thresholds, tie rules and parent mapping in config.yaml. Assign one broad label per cell. Separate progenitors into radial glia and intermediate progenitors only with distinguishing markers, distinguish inhibitory from excitatory neurons by lineage markers, and require the multi-marker gate for glia. Record cycling separately. Mark competing lineage calls ambiguous and unsupported calls unknown. Report both fractions per sample, their genotype differences and a cross-tabulation against author labels when available. Flag conclusions that change under the alternate annotation.

Reproduce documented source QC when feasible (e.g. minimum 200 detected genes) and report what cannot be replicated. Proposed additional sensitivity QC: mitochondrial fraction >10% exclusion where valid, with 5%/20% alternatives; sample-specific upper count/gene outlier and doublet flags (robust median/MAD rules or one frozen algorithm); do not automatically discard genotype-associated distribution shifts. Report before/after counts and results with minimal vs stricter QC. No arbitrary removal of a sample based on its biological outcome.

**Eligibility:** primary state requires >=100 retained cells in each of all four samples; >=30 in each for explicitly relaxed exploratory results. Raw-count analysis additionally requires >=50,000 total captured UMIs per sample-state in the primary panel, with 15,000 relaxed, to be verified before target outcomes. These are engineering/precision thresholds, not power guarantees. Freeze broad hierarchy and gate rules before unmasking genotype. If no eligible fine state exists, use only a prespecified broad parent; never merge based on effect sizes. Report all excluded states and reasons. State absent in a sample is zero for recovered composition, not a zero-expression pseudobulk.

## 6. Stage C — Composition and developmental state

For each sample, compute n_cells and proportion in each broad state relative to all retained sorted cells. Show all four samples, genotype mean differences (percentage points), and all four WT–Het cross-pair differences; if true litter pairs exist show those explicitly. A state can differ in recovered relative frequency because of biology, sorting, dissociation, survival or library capture. No cell-level binomial significance; no interpretation as absolute cell counts. Test denominator sensitivity (all sorted cells vs annotated neuronal cells), QC and unknown categories.

Use a small frozen set of independently defined differentiation, cell-cycle and stress programs. Prefer an age/lineage reference from GSE153162. If sufficient comparable age stages and independent animals exist, fit a simple reference-only developmental score (e.g. early/late centroid contrast within lineage), evaluate held-out reference animals or samples and transfer with frozen genes, weights and scale. Do not train on genotype labels or call the score chronological age unless calibrated. Otherwise use descriptive marker-module scores; report no calibrated developmental timing. Aggregate at sample-state level and show each biological unit. Report marginal and within-broad-state results; finer label stratification is a descriptive sensitivity analysis, not a causal mediation estimate.

Optional composition decomposition if a valid common per-cell normalized linear expression scale is available: for each gene, split the difference between group-averaged mixture profiles into composition and within-state terms using symmetric midpoints: delta = sum_s (p_H−p_W)*(m_H+m_W)/2 + sum_s (p_H+p_W)*(m_H−m_W)/2. Construct group mixture quantities with explicit equal-animal weighting (and appropriate within-group cell-fraction weighting for state means); verify algebraic closure, common support and unknown-state coverage. This is a descriptive decomposition of the sampled mixture, not a decomposition of absolute RNA or a causal mediation analysis. Do not mix cell proportions with UMI-weighted pseudobulk CPM.

## 7. Stage D — Within-state response (primary analysis)

### 7.1 Estimand and aggregation

For raw UMI counts, sum across cells for every gene x sample x eligible state. Keep four columns per state; sum raw counts, never average cell log expression for count modeling. Keep full available library totals before filtering genes; if the source is feature-filtered, disclose incomplete denominators. Primary comparison uses a fixed gene universe across all eligible states: autosomal protein-coding genes (if identifiers map reliably), >=1 CPM in at least two of four samples in every primary state, pooled genotype-blind. Exclude Setd5, mitochondrial genes, and sex-chromosome genes from response ranking; report Setd5 separately. Keep ribosomal and developmental genes in the primary panel; show exclusions of ribosomal/cell-cycle/stress/annotation features as sensitivity only. Record universe size, coverage, excluded genes; if <1,000 genes pass, do not rank heterogeneous states as though comparable; report restricted results and a broad-state sensitivity. State-specific gene universes are secondary and not comparable by raw magnitude.

For sample j in state s, let x_gsj = log2(CPM_gsj + 1). Compute equal-animal genotype means and beta_gs = mean_H(x) - mean_W(x), defined as a descriptive log-expression contrast, not the NB-model coefficient. Calculate all four individual Het–WT cross-contrasts and sample-specific profiles. If a valid raw-count model is possible, run edgeR TMM/robust quasi-likelihood (or another prospectively frozen pseudobulk model) as secondary; inspect dispersion, offsets, design rank and confounding. Use actual pair/block design only if verified and identifiable. With 2+2, model-based p/q values are secondary, exploratory and strongly assumption-dependent. BH across the prespecified gene-state test family (with family explicitly reported). Do not use cell-wise DE for biological inference, report cell-resampling only for technical precision. Normalized-only fallback uses documented sample means and explicitly different estimands, not count-model estimates.

### 7.2 Response magnitude without DE-gene counts

Report naive RMS, median |beta| and signed directions on a shared universe. Naive RMS includes noise: states with low precision can appear most perturbed. Primary consistency-adjusted diagnostic for independent unpaired animals uses two disjoint contrasts:

```
d11 = x_H1 - x_W1; d22 = x_H2 - x_W2
d12 = x_H1 - x_W2; d21 = x_H2 - x_W1
Q_s = mean_g[(d11*d22 + d12*d21)/2]
```

Q has squared log-expression units; under independent, exchangeable biological errors with mean zero and a fixed feature set, it targets mean squared true effects rather than squared effect plus sampling variance. Gene selection from the same data, unequal error structures and shared litter/batch weaken that interpretation; therefore treat Q as a consistency-adjusted diagnostic, not an unbiased estimate by fiat. Repeat state and pair diagnostics on all reliably mapped autosomal protein-coding genes present in the full feature list, excluding Setd5 and applying no abundance filter. Report upstream filtering and sign changes. Where available, also use a frozen independent E18.5 reference gene list. If actual litter pairs are documented, use the product of the two independent litter contrasts only; if litters or technical blocks violate independence, do not describe Q as noise-corrected. Preserve negative Q as evidence of limited reliability, not a negative squared biological effect. Plot Q directly, not just sqrt(max(Q,0)). Report RMS alongside Q, all disjoint-contrast estimates, cross-contrast Pearson/Spearman and within-genotype differences. Do not use gene resampling as animal-level uncertainty.

Check abundance-dependent variability in fixed pooled baseline expression bins; report per-bin Q and RMS with equal-bin summary. Use equal cell-count downsampling per sample-state with a fixed seed list (10 draws), and, if raw UMI counts are verified, common-depth binomial thinning as a separate technical sensitivity; record loss of features/cells and avoid reselecting the primary gene universe per draw. Report alternate normalization (TMM vs CPM), pseudocount (0.5/2), annotation resolution and QC. No outcome-dependent choice of preferred method.

### 7.3 State comparisons and shared effects

**Primary endpoint for verified counts.** For every unordered pair of distinct eligible broad states s and t, form the within-animal difference y_gj = x_gsj − x_gtj on the common §7.1 panel. Apply §7.2 to y. For each gene and Het–WT comparison define D_ij = d_ij,s − d_ij,t.

```
A_st = mean_g(D_11 * D_22)
B_st = mean_g(D_12 * D_21)
Q_st = (A_st + B_st) / 2
```

For two documented independent litter pairs, index animals by litter and use A_st alone. Show both matching products for unpaired animals. They reuse the same four animals. Report signed beta_s − beta_t, its RMS, Q_st including negative values, and Q_s − Q_t for each pair. Q_st measures consistency of the difference in response profiles. It cannot identify which state responds more strongly. A response identical across states cancels in D even when each Q_s is large.

**Secondary summaries.** Do not infer different effects from significance in one state and nonsignificance in another. Pairwise contrasts are dependent. Report complete matrix of signed similarities (Pearson/cosine, Spearman sensitivity), a simple equal-state shared centroid and residuals. Use an excluding-state centroid to avoid self-inclusion, and report sensitivity to state coverage/precision. Shared and residual effects are descriptive; no latent model is required. With one perturbation target, residuals are state-specific, not SETD5-specific relative to other genes.

With only four independent samples, there are six unrestricted balanced genotype assignments, and a symmetric two-sided exact statistic has minimum p=2/6 if exchangeability holds. Permutations may be shown as a calibration diagnostic only under documented exchangeability; no conventional 0.05 test or cell-based bootstrap can solve the sample-size limitation.

**Influence.** Hold labels and genes fixed. Omit each animal in turn and recompute the signed mean difference vector beta_s − beta_t from the remaining animals. Report its RMS change from the full vector and cosine with the full vector. Mark zero-norm cosines undefined. For paired designs omit a whole litter pair and compare the remaining pair with the full vector. Never recompute Q on these reduced samples. These comparisons measure influence only.

**Exploratory prioritization.** Require documented independent units, a valid primary gene panel and at least two primary states. Flag a pair for follow-up only when both matching products are positive (paired design uses the single paired product), every omission cosine is defined and positive, and Q_st stays positive on the minimally filtered panel and in at least 8 of 10 seeded equal-cell draws. Report each check and all pairs, including failures. Treat sign reversals under comparable alternate annotation, normalization or depth matching as unresolved. Report leave-one-abundance-bin-out Q_st and flag dependence on a single bin as unresolved. These screening thresholds have no significance interpretation.

With at least three eligible states, show the full distribution of Q_s ranks and pairwise magnitude gaps across draws, including ties. Report top-two frequency as descriptive only. Prioritize a state as stronger relative to a named comparator only for a flagged pair with positive Q_s in each applicable matching and a positive Q_s − Q_t in the full data and at least 8 of 10 draws. With two states report only the direct comparison. With one state report within-state estimates only. No ranking alone establishes selectivity.

## 8. Stage E — Does WT Setd5 expression predict response?

Per state, show each WT sample's Setd5 pseudobulk CPM, detection (raw UMI >0), total UMI depth and genotype expression contrast. WT baseline does not imply protein abundance or functional dosage. Verify target feature mapping and allele/transcript architecture; reads from retained exons may make observed RNA reduction differ from allele dosage. Do not exclude a state for lack of a 50% reduction.

Compare WT baseline with Q and naive RMS by scatterplot, Spearman coefficient and leave-one-state-out sensitivity, only if >=5 eligible states (otherwise show individual points without a summary association). States share animals and developmental ancestry; correlations are descriptive, no ordinary independent-state p values. Compare with detection, depth and state cell number as alternative explanations, not as a high-dimensional fitted regression.

Shared WT data mathematically couple baseline and response. For the primary independent-reference check use E18.5 atlas Setd5 abundance for only reliably mapped states, preferably >=2 independent reference animals per state and comparable count semantics. Record region/assay differences and mapping uncertainty. If unavailable, use reciprocal splits: WT1 baseline with effects estimated using WT2 and the Het samples; WT2 baseline with effects using WT1 and the same Het samples. Use RMS of each split's mean Het–WT vector and omit Q because each split has only one WT. These split effects have lower precision; shared Het samples and nonindependent litters remain limitations. Report both, do not average into a formal validation statistic. If both reference and split checks fail or fewer than five mapped states exist, H2 remains unresolved. Do not claim a general expression–vulnerability relationship from this cohort.

## 9. Stage F — Biological program interpretation and external checks

Freeze a small program panel (versioned GO/Reactome or reference-derived signed markers) before outcome inspection: neuronal differentiation/axon and synapse formation, cell cycle, ribosome/translation, RNA processing/transcription elongation, extracellular matrix, proteostasis/stress, and oligodendrocyte differentiation only if applicable. Retain all ranked gene effects; use directional mean effects / rank enrichment, effect consistency across disjoint contrasts and measured-gene backgrounds. Gene-set enrichment p values are gene-level model outputs, not animal-level replication; report overlapping sets, multiple testing and gene-length/abundance bias. Standard 10x 3' data do not establish altered elongation, splicing, H3K36 methylation or rDNA output. A conventional polyA library does not directly measure rRNA transcription.

External checks in priority order, only after primary outcome tables are frozen:

1. Companion GSE121099: verify cohort independence, counts and filtering; estimate bulk effects using sample-aware model if valid. Compare with aggregate scRNA effects on common genes, including signed effect correlation and candidate programs. Do not use same-study agreement as independent cell-state replication. If only published selected DE lists are available, report overlap/direction as selected-list comparisons, not unbiased genome-wide similarity.
2. PERT-001/006: audit design/allele/context and obtain usable processed unfiltered effects within budget. Compare only prespecified programs or matched broad contexts; no pooling or assuming culture clones are mice. Embryo/activated adult tissues are not E18.5 cortical state replication. Do not delay main deliverable for these sources.
3. 003A bridge, optional: freeze one-to-one mouse–human orthology release and the six previously reported candidates (LAMP2, LARS2, MAST4, SERPINH1, SOWAHC, TIGD1), record missing/ambiguous orthologs; check directional effects where measurable, alongside a fixed common-gene comparison if unfiltered human effects become accessible. Candidate signs from 003A are five negative and TIGD1 positive. No replacement genes, no post hoc panel expansion, no claim of specificity or cross-species equivalence. Human perturbation modality, developmental state and dosage differ. Report independent context agreement rather than definitive validation.

## 10. Decision table

| Observed outcome | Interpretation | Next decision |
|---|---|---|
| Pair passes §7.3 direct contrast and sensitivity checks | Candidate difference in transcriptional response between the two states | Seek independent replication of the same contrast. |
| Positive within-state Q or stable ranks alone | State selectivity unresolved | Report within-state consistency and direct comparison results separately. |
| Large naive RMS but low/negative Q or unstable ranks | Precision/sample-driven apparent differences plausible | Do not nominate a vulnerable lineage from DE counts. |
| Similar signed profiles across reliable states | Shared transcriptional program plausible | Compare context-matched independent perturbations before claiming gene specificity. |
| Strong composition/maturation shifts, weaker conditional within-state effects | Developmental state redistribution plausible | Test independently with time-resolved design; no causal mediation conclusion. |
| Stable positive expression–response pattern across independent reference and split checks | Supports prioritizing baseline RNA as a candidate predictor | Test on more states, animals and other regulators. |
| Weak/unstable expression–response pattern | Simple dosage-demand explanation not supported by this dataset | Assess context/GRN predictors only after appropriate replication; don't infer no relationship. |
| No eligible states, unresolved units, confounding, or acquisition failure | Feasibility failure or unidentifiable contrast | Archive audit and blocker; do not relax silently or report a negative biology result. |

## 11. Implementation, resource bounds, deliverables

Follow the existing shared Cloud execution contract: CPU only, no paid resources, 3.9 GB address-space ceiling, 30 minutes per acquisition invocation, <=2 GB cumulative biological payload including retries. Reserve primary CSV budget first (~122 MB per download, plus controlled retries); benchmark parsing on a bounded prefix. Stream by gene rows into sparse CSR/CSC or chunked disk storage, preserve integer counts if verified, avoid dense copies and full atlas downloads. Pin software versions and seed list; cap threads; meter transfer and peak RSS. Check available disk, enforce time/memory limits, cache hashes and resume. Do not fetch SRA FASTQs under this protocol; if processed data are insufficient, stop and propose a separately approved resource change. Review licenses; no source matrices, barcodes, or linkable sample keys in Git. Public accession metadata can be cited; use non-linkable local aliases in result artifacts, preserve mapping in ignored local cache.

Proposed directory:

```
experiments/003b-mouse-perturbation/
  README.md                 # reproduction commands and run status
  protocol.md               # frozen plan, amendments with dates and reasons
  config.yaml               # gates, markers, QC, seeds, estimands
  sources.tsv               # accessions, URLs, versions, sizes, hashes, terms
  provenance.md             # design, sample mapping evidence, acquisition log
  environment/              # pinned Python/R environments as required
  src/                      # audit, parse, QC/annotation, aggregate, analysis, plot
  tests/                    # synthetic inputs and unit/integration checks
  results/                  # aggregate TSV/CSV and figures only
  findings.md               # conclusions, limitations, negative/blocked results
```

Core result tables where supported by the design and units: `sample_audit.tsv` (non-sensitive summary), `state_coverage.tsv`, `qc_summary.tsv`, `composition.tsv`, `gene_universe.tsv`, `effects.tsv` (aggregate gene-state contrast and consistency, not cell records), `state_response.tsv` (Q/RMS/rank/coverage), `state_similarity.tsv`, `state_pairs.tsv` (matching products, Q_st, effect and magnitude gaps, influence and screening decisions), `robustness.tsv`. Include signed state differences in `effects.tsv`. Conditional extensions add `baseline_response.tsv`, `programs.tsv` and `external_checks.tsv`. Record skipped outputs and reasons in findings.md. Figures where applicable include coverage heatmap; sample-state proportions; response magnitude vs reliability; signed response similarity; WT Setd5 vs response; program effects. Show biological samples or aggregate non-linkable summaries consistent with release policy. Save figures with machine-readable source tables.

Test invariants: four sample prefixes; duplicate barcode handling; counts conservation and correct full-library denominator; normalized-data rejection by raw-count path; no absent-state pseudozeros; gate enforcement; sample weighting independent of cell number; Q recovers a known signal under synthetic independent contrasts and can be negative with discordance; genotype-label reversal flips signed beta and preserves Q; state difference uses same samples; symmetric decomposition closes; seeded sensitivity deterministic; missing genes/orthologs and gene mapping errors handled. Record exact commands, versions, peak memory, bytes and checksum-verified offline replay; software tests do not validate biology. Test that identical nonzero responses yield Q_st = 0, distinct constant responses yield the known squared gap, swapping states preserves Q_st and reverses the signed difference, paired analysis uses only matched contrasts, omissions never compute Q, and normalized inputs cannot trigger ranking.

Core pilot: (A) design/format feasibility; (B) QC and state coverage; (C–D) composition and primary response. Freeze core results before optional E–F analyses. Prioritize eligible baseline and program checks, then companion bulk before other external comparisons. Commit protocol and config before target outcomes. Log every deviation as pre- or post-outcome; no silent threshold changes. Open a PR containing results or a precise failed gate; request human review of sample independence, normalization/annotation, primary response metrics, and biological interpretation. Do not merge automatically. Update roadmap/catalog status without rewriting prior findings.

## 12. Acceptance and review

A complete and reproducible sample-aware feasibility audit is an acceptable result if analysis is blocked. A successful exploratory analysis provides auditable animal-level coverage, signed effect estimates, response magnitude/consistency, composition and direct state comparisons where eligible, with all limitations and negative results. External replication is not a requirement for completing the pilot, but is required for strong claims of state-selective vulnerability. No analysis has been run for this draft. Proposed gates, metric, annotation hierarchy, secondary tests and resource prioritization require human review.

## 13. Amendment v0.3 · 27 December 2026 · before genotype outcomes

After the v0.2 stop, review of Moore et al. Fig. 3B (four sample colors), its caption (two fetuses per genotype), supplemental methods (sample of origin), and concordant SRA depths supports a conditional sample-level analysis. The investigator approved proceeding on this assumption. Retain the strict audit. For this exact matrix only, treat each distinct prefix as a presumed fetus, two per genotype, unpaired. Require the common normalized scale and four prefix groups. Independence, pooling, batch and litter remain unverified. An unknown permutation of sample names within genotype leaves the group means unchanged.

Use only §4 normalized fallback through D. Keep all source-retained cells. Follow the frozen marker calls, leave competing calls ambiguous, collapse unambiguous radial/intermediate labels to progenitor for broad analysis, and report fine coverage and modules separately. Record unknown and ambiguous fractions but exclude them from expression contrasts. Report neuronal fractions among excitatory plus inhibitory calls as sensitivity. No new QC exclusions or age calibration. Use complete frozen modules only. Show broad states at the original 100 and 30 cell gates separately, including every measured feature and every supported signed state difference. Each sample contributes equally. Supply all four cross-sample contrasts for composition and modules. No gene selection, rank, counts, inference, or E–F. Interpret annotations as provisional marker-compatible states.

### Post-outcome sensitivity · 27 December 2026

After inspecting v0.3 composition, the high ambiguous fraction motivated a check for marker competition. Repeat all-cell proportions for each frozen broad panel including competing cells in every group they match. Count a cell matching both progenitor panels once in that parent. These overlapping fractions need not sum to 100%. Keep all primary labels, gates and expression contrasts unchanged.
