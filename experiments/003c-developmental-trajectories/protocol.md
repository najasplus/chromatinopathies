# 003C — Developmental timing and trajectory distortion across chromatinopathies

**Protocol v0.2 | Initial draft 2026-12-27 | Proposed, AI-assisted; awaiting human review.** No new biological matrices, supplementary workbooks or genotype effect tables were acquired or analyzed while drafting this protocol. The source paper's published conclusions and the exploratory 003B findings were already known. This is a prospective secondary-analysis design, not an outcome-blind primary discovery study or a registered confirmatory experiment.

## 1. Motivation and scope

The laboratory's central question is whether syndrome-associated molecular differences reflect perturbation-specific molecular function, developmental-system architecture, or their interaction. A particularly testable intermediate question is whether a mutation displaces cells along an otherwise normal developmental trajectory or produces transcriptional changes that cannot be explained by that displacement.

The exploratory [003B branch / PR #13](https://github.com/najasplus/chromatinopathies/pull/13) found a lower fraction of recovered E18.5 cortical cells meeting an inhibitory marker rule in both Setd5 heterozygous sample prefixes. The source data do not establish animal independence or distinguish lineage size from marker expression, migration, survival or recovery. That observation motivates, but does not validate, a developmental timing model. It must not be used to set effect thresholds or select a favorable endpoint.

Deliu et al. reported mistimed developmental gene expression during differentiation; Sessa et al. reported altered neural progenitor behavior and differentiation. Neither a uniform delay nor a universal fate-choice defect is assumed. The direction may differ between stages, lineages and programs.

Schwarz et al. already report radial-glial progression delay and stage-specific molecular convergence across ASD mouse models. Reproducing those results is a calibration step, not novelty. The proposed extension is a quantitative decomposition of perturbation effects into WT developmental displacement and residual distortion, followed by a test of program-specific timing and cross-model specificity. These are models of molecular and developmental response, not direct tests of human clinical syndrome specificity.

**Primary question.** In Setd5+/− dorsal cortex, what is the signed displacement of within-state expression along a calibrated WT developmental direction? The primary endpoint is the signed coefficient a (D2). Where replication permits, estimate how much reproducible signal aligns with that direction and test whether the residual exceeds what a pure developmental shift could produce.

**Secondary questions.** Do independent developmental programs shift coherently? Does the inhibitory-lineage observation from 003B have an analogue in independent animals at other stages? Are residual response patterns more genotype-associated than developmental displacement across the 11 models? Are oligodendrocyte-lineage changes distinct from neuronal changes?

## 2. Source inventory and evidence status

| ID in this protocol | Source | Proposed use |
| --- | --- | --- |
| MOUSEOME | Schwarz et al., *Cortical development dynamics across autism spectrum disorder mouse models*, Nature (2026), [DOI](https://doi.org/10.1038/s41586-026-10679-1), [PMID 42310454](https://pubmed.ncbi.nlm.nih.gov/42310454/), [GSE328363](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE328363) | Primary data, published effects, sample and lineage definitions |
| MOUSEOME-SUPP | [Article and supplementary/source data](https://www.nature.com/articles/s41586-026-10679-1), [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC13441911/) | Sample manifest, statistical tables, developmental progression results, figure data |
| MOUSEOME-CODE | [Author code repository](https://git.ista.ac.at/research-software/mouseome), [code archive candidate](https://zenodo.org/records/17532669) | Pin released revision and inspect original estimators |
| MOUSEOME-PORTAL | [CELLxGENE instance](https://adameykolab.hifo.meduniwien.ac.at/cellxgene_public/filecrawl/.2026_Nature_Schwarz) | Candidate annotated objects; verify machine-readable access and count layers |
| PERT-002 | Moore et al., [GSE120960](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE120960), [PMID 30655503](https://pubmed.ncbi.nlm.nih.gov/30655503/) | 003B discovery/context only; E18.5 sorted scRNA-seq |
| PERT-006 | Deliu et al., [GSE119498](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE119498), [DOI](https://doi.org/10.1038/s41593-018-0266-2) | ESC/EB/NPC developmental expression; orthogonal context |
| SESSA | Sessa et al., Neuron (2019), [DOI](https://doi.org/10.1016/j.neuron.2019.07.013), including Supplementary Fig. S4C; PERT-001/004 and REG-002 in lab catalog | Phenotype and differentiation assay evidence; distinct assays, not automatically independent datasets |
| COMP-001 | CHOOSE, [DOI](https://doi.org/10.1038/s41586-023-06473-y), [Zenodo](https://zenodo.org/records/7083558) | Human organoid ventral progenitor context; perturbation dose and replication differ |

The article and GEO index describe 251 samples across 11 models, E14.5, P4 and P14 cortex, both sexes, and P4 male cerebellum. The cortex is the primary scope; cerebellum is a distinct optional comparison, not another cortical replicate. Candidate models reported are Setd5, Hnrnpu, Ash1l, Kdm6b, Kmt5b, Cul3, Wac, Trip12, Usp7, Ptchd1 and Bckdk. Confirm allele, sex, dosage, background, littermate controls, age and exact sample allocation from methods and metadata before analysis. Do not equate null, hemizygous and heterozygous alleles.

Article and accession identity were verified during drafting; direct PMC/GEO retrieval was challenged and individual supplementary files, file sizes, object schemas, release versions and redistribution rights remain unverified. Portal and code/archive endpoints are candidates, not promises of downloadable count matrices. No inferred accession-to-animal mapping is allowed.

## 3. Competing hypotheses and predictions

| Model | Prediction | Evidence against the simple model |
| --- | --- | --- |
| H1: coherent developmental delay/advance | Mutant effects align negatively/positively with local WT developmental directions; independent maturation programs agree; composition shifts are compatible with earlier/later states | Reliable effects orthogonal to the WT direction, opposite shifts of independent programs, or no alignment despite adequate power |
| H2: persistent altered identity / incomplete maturation | Residual distortion or low mature-program expression persists at the latest observed stage | Recovery of observed molecular measures by P14 weakens persistence over this window, not over the lifespan |
| H3: program asynchrony | Cell-cycle exit, neuronal specification, migration, synaptic or myelin programs show discordant shifts beyond WT covariance and technical noise | All well-calibrated programs agree with one common shift and residuals are within control variability |
| H4: altered lineage representation without strong within-state displacement | Animal-level cell fractions change more than within-state developmental scores | Consistent within-state shifts independent of coarse composition |
| H5: measurement/selection or generic response | Effects track QC, capture, labels, stress, abundance, control background or batch; findings fail alternative labels and control-null calibration | Robust effects in independently defined states and balanced animals reduce, but do not eliminate, these explanations |

Models can coexist; a residual need not imply a new cell fate. Pseudotime is a molecular ordering, not elapsed developmental time. Three cross-sectional ages cannot establish individual transition rates, permanent fate, lineage ancestry or missed critical windows. A mutant may change the very markers used to define its state. We will not infer migration or absolute cell loss from relative recovered fractions.

## 4. Stage A — metadata and evidence gate (mandatory)

1. Read repository guidance, [roadmap](../ROADMAP.md), [dataset catalog](../../research/datasets/catalog.md), 003B protocol/findings/provenance if available, and primary paper methods. Record main SHA and exact branch/PR refs used. Do not modify previous studies.
2. Enumerate publisher supplementary tables/source data, GEO series/subseries/GSMs and processed files, code archive, CELLxGENE objects, access terms and advertised byte sizes. Inspect workbook sheet names and schemas before reading outcome columns. Inventory animal identifiers, pooling, litter, strain, sex, allele, stage, region, CMO tag, library/run, batch, author cell labels, QC and cell numbers. Join explicit keys; many nuclei or multiplexed libraries do not constitute independent animals. Verify whether samples are single animals, pools or repeated tissues.
3. Produce coverage by model × genotype × region × age × sex × animal/pool × cell state. Record shared WT controls, missingness and effective n. Verify which controls are matched and whether genotype is confounded with strain, sex, litter or preparation. A pool is one experimental unit unless independently separable; technical splits are aggregated.
4. Inventory author methods for RG progression, pseudobulk DE, GSEA, network convergence, composition, sex and developmental analyses, and any existing trajectory decomposition. Create a novelty matrix of exact published endpoints and proposed extensions; search adjacent methodological literature (developmental age prediction, perturbation manifold projection, heterochrony, trajectory differential testing). Novelty is unestablished until this review.
5. Freeze metadata-derived eligible strata, labels, contrasts, modules, direction metrics, gene universe, control handling, software versions, budget and stop decisions in config.yaml before examining new genotype outcomes. Known published outcomes are prior knowledge. Any subsequent change is versioned and explicitly exploratory.
6. Verify access, licenses, checksums/ETags, expected bytes, ability to subset remotely and actual count semantics. A normalized object is not a count matrix. Do not reconstruct counts by exponentiating log values. No raw FASTQ, ATAC fragments or whole multiome archives in v0.2.

**Gate A:** If source attribution, genotype-to-unit mapping or lawful bounded acquisition fails, release metadata audit and blocker only. If supplement-level effects are available but animal-level data are not, proceed to Stage B descriptive analysis only. Do not emulate animal-level confidence intervals from genes or nuclei. If genotype is fully confounded within a stratum, no adjusted genotype estimate is identifiable.

## 5. Stage B — published supplementary results (standalone contribution)

### B1. Extract and reproduce

Acquire the smallest useful files first: sample/design table, cell composition or figure source data, RG-specific DE (the article references Supplementary Table 2), broader DE and enrichment tables (including the article's Supplementary Table 5 for GSEA), and relevant source data. Exact table/sheet mapping must be verified, not inferred from numbering.

Create an immutable local manifest with source URL, release/version, timestamp, file size, SHA-256, license and extraction code. Convert to long-form tables with model/allele, contrast orientation, control definition, stage, region, sex, cell label, stable gene ID/symbol, log fold change, standard error, p/q value, tested status and provenance. Retain author scale and denominator; distinguish untested, not reported, NA, zero and non-significant. If only significant DEGs are released, do not treat absent genes as unchanged or calculate whole-vector alignment. Reproduce selected author summary values and plots to tolerances set from reported precision; reconcile discrepancies before extending them.

### B2. Primary summary

For Setd5, summarize signed effects by stage and state, along with coverage, uncertainty and relevant author pathway effects. Avoid ranking by significant-DEG count. If complete effects exist on a shared gene universe, calculate RMS log fold change, median absolute effect, signed module summaries and correlations, alongside noise estimates where standard errors are supplied. Treat these as descriptive unless unit-level sampling variation is available. If weights depend on standard errors or abundance, estimate the rule without selecting mutant extremes; show unweighted sensitivity.

Compare Setd5 with all eligible models in the same stage and state; distinguish heterozygous chromatin regulators from other alleles and mechanisms. Do not choose only models with significant effects. Report uncertainty of comparability and use shared controls explicitly. Author GSEA results are published summaries, not independent validation of our reanalysis.

If an independently computed WT developmental contrast is available on exactly compatible features/scale, run the Stage D projection as a descriptive pilot. Otherwise stop short of timing estimation; do not infer a trajectory from mutant DE alone. Stage B is complete even if matrices exceed the budget.

### B3. Focused primary-literature evidence audit

Extract Sessa Supplementary Fig. S4C and associated methods: genotype and allele, differentiation culture conditions, duration, markers (verify TUBB3/MAP2/O4 and denominators), biological replicate identity, number of independent cultures, quantitative effect, uncertainty and tests. Prefer source numbers; if digitization is unavoidable, document calibration, resolution and uncertainty; do not turn visual estimates into exact measurements. Record availability of apoptosis, proliferation, lineage-tracing and maturation controls. Examine Deliu differentiation stages and the apparently divergent progenitor findings in Sessa versus Nakagawa; distinguish experimental systems, age, allele and endpoint. Review the existing LEA conventions and record direct observations versus interpretation. This audit supports biological framing, not statistical replication of Mouseome.

## 6. Stage C — bounded matrix acquisition and WT reference

### C1. Coverage and prioritization

Primary lineage: cortical dorsal radial glia → intermediate progenitors → excitatory neuronal states, with E14.5 RG progression as a positive calibration. Restrict within-state contrasts to overlapping, homologous author-defined populations. A branch is not a proven lineage trace.

Secondary lineages: cortical inhibitory neurons/precursors (separate ventral progenitors only if actually sampled), and oligodendrocyte-lineage OPC → differentiating oligodendrocyte states. Keep subtype/origin differences explicit. No assumed ventral progenitor coverage in a cortex-only dissection; do not align unrelated branches on one axis. Mature populations absent at E14.5 are not missing-at-random observations.

Prioritize Setd5 + matched WT cortex, E14.5 first for calibration, then P4 and P14 for stage-aware comparisons; secondary lineages only after the metadata gate. Expand to other genotypes only if affordable. If object partitioning is unavailable, prefer remote row/column slicing or author pseudobulk exports; verify that slicing actually bounds network transfer and preserves whole-library totals. Do not download the full object merely to subset it locally if the transfer cap would be violated.

Proposed frozen coverage rules (review before use): at least 3 independently identified units per arm and 100 nuclei per unit-state for standard descriptive estimates; relaxed descriptive sensitivity at 2 units and 30 nuclei, distinctly flagged. Do not drop a unit merely because the relevant lineage fraction is zero; composition includes zero counts with a valid denominator. For trajectory fitting require at least 3 training WT units per covered stage in each fold, adequate state overlap, and a held-out-unit calibration. Prefer 5+ units per arm when available. Sex-specific or interaction inference requires comparable coverage within each sex; otherwise report descriptive estimates or a justified pooled adjusted contrast. These minimums are feasibility gates, not guarantees of power.

**Eligibility by analysis.** At Stage A, enumerate feasible allocations for each stage and state using metadata. Freeze unit IDs or deterministic allocation rules, matching blocks, allowed permutations, minimum precision, calibration thresholds and failure actions before inspecting new genotype effects. At Stage C, verify actual coverage after QC and record each decision in the gate log. Keep litters together where they define independent clusters. Passing one gate does not imply eligibility for the next.

| Analysis | Required evidence | If unavailable |
| --- | --- | --- |
| Descriptive pseudobulk | Coverage above and identifiable matched arms | Report coverage or flagged relaxed summaries only |
| WT reference | Training minimum above, independent held-out WT and successful C2 calibration | Omit developmental projection |
| Signed displacement inference | Independent test controls, estimable design, calibrated test and sufficient resolution for planned multiplicity correction | Report descriptive a only if reference and contrast are valid |
| Signal energy and distortion | Two independent matched contrasts in a common independent reference for signal energy. Require D4 calibration for a distortion test | If splits fail, report observed geometry only. If D4 fails, omit the distortion test |
| Cross-model reproducibility | At least four comparable models including Setd5, independent splits and matched comparisons as specified in F | Restrict to descriptive model summaries |

Record the attainable p-value grid for permutation tests. For example, with three independent units per arm, all 20 unrestricted allocations and an absolute mean difference, complementary assignments tie. The smallest exact two-sided p-value is 2/20 = 0.10. Repeated folds and extra nuclei cannot improve that resolution.

### C2. Preprocessing and independent reference

Verify integer RNA counts, feature IDs, library totals, normalization and source QC; use raw count pseudobulk for gene-level models if verified. For descriptive geometry use log-CPM on animal/state aggregates or appropriate normalized expression, documenting the transformation, zero handling and scale. Never sum log-transformed values as counts. Aggregate per animal before effect inference; do not weight animals by nuclei count except explicitly labeled precision sensitivity.

Use author labels for the primary analysis but audit their dependence on genotype and developmental markers. Alternative broad ontology and WT-trained classifier are sensitivity analyses with out-of-distribution/rejection scores; do not force mutants into WT classes. Separate cell-state composition from within-state expression and also report broad-lineage results where feasible. Show rejected/unassigned fractions by sample. Do not regress away cell cycle or stress by default; they may be mediators. Compare adjusted sensitivity only if interpretable.

Fit developmental axes using WT animals only. Start with a simple stage/state pseudobulk reference, then WT-only diffusion pseudotime/Slingshot or another pinned, justified method within adequately sampled branches. Root on an independently justified early WT state, orient using known age, and constrain branch topology with prior annotation. Do not use the mutant data for variable feature selection, PCA, batch integration, reference centering/scaling, manifold fitting, root choice or direction selection. Use frozen stable feature sets, exclude the perturbed gene from primary trajectory scores (also exclude all 11 perturbed genes in cross-model sensitivity), and record sensitivity to cell-cycle genes and marker overlap.

Split by animal/litter, never by nuclei. Fit reference and feature transformations on training WT only; project held-out WT with the same out-of-sample transform. Verify ordering of known age/state, monotonicity of independently defined maturation modules where expected, reconstruction error, overlap and stability across unit folds. Show leave-one-unit/litter-out results and depth-matched resampling. A shared control animal cannot simultaneously train a direction and serve as an independent test control in the same fold. If age and batch are inseparable or held-out WT ordering is unreliable, do not interpret a mutant projection as developmental timing. An age classifier alone may capture batch or composition.

## 7. Stage D — developmental displacement versus distortion (primary analysis)

### D1. Estimand and baseline

Within each eligible lineage/state and stage, estimate the signed mutant-vs-matched-WT gene-expression contrast vector d on the frozen gene universe and compatible log-expression scale. Use animal-level pseudobulk logCPM/voom or edgeR/DESeq2 for count effects where appropriate, with design chosen from audited metadata (genotype, sex, justified batch/litter terms; check rank and residual degrees of freedom). Model age-specific effects; do not extrapolate between nonoverlapping labels. For a common displacement metric, derive both d and WT direction v on the same transform and feature order.

Keep three targets separate in the analysis tables and figures.

| Target | Contrast | Interpretation |
| --- | --- | --- |
| E14.5 progression | Project within a supported dorsal branch onto its local WT direction at E14.5 | Earlier-like or later-like differentiation within that branch |
| Postnatal maturation | Project P4 and P14 effects separately onto the WT P14 minus P4 contrast in homologous states | Alignment with postnatal maturation |
| Genotype-by-stage interaction | Estimate the difference of genotype effects between comparable stages on one fixed expression scale, accounting for shared controls | Change in perturbation effect across sampled ages |

Do not connect embryonic radial glia and postnatal neurons on one continuous clock or subtract coefficients from separately scaled axes. An interaction requires comparable states and a joint estimable design. Report unsupported comparisons as unresolved.

Estimate v independently from WT-only reference: an age-to-age contrast for comparable states, or a local derivative of a smooth within-branch WT trajectory if supported. Freeze the local window and orientation. If only an age contrast is identifiable, call the result alignment with that contrast rather than local tangent/pseudotime. Normalize v to unit length under a frozen positive diagonal metric W (primary W=I after WT-derived scaling with a variance floor; report unscaled and robustly weighted sensitivity). All scaling is fitted on reference animals; no outcome-based weighting.

### D2. Vector decomposition

Using a weighted inner product, define:

- a = (vᵀ W d)/(vᵀ W v), signed projection coefficient; a < 0 is earlier-like relative to the WT orientation, a > 0 later-like.
- d_parallel = a v; r = d − d_parallel.
- parallel magnitude = ||d_parallel||_W; residual magnitude = ||r||_W.
- signed cosine = (vᵀ W d)/(||v||_W ||d||_W).
- alignment fraction = ||d_parallel||_W² / ||d||_W² when d is reliably nonzero.

Do not report a fraction for negligible or noise-dominated d, or a projection if v is near zero/unstable. A high alignment fraction does not establish a causal delay; a high residual fraction may reflect noise, state mixture, an inaccurate tangent or missing axes. The coefficient is in reference-coordinate units, not days. Report the full decomposition and WT calibration, not just a scalar ranking. For nonlinear references, compare nearest-trajectory position and out-of-manifold distance as a sensitivity; reject distant extrapolations and ambiguous branch assignments.

**Signal energy.** The observed alignment fraction describes the measured contrast. Noise across many genes can inflate its denominator and the residual magnitude. Where C1 permits, construct two independent estimates d₁ and d₂ of the same adjusted contrast with disjoint mutant and WT clusters, matched covariate distributions and a common WT reference trained outside both splits. Use identical features, scaling, W and v. Conditional on the reference, independent mean-zero estimation errors give the following signal energy estimates.

- Total signal T = d₁ᵀ W d₂.
- Aligned signal P = (a₁ v)ᵀ W (a₂ v).
- Residual signal R = r₁ᵀ W r₂ = T − P.

Average energies over prespecified balanced splits before taking P/T. Refit the reference and repeat splitting in joint cluster resamples for uncertainty. Keep signed estimates, including negative values, and flag unstable or out-of-range ratios without clipping. Report a signal fraction only if T is reliably positive under the frozen precision rule and the ratio is stable. Otherwise leave the biological fraction unresolved. Cross-products address contrast noise. They can still reflect systematic error in the learned WT direction.

A multiaxis fit may be considered only after the single-axis calibration and must be predeclared with cross-validation, rank checks and orthogonalized or jointly fitted reference axes. Do not select additional axes merely to minimize residuals in mutant samples.

### D3. Reliability and uncertainty

Cross-fit WT directions and controls by animal/litter; preserve each original unit's role in each fold. Re-estimate the entire reference and mutant contrast under unit-level bootstrap or leave-one-unit-out sensitivity (cluster by litter where justified). If matched shams are infeasible, record this and withhold tests that require them. If sample size is small, emphasize raw unit points, leave-one-out range and uncertainty limitations rather than unstable percentile intervals. Build WT-vs-WT sham contrasts of comparable group sizes and matched age/sex/batch, recomputing the reference without test controls. Use exact/restricted permutations only where exchangeability holds. Compare observed total and residual magnitudes to this technical/biological null. Shared controls and overlapping reference folds produce dependence; retain joint resamples across models rather than independent pairwise tests. Independent replicate splits can estimate signal reliability when n permits; do not assume noise-free d.

Report all eligible dorsal cortical stage/state contrasts. Apply Holm correction across the prespecified primary signed displacement tests. Treat residual distortion as a separate secondary family with Holm correction across eligible D4 tests. Freeze family membership rules, significance levels and the signed test statistic before outcomes. Use BH within prespecified exploratory module and cross-model families only where valid p-values exist. Omit inferential p-values and q-values where calibration or design fails. Evaluate power from WT variability and the observed design.

### D4. Can a pure shift explain the residual?

WT shams measure variability at zero displacement. A genuine shift along a curved trajectory can also generate a residual against a fitted tangent. Before mutant projections, simulate the observed unit counts, matching, depth, shared controls and correlated gene variation using WT data only. Freeze the simulation generator, seeds, repetition count, shift and residual grids, error tolerances and minimum power in advance. Use held-out WT profiles or an independently estimated WT progression curve as the generating reference where supported. Refit the analysis reference, scaling, folds and contrasts in each replicate.

| Condition | Construction | Check |
| --- | --- | --- |
| No perturbation | Generate both arms at the same WT position | False positives for displacement and distortion |
| Pure displacement | Shift along WT progression in either direction over the supported range, including curvature where estimable | Bias in a and false distortion calls |
| Mixed perturbation | Add a known W-orthogonal component to the shifted profile | Power and recovery of residual energy across effect sizes |

Use R as the distortion statistic when independent splits are available. Compare it with the pure-shift distribution across the full prespecified plausible shift grid, using the largest upper-tail p-value across null shifts. Validate the grid resolution and false-positive control on separate simulations, and report Monte Carlo uncertainty. If only a linear age contrast is supported, restrict conclusions to deviations from that contrast. If the null cannot represent the relevant WT variation, calibration fails or independent splits are unavailable, omit the distortion test. Low power leaves absence of distortion unresolved.

## 8. Stage E — program-specific timing and cellular composition

### E1. Program asynchrony

Freeze independent, versioned gene sets for proliferation/cell-cycle exit, radial-glial and neuronal specification, migration, neuronal maturation/synaptic programs, OPC identity and oligodendrocyte maturation/myelination, plus stress and QC negative-control modules. Use externally defined developmental evidence or WT-only training; document sources and overlap. Do not derive panels from mutant DE or the 003B marker signal. Separate inhibitory lineage markers from functional GABAergic markers; include the original four-marker rule only as a transparent secondary check, not independent proof.

Estimate module scores in each animal/state using the same normalized scale and held-out WT reference. For each well-calibrated module with an identifiable WT directional contrast, estimate a module-specific displacement using the corresponding WT slope or projection. Normalize to comparable reference coordinates only where valid. Modules may be nonmonotone; analyze those as state-specific expression rather than timing. Quantify discordance as the weighted variance of module displacements around the common shift, accounting for shared genes and estimated WT module covariance. Use a simple diagonal estimator and sensitivity with non-overlapping panels; more complex covariance regularization only if the number of independent units supports it. Compare discordance to matched WT sham contrasts. A module with weak WT age association cannot support a timing estimate.

### E2. Composition and the 003B question

For each animal, report recovered fractions among all QC-passing cortical nuclei and among prespecified neuronal or lineage denominators. Show actual counts, zeroes, denominators, and author/alternative label concordance. Use a prespecified log-ratio balance or appropriate sample-level compositional model where coverage permits; report differences in percentage points as well. Relative fractions cannot establish absolute cell counts. Broad and fine labels are dependent. Check QC, age, sex, dissociation/nucleus recovery and ambiguous calls. Avoid conditioning solely on cells meeting a marker rule when testing expression of those same markers.

For inhibitory states, compare developmental scores, proportions, and expression of Dlx1/Dlx2/Gad1/Gad2 with independently defined identity panels; assess subtype mixture and possible marker loss. Compare with 003B qualitatively, not as direct E18.5 replication (different stage and scRNA versus snRNA). If the new study has no matching state, record non-comparability. For oligodendrocyte lineage, separate OPC abundance and state progression from mature myelin programs; normal baseline SETD5 abundance in human reference datasets is not a mutant-response measure.

### E3. Time-window interpretation

Estimate effects separately at E14.5, P4 and P14; where matched states exist, compare genotype-by-stage contrasts. A shrinking effect is compatible with molecular catch-up, not proof of recovery in the same cells or normal function. A nonsignificant late contrast is not equivalence. If meaningful equivalence margins can be fixed from WT reproducibility before viewing outcomes, report equivalence intervals; otherwise use "unresolved", not "recovered". Do not infer the onset or duration of a critical window from these sparse snapshots.

## 9. Stage F — convergence versus genotype-associated residuals

Proceed only if several models share comparable states, feature sets, reliable effect estimates and appropriate controls. Analyze all eligible models, report exclusions and dosage/allele differences, and stratify chromatin regulators versus other mechanisms descriptively. A minimum of 4 eligible models including Setd5 is proposed for a comparative pilot, not a basis for population-wide generalization.

Build a model × stage × state table of signed displacement, calibrated residual magnitude, module asynchrony, and reliability. Compare cosine/Spearman similarities of full d vectors, parallel components and residual vectors on the same gene universe/metric. Do not infer increased convergence simply because the parallel components are projected onto the same direction: for a common one-dimensional v this is algebraically imposed. Instead compare signed displacement magnitude/direction across models and assess cross-model residual similarity relative to matched WT nulls and unreliability. Test whether residuals retain reproducible model-associated signal across independent animal splits, where available; shared reference errors and WT controls can create apparent convergence. Follow the author's split-control idea as a sensitivity if coverage supports it; preserve dependence in joint resampling. Do not treat gene pairs, model pairs or states as independent observations. Compare homologous state/stage only before any wider mapping.

**Prespecified model comparison.** In each eligible state and stage, form two independent sets of matched contrasts A and B. Keep every animal or litter on one side across all models, with reference training separate from both sides. Match split sizes, precision and control-sharing patterns where possible. For each model i and vector type x (residual r or full d), subtract the mean cross-split cosine similarity to other models j from the same-model similarity between xᵢᴬ and xᵢᴮ. Average both split orientations and give each model equal weight. Call this difference Δ(x).

Report Δ(r), Δ(d) and their paired difference Δ(r) − Δ(d) on the same eligible models and folds. Positive Δ(r) indicates greater within-model reproducibility than between-model similarity. A positive paired difference indicates stronger separation after projection. Also report signed a by model, split reliability, matched WT sham results and sensitivity to disjoint controls. Refit the shared reference in joint cluster resamples. If control overlap, background or unequal reliability could explain separation, report that limitation and withhold genotype-specific attribution. Omit cosines for negligible vectors.

A useful result is a reproducible common early-like component with distinguishable residuals; equally useful outcomes are inconsistent signs, negligible responses, residuals dominated by uncertainty, or nonidentifiability. No claim of syndrome-specific mechanism or diagnostic prediction. ATAC-seq integration, causal GRNs, human translation and experimental validation are future separately reviewed studies, not required for 003C completion.

## 10. Resources and execution sequence

Follow the lab's shared Codex Cloud contract with CPU only, a 3.9 GB address-space ceiling, 30 min per acquisition invocation, cumulative 2 GB biological payload budget including failed attempts/retries. Proposed internal allocations: 150 MB metadata, paper/supplement and code inspection; 1.65 GB RNA data; 200 MB retry/reserve, all within the 2 GB total. These are ceilings, not required transfers. Meter all attempted biological payloads; conservatively reserve unknown or partial transfers, stop if a bound cannot be enforced. Inspect Content-Length/range behavior and compressed/uncompressed sizes; do not silently assume HTTP range support. Cache, hash and resume. Measure free disk and expected working set; use sparse CSR/CSC, backed AnnData or streaming summaries, one stage/partition at a time; benchmark a small subset and abort before memory/disk/time limits. Do not densify whole matrices. Do not switch to paid compute or increase limits without user approval.

Sequence:
- A: source inventory, design gate, literature/novelty map, resource feasibility; commit the frozen config and manifest before outcome inspection.
- B: supplement extraction and source-result calibration, Sessa audit, descriptive findings; commit a standalone report. If blocked later, this remains a complete contribution.
- C: conditional RNA acquisition, allocation checks, WT reference calibration and D4 simulations. Log resource use and endpoint eligibility before mutant projections.
- D/E: Setd5 primary estimates, competing model diagnostics, secondary lineage/composition work when supported.
- F: conditional cross-model comparison. No need to acquire ATAC or all 11 datasets if earlier gates fail.

Do not start all stages concurrently. Stop after B if the matrix budget fails or no unit-level analysis is eligible, and propose the smallest next acquisition or author request. All post-freeze amendments must record rationale, timing relative to outcome access, and which outputs are exploratory.

## 11. Deliverables and engineering contract

Use this directory, leaving prior experiments unchanged. Suggested structure (create only when implemented):

    protocol.md
    config.yaml
    README.md
    sources.tsv
    snapshot.tsv
    provenance.md
    environment.lock
    src/{inventory,extract_supp,coverage,reference,pseudobulk,decompose,simulate,modules,composition,compare,figures}.py
    tests/
    results/{coverage,source_reproduction,supp_effects,reference_calibration,unit_scores,projection,split_allocations,signal_energy,null_calibration,composition,modules,comparative,gate_log}.tsv
    figures/
    findings.md
    literature-evidence.md

Use Python/pandas/openpyxl for supplements, sparse scipy/AnnData/Scanpy for RNA and an audited count model if counts/design allow. Pin dependencies and seeds, command lines, input hashes, feature maps, exclusions, sample aliasing, units, stage/region conventions and versions. Store raw source objects and private caches outside Git; publish only permitted aggregate tables and code. Check redistribution terms separately from access rights. Record actual downloads, wall time, peak RSS, failures and stdout/stderr. Never claim a stage ran unless it did.

Minimum tests: schema and contrast sign; missing-versus-zero; duplicate animal/library handling; count-layer and full-library denominator semantics; synthetic known delay/advance and orthogonal perturbation; zero/unstable direction and effect handling; identity of weighted projection and orthogonality; mixed-program synthetic case; no mutant/test WT leakage into reference transforms; control-sharing and clustered resampling; composition zero handling; resource caps and partial-download accounting; deterministic replay of aggregate outputs. Include tests that fail on deliberately invalid designs. Software tests do not establish biological validity.

For v0.2, also test that unavailable independent splits block signal fractions, complementary assignments give the expected permutation resolution, T = P + R, unstable denominators suppress ratios, and curved pure shifts enter the distortion null. Verify that distinct, reproducible model effects yield positive Δ(r) in a synthetic example and that shared controls never cross split boundaries.

Figures: coverage/attrition grid; unit-level RG and lineage scores; WT-held-out calibration and mutant out-of-reference scores; alignment vs residual plots with WT-null calibration; module shift profiles; composition with all sample points; comparative heatmaps when eligible. Include descriptive uncertainty and annotate blocked cells instead of imputing.

**Acceptance criteria:** Stage A alone is useful when access fails. A+B with reproducible tables and evidence audit is a valid independent milestone. C/D projections require a validated reference, identified units, correct scale and actual run logs. Include the C1 allocation decisions and D4 calibration results or specific reasons for omission. E/F are conditional. Findings must distinguish published replication, secondary exploratory results, unresolved hypotheses and blocked tests. Report any contradictory result. Open/maintain a PR for review; do not merge without human approval.

## 12. Decisions for human review

- Approve the dorsal cortical lineage as primary and inhibitory/oligodendrocyte branches as secondary rather than assuming inhibitory vulnerability.
- Review the analysis-specific allocation gates, calibration criteria, signed displacement endpoint, secondary distortion test and resource allocations before freezing.
- Confirm whether Stage B alone is sufficient if matrix access fails; any budget expansion requires a separate decision.
- Check scientific novelty against Mouseome methods and prior trajectory decomposition literature. The decomposition is a simple projection, not claimed to be a novel mathematical method.
- Review the unresolved 003B assumptions and Sessa evidence before using them as motivation for follow-up. Neither is required as a dependency for 003C.

No code, biological data, or new findings accompany this proposal. Update the shared roadmap and dataset catalog with confirmed dataset facts after the metadata gate; this proposal deliberately avoids changes to shared files while PR #13 may still touch them.
