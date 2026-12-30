# Experimental roadmap

Living index of the [programme](../RESEARCH_PROGRAM.md), reconciled against merged main through [PR #15](https://github.com/najasplus/chromatinopathies/pull/15). AI-assisted planning, pending human review. Protocols, amendments, failed gates and dated findings remain the experimental record. The original memorandum and earlier proposals describe what was known at the time. See the [catalog](../research/datasets/catalog.md) for source IDs and [standards](../RESEARCH_STANDARDS.md) for status meanings.

## Choose a challenge

These five briefs are proposed for review before opening Issues. Work is nonexclusive. Start with one bounded question. **First** denotes high information value now, **parallel** a standalone contribution without waiting for another team, **conditional** a question to revisit only when its gates can be met. No timetable or commitment to execute the whole list.

| Brief | Priority and reason | First independent contribution | Compute after screening |
| --- | --- | --- | --- |
| [003D · Heterochrony](003d-heterochrony/README.md) | First. Composition alone cannot resolve timing. | Audit external reference and perturbation designs | Bounded matrix analysis if eligible |
| [006A · Phenotypic specificity](006a-phenotypic-specificity/README.md) | First. Test the premise before explaining it. | Rights, coverage and matched null design | Modest tables and simulations |
| [005A · Canalization](005a-canalization/README.md) | Parallel. Predictions without new biological data | Theory comparison and identifiability | Small CPU simulations |
| [001D · Cardiac replication](001-developmental-expression/001d/README.md) | Parallel. A single prespecified contrast outside neural tissue | Independent donor and label audit | Bounded count slices |
| [003E · Human neural perturbation](003e-human-neural-perturbation/README.md) | Parallel design audit. Cross-species claims depend on comparability. | Perturbation and control map | Tables first, matrices conditional |

### Shared resource limits

For new work use CPU only, no paid resources, a **3.9 GB address-space ceiling**, **30 minutes per acquisition invocation** and **2 GB cumulative biological payload per study including failures and retries**. Respect tighter study limits. Keep a persistent ledger across stages, preflight transfer and disk, reserve worst-case bytes, benchmark memory, use bounded reads, hash, cache privately and resume. Stop before a bound becomes unenforceable. Document and obtain explicit approval before increasing resources. Use only appropriately licensed public processed biological inputs. See [investigation package](../CONTRIBUTING.md#investigation-package) for reproducibility and privacy.

Planning estimates below are CPU working budgets, not historical measurements. **Small** means text, fixtures or summary tables, roughly <1 GB memory and minutes per check. **Moderate** means streamed tables or simulations, roughly 1–3 GB and minutes to hours. **Bounded matrix** means benchmarked slices near the ceiling, potentially hours offline. Large archives may be infeasible. A stop report gives the failed criterion, evidence, untested claims and smallest requirement for reopening.

## 001 · Expression and coverage

### 001A — Developmental expression pilot

[Executed exploratory pilot](001-developmental-expression/findings.md). Can the eight-gene panel be measured in REF-000? SETD5 was detected in 712 of 4,000 sampled nuclei from seven donor labels. Matched tissue coverage failed. **Archive and reproduce** for technical calibration only. Independent small offline coverage checks need the pinned sample and library definitions, acquisition needs bounded matrix access. Deliver a coverage and checksum comparison. Stop tissue inference at the failed pairing gate and avoid redistributing [linkable small groups](../READINESS.md).

### 001B — Donor-aware fetal expression

[Executed exploratory follow-up](001-developmental-expression/001b/findings.md), [merged #5](https://github.com/najasplus/chromatinopathies/pull/5). Assess breadth and paired differences using the full REF-000 inventory and frozen draws. Only 32/525 populations passed the exact-week gate. Depth changed detection and shared donors limited tissue comparisons. **Replication priority** goes to 001D because the heart example was selected after inspection. Independent analysts can check paired contrasts and thinning with moderate summaries or bounded matrix access. Deliver a replay and discrepancies. Stop where library alignment, donor coverage or matching fails. A new draw shares the discovery cohort.

### 001C — Expression background and neural reference

[Executed exploratory analysis](001-developmental-expression/001c/findings.md). REF-001/002 screened, Ramos (REF-004 within REF-001) analyzed. All four week-23 labels showed higher SETD5 CPM in oligodendrocyte precursor cells (OPCs) than in the broad neural class, a post hoc comparison. Panel detection depended on depth. **Conditional** independent background analysis could distinguish unusual enrichment from abundance. Follow the [matching protocol](001-developmental-expression/001c/protocol.md) using separate, assay-, region- and stage-compatible donors. Deliver coverage, calipers, reuse and sensitivity. Small metadata screening then bounded matrix. Stop matching below five qualifying controls per target or without an independent reference.

**Related, unnumbered study.** The [age-pooled Cao pilot](001-developmental-expression/brain-pilot/brain-pilot.md) and [paired follow-up](001-developmental-expression/brain-pilot/followup.md) explored brain and additional tissues. Oligodendrocyte labels ranked highly in brain. REF-000 is reused and stages are unresolved. Lower priority for independent replay of depth and pairing summaries. Use small aggregate checks, with bounded access only if transfer can be metered. Stop stage interpretation without validated subdivisions.

### 001D — Independent validation of the 001B heart contrast

[Proposed replication](001-developmental-expression/001d/README.md). Test vascular endothelial minus endocardial SETD5 abundance near 17 weeks post-fertilization in REF-008. Independent of neural studies. Require comparable labels and assay, verified donor separation from Cao and at least three paired donors with 30 observations per side. Deliver paired estimates and depth checks, or stop for overlap, ambiguous age or labels, inadequate counts or coverage. Keep nonreplication distinct from a failed screen.

### 001E — Oligodendrocyte-lineage expression specificity

[Stage A executed and stopped](001-developmental-expression/001e/findings.md). Test OPC enrichment versus neurons and matched backgrounds. Wang, Zhu and Lattke controls failed even the descriptive gate. **H1–H4 untested.** Conditional on new independent prenatal cortical material and a separate matching reference for specificity. Independent metadata searches are useful, small first then bounded matrix. Deliver a cohort overlap and coverage table. Follow the [protocol](001-developmental-expression/001e/protocol.md) within one cohort, five pairs at ≥100 nuclei per side for primary eligibility, three at ≥30 for descriptive feasibility only. Stop without support. Do not pool incompatible cohorts or infer dosage response.

## 002 — Research attention

[Archived bibliometric report](002-chromatinopathy-bibliometrics/expanded-pilot-2026-12-13.md). Are these disorders relatively understudied? Low priority pending recovery of the original queries, GeneCards counts, comparison sets, code and rights. A small independent provenance audit could deliver a manifest and replay or document irrecoverability. Stop reconstruction without the originals. A new matched disease-level design would address selection and general gene popularity as separate work. Do not use the reported counts as validated covariates.

## 003 · Perturbation, development and convergence

### 003A — Comparative human neural perturbation landscape

[Executed exploratory summary checks](003a-novelty/README.md) on COMP-002. In the [balanced nine-target comparison](../literature/003a-prior-art-2026-12-20.md), within-state similarity exceeded same-target cross-state similarity by 0.535. Selection and shared controls matter. The Fig. 2c subset discrepancy (152 versus 372) and SETD5 specificity remain open. Prioritize a small independent workbook audit of selection and denominators. Deliver reconciled rankings or the unresolved mapping. Stop at descriptions without complete signed effects, biological replication and control provenance. The full GEO archive exceeds budget. See 003H for independent extensions.

### 003B — Heterozygous Setd5 perturbation in developing mouse brain

**[Blocked under v0.4](003b-mouse-perturbation/README.md).** PERT-002 cannot currently support a fetal comparison of within-state responses or composition. [Earlier normalized calculations](003b-mouse-perturbation/findings.md) concern prefixes only. The later [review correction](https://github.com/najasplus/chromatinopathies/pull/13) supersedes the [conditional run](https://github.com/najasplus/chromatinopathies/pull/14). Only a small independent source audit is a current priority. Deliver documented evidence or a blocker. No downstream run without the exact prefix–GSM–fetus bijection, four distinct verified fetuses, independent evidence, human approval and fresh passing audit. Even then normalized values and sorting limit inference.

### 003C — Developmental trajectories

[Executed exploratory Mouseome metadata and supplementary analyses](003c-developmental-trajectories/findings.md). Did Setd5 perturbation shift or distort cortical development? **Trajectory stages blocked.** No cortical age met the shared-multiplex minimum. [Sample follow-up](003c-developmental-trajectories/followup/README.md) preserved higher radial-glia and lower cortical-plate shares at E14.5. No direct WT overlap, no litter key. Indirect estimates assume common additive batch effects. The P4 gap maps to two Kmt5b samples, but exclusion rationale is unknown. Keep P4 withheld. The [comparative follow-up](003c-developmental-trajectories/comparative/README.md) found both E14.5 directions across all eleven models, including comparators. Shared WT and compositional dependence limit specificity.

Prioritize small independent design and [Sessa S4C evidence checks](003c-developmental-trajectories/literature-evidence.md). Deliver a reviewed allocation or evidence gap. PERT-006 does not match the proposed in vitro series. Stop before RNA if the [protocol](003c-developmental-trajectories/protocol.md) and frozen allocation gates fail. Further analysis belongs in distinct investigations.

### 003D — Developmental heterochrony

[Proposed](003d-heterochrony/README.md). Seek earlier- or later-like within-lineage effects using an independent cortical reference and separately eligible Setd5 perturbations. Deliver an overlap audit, held-out age calibration and signed contrasts if possible. Stop projection for failed calibration, batch aliasing, selection or missing units. A new reference alone cannot repair Mouseome. Preserve fate, survival and annotation alternatives.

### 003E — Comparative human neural perturbation

[Proposed](003e-human-neural-perturbation/README.md). Audit CHOOSE (COMP-001), COMP-005 organoids and COMP-002 induced states for a human counterpart to the mouse composition pattern. Deliver a dose, lineage and unit crosswalk and eligible human estimates. Stop translation where developmental homology, controls or independent replication fail. Mosaic assignment and knockout cannot be assumed equivalent to heterozygous loss.

### 003F — Inhibitory neuronal vulnerability

**Conditional concept.** Do inhibitory differentiation or function change disproportionately? [Marker ambiguity](../literature/inhibitory-neurons-2026-12-27.md) and mixed 003C subtypes argue for independent systems before expansion. Screen COMP-001/002 and Mouseome for comparable lineages, stages, verified independent units and doses. A small specialist audit could propose a cross-system marker and function map. Bounded matrix analysis would separate composition from within-state effects and test a direct lineage interaction. Stop recurrence claims without independent comparable systems, and functional claims without functional endpoints. Exclude blocked 003B calculations as biological evidence.

### 003G — Oligodendrocyte development

**Conditional concept.** Does reduced dosage change commitment, maturation or function? [001C](001-developmental-expression/001c/findings.md) and 001E concern normal expression. 001D is a separate heart question. [003C P14](003c-developmental-trajectories/comparative/README.md) suggests composition worth checking but lacks adequate overlap. Independent glial specialists can screen stage-resolved perturbation cohorts against Mouseome and REF-001 context. Deliver a small marker and coverage audit, then bounded composition and within-stage contrasts if supported. Stop without validated stages, independent matched dosage comparisons or sufficient batch overlap. Myelin function needs direct evidence.

### 003H — Perturbation specificity and convergence

**Conditional concept.** Do signed responses distinguish SETD5 beyond generic developmental stress? Wait for reliable effects and independent control allocation beyond 003A/C. Compare COMP-001/002 or Mouseome within comparable states, including non-chromatinopathy comparators such as the panel's ubiquitin-related models after checking classification and allele. Independent methods teams could deliver moderate split-control simulations and a reliability-adjusted similarity benchmark. Compare stress, proliferation and compositional nulls, preserve shared-control dependence, test on held-out units. Stop specificity inference if batch, common controls, dose or low reliability explain the result.

## 004A — Regulatory context and predictors of perturbation response

**Conditional proposal.** Does context improve prediction beyond baseline target expression? Defer until the 001C reference work and either 003A or an eligible 003B route establish sufficiently replicated, compatible reference and perturbation states. Existing summaries do not pass. Verify species, tissue, stage, dose, assay, independence and access for REG-001, REF-005, REG-002 and COMP-001/002. Accessibility alone cannot identify binding.

Independent modelling teams could deliver a moderate held-out benchmark after bounded acquisition. Define response magnitude and mapping independently. Compare depth/abundance and target-expression baselines with a small frozen set of context features. Avoid coupling baseline and response via shared controls. Fit preprocessing within training folds, hold out whole units, genes or states and report performance differences with uncertainty. Stop at descriptive comparisons if sample size, overlap, leakage or mapping prevents identification. Predictive gain cannot establish mechanism.

## 005A — Developmental canalization and regulatory network dynamics

[Proposed](005a-canalization/README.md). Compare feedback, noise and simple rate models using prior theory and synthetic systems. Independent theoretical work can deliver stability maps and discriminating pulse or dose predictions. Stop mechanistic attribution where alternate models fit equally well or outcomes depend on numerical artifacts. No large data dependency.

## 006A — Quantifying phenotypic specificity

[Proposed](006a-phenotypic-specificity/README.md). Ask whether disease descriptions are distinguishable after matching research attention and generic features. Use licensed HPO-based resources if permitted. Deliver a bias audit and constrained null benchmark. Stop for uncertain terms, incomparable curation or missing independent profiles for a within-syndrome test. No individual inference.

## Reprioritization

Prefer resolving a design failure over acquiring a larger matrix. Revisit conditional concepts when an investigation supplies the missing comparison, and record the reason for promoting, retiring or narrowing a question. Independent challenges to any conclusion remain welcome.
