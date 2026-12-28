# Research roadmap — next computational experiments

Date: 2026-12-15. Status: proposed, AI-assisted; not executed, not human-reviewed. This is a living research plan, not a commitment to complete every study.

## Starting evidence and purpose

The [founding memorandum](../FOUNDING_RESEARCH_MEMORANDUM.md) asks why broadly acting chromatin regulators produce relatively specific developmental phenotypes. The next experiments distinguish normal expression, cellular response to perturbation, and regulatory context rather than treating expression as a proxy for vulnerability.

[001A](001-developmental-expression/findings.md) established technical feasibility but failed its donor gate. [001B (draft PR #5)](https://github.com/najasplus/chromatinopathies/pull/5) is an executed exploratory follow-up: 32/525 populations passed the exact-week donor gate; 16,511 nuclei from 10 donor labels across heart, lung, spleen and thymus. SETD5 was detected in all 105 eligible donor strata. Detection was depth sensitive. A week-17 vascular endothelial versus endocardial contrast (371 versus 177 median donor CPM, three paired labels) survived directional checks, but was selected after inspection. Brain coverage failed; timing and tissue specificity remained unresolved. Neither result establishes dosage sensitivity or syndrome specificity. Keep both records unchanged; do not treat PR #5 as merged until it is.

Candidate data sources are tracked in [the dataset catalog](../research/datasets/catalog.md). The catalog is not a data or license audit.

## Execution order and decision gates

| ID | Study | Priority / dependency | Independent deliverable |
| --- | --- | --- | --- |
| 001C | Expression background and neural reference | Exploratory neural analysis executed; matching gate failed | Coverage report, donor-level neural expression map |
| 001E | Oligodendrocyte-lineage SETD5 enrichment and specificity | Stage A stopped for insufficient paired donors | [Coverage and findings](001-developmental-expression/001e/findings.md) |
| 003A | Comparative perturbation response in human neural states | Start independently of 001C | Reproducible effect matrix and convergence analysis from public processed results |
| 003B | Cell-state response to heterozygous Setd5 loss in mouse | [Strict unit audit STOP; historical prefix-level pilot](003b-mouse-perturbation/findings.md) | Explicit approved crosswalk and independent verification of units, or independent cohort |
| 001D | Independent heart contrast | After independent donor and annotation check | Replication or documented nonreplication/insufficient coverage |
| 004A | Regulatory context and expression–response prediction | Conditional on interpretable reference and perturbation results | Held-out model comparison or explicit non-identifiability |

IDs 001C, 001D, 001E, 003A/B and 004A are provisional; 002 is already used by the bibliometrics study. Do not start all studies simultaneously. Prioritize 001C and 003A as two complementary, bounded Codex Cloud tasks. 003B may precede 003A if the public statistics are inaccessible.

## 001C — Expression background and neural reference

**Question.** Does broad but heterogeneous expression extend to developing neural lineages, and is the observed pattern unusual relative to similarly expressed genes?

**Inputs.** REF-001 (Velmeshev), REF-002 (Braun); REF-003/004 as alternatives. REF-000 provides discovery data but not independent validation. Pin dataset versions; identify reused source studies and donors before combining or claiming replication. Use the existing eight-gene panel.

**Design.** First query metadata only. Inventory donor × tissue/region × cell type × stage × assay × suspension; distinguish post-conception and gestational ages. Retain the original gate (at least three donor labels, each with at least 30 observations). Where exact-week coverage is inadequate, freeze biologically motivated age bands using only metadata and report exact-week and banded estimates separately. No forced pooling across assays or inconsistent cell ontology. Sample within strata, cap at 200 observations/donor and 200,000 total subject to resource benchmarks. Use verified full-library raw denominators, donor pseudobulk CPM, detection, donor variability, breadth at 5/10/20%, tau only for comparable populations; distinguish absence from zero. Depth and alternate draw checks are sensitivity checks, not independent validation.

**Background genes.** Preserve the 001C concept from the original protocol: choose controls in an independent assay/stage-matched reference, excluding targets, up to 10 per target, within 0.25 log2(CPM+1), five percentage points of detection and 20% transcript length; use stable tie breaking. Defer comparisons with fewer than five matches. Define a consistent transcript-length annotation in advance. Matching on overall abundance/detection makes marginal detection a conditioned property; test distribution across populations, heterogeneity, within-type contrasts and breadth beyond the matching variables, not rediscovery of those variables. Include a separately labeled broadly acting regulatory-gene background if feasible. Report control reuse and sensitivity to calipers; avoid treating eight genes as independent random samples of all chromatinopathies.

**Predictions.** Broad neural expression with similar heterogeneity to controls weakens a simple expression-localization account, but does not demonstrate vulnerability. Reproducible enrichment beyond matched controls supports prioritization of those populations. Neither result is evidence of causality. Report absent neural coverage as an informative failure; do not choose age bands or controls after inspecting target profiles.

**Outputs.** Metadata coverage audit, frozen configuration, sample hashes, donor-level aggregates, expression and comparison tables, figures, uncertainty/robustness and limitations. A complete coverage assessment is an acceptable first milestone even if count access fails. Separate exploratory from independent replication.

## 001E — Oligodendrocyte-lineage expression specificity

**Update, 2026-12-20.** [001C](001-developmental-expression/001c/findings.md) and the [age-pooled brain follow-up](001-developmental-expression/brain-pilot/followup.md) found higher SETD5 abundance in OPC or oligodendrocyte labels, but stage resolution and the matched-background comparison remain unresolved. Prioritize a metadata-first independent prenatal cortical cohort, donor-paired OPC versus neuron contrasts, and controls matched in a separate reference. Distinguish normal expression from mutant response or maturation delay. See the [detailed 001E protocol](001-developmental-expression/001e/protocol.md) for gates, matching, decision thresholds, resource bounds and deliverables. Proposed only; no new outcome data accessed. 001D and 003B remain independent studies.

## 003A — Comparative human neural perturbation landscape

**Question.** Are transcriptional responses to different developmental regulators more similar within a cell state than across states of the same perturbed gene? Does SETD5 have a reproducible distinct component?

**Inputs.** COMP-002 (GSE319096, Zenodo 19457279): begin with public supplementary gene-level statistics, not the 4.9 GB archive. COMP-001 (CHOOSE, Zenodo 7083558) is an independent candidate for qualitative or harmonized validation, conditional on comparable perturbation and state definitions.

**Design.** Audit perturbation type/dose, controls, independent clones/lines/replicates, batch, differentiation stage, guide efficacy and gene coverage. Do not equate complete knockout with heterozygous loss. Freeze shared gene universe and effect-size definitions. Prefer log-fold changes with uncertainty over significant-gene counts; assess common stress, proliferation and differentiation signatures, rather than automatically regressing them out. Quantify signed effect-vector similarity (Pearson/Spearman or cosine), magnitude, and shared versus gene-specific components. Compare within-state cross-gene and within-gene cross-state similarity; account for correlated pairwise comparisons and noise/reliability. Where replicate-level data exist, use resampling at experimental-unit level and hold out replicates/lines; otherwise report descriptive similarity without pretending uncertainty is identifiable. Compare both raw and appropriately nuisance-adjusted results. Distinguish reanalysis of reported findings from novel tests.

**Falsifiable contrast.** If cell context dominates, within-state cross-gene similarity should exceed within-gene cross-state similarity under a balanced, reliable comparison; if gene-specific molecular function dominates, the reverse may hold. Mixed results are expected and informative. This tests response architecture in experimental models, not clinical syndrome specificity.

**Outputs.** Source/design audit, effect matrix and reliability diagnostics, similarity heatmaps, candidate shared and distinct programs, explicit blocked analyses. Do not fetch a full archive beyond the budget.

## 003B — Heterozygous Setd5 perturbation in developing mouse brain

**Question.** Which cell populations show the strongest within-state transcriptional changes, and are these associated with baseline Setd5 expression?

**Input.** PERT-002, GSE120960 (E18.5). Verify sample/animal or pool identity, genotype, count semantics, sex/batch and cell labels; reported two samples per genotype is a low-replication exploratory design.

**Design.** Preserve sample IDs; do not treat cells as replicates. Analyze cell-state proportions separately from within-state pseudobulk expression. If raw counts and sample mapping permit, calculate genotype effect sizes and donor/sample consistency; use an appropriate count model only if identifiable, with clear limits on significance. Measure response magnitude over a fixed expressed gene universe, correcting or checking mean–variance and depth dependence; avoid differential-gene counts as the sole endpoint. Estimate baseline expression in WT samples, with uncertainty, and compare it with response across sufficiently represented states. Baseline and response estimates sharing WT data may be statistically coupled; use independent reference or split-sample sensitivity where possible. With very few samples, refrain from causal or general predictive claims. Distinguish within-state response from altered developmental composition and annotation shifts.

**Outputs.** Sample/feature audit, composition and within-state tables, descriptive expression–response analysis, candidate cell states and programs. PERT-001/006 can provide context but verify independence and compatibility before validation. Mouse E18.5 is not a direct match to a human PCW.

## 003C — Developmental trajectories

**27 December 2026 · [Exploratory findings](003c-developmental-trajectories/findings.md).** The Mouseome metadata and supplementary analyses ran. Pooled E14.5 Setd5 forebrain nuclei show a greater radial-glia share and a smaller cortical-plate share. Setd5 and WT have no shared E14.5 multiplex. No cortical stage passed the prespecified overlap gate. The [sample-level follow-up](003c-developmental-trajectories/followup/README.md) recovered all cortical sample counts and localized the P4 gap to two Kmt5b samples. Equal weighting preserved the E14.5 pattern. Litter keys and independent WT batch coverage remain unresolved. The Sessa S4C audit remains incomplete.

## 001D — Independent validation of the 001B heart contrast

**Question.** Does higher SETD5 RNA abundance in vascular endothelial versus endocardial cells recur in an independent human fetal heart cohort?

**Input.** REF-008, Developing Heart Cell Atlas. Verify independent source donors and ontology/annotation equivalence before comparing. Primary comparison near week 17 post-fertilization, with exact week preferred; freeze any alternative age window before looking at expression. Use at least three paired donor labels with at least 30 observations on each side, consistent assay/suspension, pseudobulk CPM and detection. Report paired effects, direction and magnitude with uncertainty, depth sensitivity, and any annotation ambiguity. Do not cherry-pick alternative contrasts when the target fails. Report replication, nonreplication, or insufficient coverage distinctly.

## 004A — Regulatory context and predictors of perturbation response

**Question.** Does baseline regulatory context predict perturbation response better than expression of the perturbed gene alone?

**Inputs.** Only proceed after 001C/003A or 003B establish compatible, sufficiently replicated states. REG-001 and REF-005 RNA/ATAC, REG-002 SETD5 ChIP-seq, and COMP-001/002 as appropriate. Confirm species, stage, context and perturbation compatibility. Accessibility does not imply SETD5 binding.

**Design.** Define response magnitude and cell-state mapping independently of candidate predictors. Compare simple baseline models (depth/abundance and perturbed-gene expression) with a small prespecified set of regulatory predictors (e.g. differentiation state, proliferation, chromatin accessibility or independently defined target/program scores). Hold out whole experimental units, states or genes as appropriate; fit all preprocessing in training data, avoid circular target selection and leakage. Report out-of-sample performance and uncertainty; if sample size or cross-study mapping makes prediction unidentifiable, stop at descriptive comparisons. No complex ML merely for novelty. Distinguish predictive associations from mechanistic explanations.

## Shared Codex Cloud execution contract

- Read repository instructions and relevant completed experiment records; work in a separate branch per study. Keep 001A/001B and the Literature Evidence Auditor intact.
- CPU only, no paid resources, default 3.9 GB address-space ceiling, 30 min per acquisition invocation and 2 GB cumulative biological payload budget per study including retries; meter or conservatively bound transfers. Benchmark before acquisition; cache and resume. Stop with a precise blocker if a bound cannot be enforced. Revisit budgets explicitly rather than quietly exceeding them.
- Use only appropriately licensed public processed biological data; record exact accession, release/version, DOI, file hashes/ETags, assay, raw-count semantics, source cohorts, license and data-access terms. No individual clinical/genetic records; no raw matrices, linkable donor identifiers or private caches in Git.
- Freeze protocol and sampling before target-expression retrieval or outcome inspection. Label post hoc analyses. Include source/design checks, biological-unit replication, missingness, confounding, sensitivity and independent validation. Do not pool discovery and validation or imply that passing software tests validates biological claims.
- Deliver a self-contained experiment directory: protocol, frozen config, provenance, source code, environment, tests, aggregate tables, figures, execution logs/resource usage, findings and reproduction commands. Execute when feasible, not just implement. Preserve negative results and failed gates. Open a PR; do not merge without review.
- Keep claims proportional to evidence. All persistent artifacts in English. Track dataset status and limitations in the catalog; do not infer suitability from catalog inclusion.

## Review and next decision

Following the exploratory 001C and brain-pilot findings, prioritize the proposed 001E specificity and independent replication study. 003B remains a separate sample-audited test of heterozygous perturbation; 003A full-effect analysis remains conditional on access. Reassess direct perturbation, independent heart replication and regulatory modeling after these gates. Reassess the roadmap as findings arrive. The ultimate question is how molecular function and developmental architecture interact; an expression map, a perturbation map and a regulatory map are intermediate scientific contributions, not a proof of syndrome-specific mechanisms.
