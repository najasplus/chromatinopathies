# Research programme

**Why might perturbations of broadly acting chromatin and transcriptional regulators produce relatively specific, reproducible developmental phenotypes rather than nonspecific disorganization?** How much specificity travels with the molecular function of the affected gene, and how much emerges from the architecture of the developing system?

The [founding memorandum](FOUNDING_RESEARCH_MEMORANDUM.md) poses the question. We also need to test its premise. Repeated features in a clinically selected series may be common across developmental disorders. Conversely, convergence in one cell class can coexist with distinguishable outcomes elsewhere.

SETD5 offers a way in. The [working clinical and molecular review](literature/setd5-literature-review-2026-12-12.md) describes variable outcomes associated with loss of function, overlapping deletion presentations and conflicting accounts of intrinsic catalytic activity. Keep direct activity, complex-mediated effects and downstream changes separate. Compare isolated dosage loss with other *specified* alleles and perturbations, then extend to other chromatin regulators and comparable developmental disorders outside that group. The [evidence audit](literature/AUDIT.md) is incomplete.

## What would distinguish the explanations?

Cross **different perturbations in the same context** with **the same perturbation in different contexts**. Hold dose, developmental window, assay and control design comparable where possible. If gene-specific targets dominate, signed responses should transfer across states for the same perturbation better than across unrelated perturbations within a state. If common developmental constraints dominate, responses may instead group by lineage or transition even across molecular classes. A gene-by-context interaction could reverse both rankings. Similarity induced by shared controls or measurement limits supports neither explanation.

With a sufficiently crossed, replicated panel, compare held-out prediction from molecular features alone, developmental context alone and both with interactions. Hold out entire genes or states to match the claim. Report incremental performance and uncertainty in each direction. If gene and context are inseparable by design, a percentage attribution is unidentified. Even good predictive separation within a panel cannot establish causal shares of human syndrome specificity.

The five directions below are working hypotheses open to revision and extension. Observations refer to the linked records, mostly exploratory. Each direction can yield a standalone contribution. See the [roadmap](experiments/ROADMAP.md) for feasibility and current status.

## 1. Developmental expression and dosage sensitivity

**Question.** Does normal expression localize where dosage matters? Is any enrichment unusual for a regulator of similar abundance?

**Observations.** [001B](experiments/001-developmental-expression/001b/findings.md) found broad but depth-sensitive detection in supported populations. [001C](experiments/001-developmental-expression/001c/findings.md) found higher SETD5 counts per million in precursor than broad neural labels in a small window. [001E](experiments/001-developmental-expression/001e/findings.md) could not test selectivity. An interpretation consistent with these observations is differential RNA capture or cell mixture.

**Competing tests.** A localization hypothesis predicts reproducible paired contrasts in independent donors, unusual relative to independently abundance-, length- and detection-matched genes. Generic transcriptional demand predicts comparable contrasts for matched genes. Test [001D](experiments/001-developmental-expression/001d/README.md) outside brain and stratify neural studies by stage, region and assay. A third hypothesis, dependence despite ordinary abundance, predicts weak expression rankings yet large perturbation effects. Only direction 2 can supply those outcomes for direction 4.

**Standalone contribution.** A donor coverage and replication study reporting where enrichment survives depth controls, including informative failures to reproduce it. Keep dosage sensitivity unassigned until perturbation data exist.

## 2. Cellular responses to genetic perturbation

**Question.** Which changes follow the gene, which follow the cell state and which reflect differential recovery?

**Observations.** In [003A](literature/003a-prior-art-2026-12-20.md), published response correlations grouped by neural state. Control reuse and gene selection can contribute. [003B](experiments/003b-mouse-perturbation/README.md) cannot identify independent animals. No validated SETD5-specific signature follows.

**Competing tests.** A direct shared target programme predicts reproducible signed residuals for SETD5 across independent lines after accounting for peer responses. Context dependence predicts better agreement among different targets in a matched state. Generic stress predicts similarity even in unrelated controls and attenuation in low-stress strata. Compare full effect vectors with uncertainty and independent control splits. Test perturbation-by-state contrasts directly. Report both recovered fractions and within-state responses, including ambiguous labels. Compare mosaic and defined-dose systems separately in [003E](experiments/003e-human-neural-perturbation/README.md).

**Standalone contribution.** A cross-model comparability map and benchmark of response specificity. Pass calibrated response estimates to directions 3 and 4, and only independently supported similarities to direction 5.

## 3. Developmental trajectories, heterochrony and cell fate

**Question.** Is progression through a common programme delayed, accelerated or desynchronized? Are cells entering alternative states or being differentially sampled?

**Observations.** [003C](experiments/003c-developmental-trajectories/followup/README.md) found a larger recovered radial-glia share and smaller cortical-plate share at E14.5. Genotype and multiplex are confounded. [Other models](experiments/003c-developmental-trajectories/comparative/README.md) share these directions. Earlier-like composition is one interpretation.

**Competing tests.** A coherent shift predicts concordant earlier- or later-like expression across independently calibrated modules, with small residuals relative to simulated pure shifts. Divergence predicts persistent off-reference programmes even after alignment. Selection predicts changed proportions with little within-state shift, or dependence on recovery and proliferation. Test these in [003D](experiments/003d-heterochrony/README.md) using independent chronological references, balanced perturbation series and alternative annotations. Time-resolved observations, lineage tracing or independent functional measurements would distinguish rate, fate and survival more directly. A static score cannot.

**Standalone contribution.** A calibrated comparison of what trajectory models can distinguish, including a demonstration of non-identifiability. Use direction 2 for state definitions and direction 4 for discriminating time-course predictions.

## 4. Regulatory architecture, robustness and canalization

**Question.** Can different molecular changes destabilize the same developmental decision? Here canalization means maintenance or recovery of an outcome despite perturbation.

**Evidence boundary.** Expression rankings and static compositions measure neither stability nor recovery. The [theory challenge](experiments/005a-canalization/README.md) starts from published bistability hypotheses. No lab result establishes attractors or a specific SETD5 feedback edge.

**Competing tests.** A change in feedback may produce history dependence, slow recovery and sharp dose thresholds near a transition. A uniform change of rate should preserve eventual fates given sufficient time and otherwise identical inputs. Noise or selective loss may broaden distributions without changing deterministic stability. Compare minimal models under matched baselines and held-out pulse schedules. Seek parameter regions where their predictions disagree. In 004A, test whether independent baseline accessibility or regulatory programmes improve out-of-sample prediction over expression and technical covariates, conditional on directions 1–3 supplying compatible observations.

**Standalone contribution.** A reproducible model comparison and an experimental design that could falsify it, or bounds on indistinguishable mechanisms. A separate predictive benchmark requires real replication.

## 5. Quantitative phenotypic specificity and convergence

**Question.** What, if anything, distinguishes a syndrome beyond general neurodevelopmental features and how consistently it is described?

**Evidence boundary.** The [clinical synthesis](literature/setd5-literature-review-2026-12-12.md) motivates comparisons but leaves ascertainment, variable expression and variant mix open. [002](experiments/002-chromatinopathy-bibliometrics/expanded-pilot-2026-12-13.md) cannot supply a reproducible measure of research attention.

**Competing tests.** Recurrent syndrome-level structure predicts greater agreement across independent descriptions of the same disorder than across matched disorders, even after removing generic terms. Annotation intensity predicts attenuation after matching source, age of evidence, term depth and count. Convergence predicts some *different* disorders remain unusually similar. In [006A](experiments/006a-phenotypic-specificity/README.md), compare licensed disease descriptions against constrained nulls and separate multigene deletions. Individual variation requires a different design. Only later compare independent molecular or developmental distances from directions 2–4 with phenotype distances on held-out disorders.

**Standalone contribution.** A bias analysis of disease-level distinguishability with explicit limits on what can be learned from aggregate curation.

## When to revise the programme

If specificity disappears under defensible controls, study what explains shared outcomes and what the measurement process obscures. If effects recur only for one allele or assay, narrow the claim. If incompatible predictions fit equally well, identify the smallest new observation that could separate them. A common dynamical origin for recognizable syndromes remains speculation. A useful explanation must outperform simpler alternatives on evidence it did not help select.
