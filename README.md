# Chromatinopathy Virtual Lab

Why do changes in broadly acting chromatin and transcriptional regulators sometimes produce recognizable patterns of developmental differences? How much of that specificity comes from the affected gene, and how much from the way developing cells make decisions?

We also ask **how reproducible those patterns actually are**. Shared developmental features, clinical ascertainment and differences in research attention can make syndromes appear more or less distinct.

**SETD5** is our starting point. The [working evidence review](literature/setd5-literature-review-2026-12-12.md) describes variable outcomes associated with losing one functional copy and open questions about molecular function. Isolated variants and deletions involving several genes need separate interpretation. Comparing SETD5 with other chromatin regulators and other developmental disorders lets us test which responses recur across different molecular perturbations.

## Join an investigation

This is a human-led, AI-assisted collaboration. Scientists, independent researchers, engineers and theorists can contribute a design, challenge an assumption, reproduce a calculation or submit a negative result. Different teams can pursue the same question.

| Choose a proposed challenge | Where to start |
| --- | --- |
| [003D · Developmental heterochrony](experiments/003d-heterochrony/README.md) | Can an independent mouse reference distinguish maturity from composition and batch? |
| [006A · Phenotypic specificity](experiments/006a-phenotypic-specificity/README.md) | Test whether disease descriptions remain distinct after accounting for annotation biases. |
| [005A · Developmental canalization](experiments/005a-canalization/README.md) | Compare simple models of timing and fate with synthetic inputs on a laptop. |
| [001D · Cardiac expression replication](experiments/001-developmental-expression/001d/README.md) | Check whether independent fetal hearts support one paired comparison. |
| [003E · Human neural perturbation](experiments/003e-human-neural-perturbation/README.md) | Audit which human organoid and cell models can be compared with mouse observations. |

Start from a brief above or an [open Issue](https://github.com/najasplus/chromatinopathies/issues). Read the [roadmap](experiments/ROADMAP.md), [contributor guide](CONTRIBUTING.md) and [research standards](RESEARCH_STANDARDS.md). Work in your own branch or fork and follow the [formal or exploratory route](CONTRIBUTING.md#investigation-lifecycle). With Codex, Claude Code, a local model or another assistant, give it [AGENTS.md](AGENTS.md), the brief and the [starter prompt](CONTRIBUTING.md#starter-prompt). Humans remain responsible for evidence and interpretation.

## What the lab has measured

These are exploratory analyses and feasibility checks. A successful replay or merged PR does not validate a biological mechanism.

| Record | Observation and limit |
| --- | --- |
| [001A](experiments/001-developmental-expression/findings.md) and [001B](experiments/001-developmental-expression/001b/findings.md) | The pilot failed matched donor coverage. In the follow-up, only 32 of 525 populations passed the exact-week gate. SETD5 detection depended on depth. The heart contrast was selected after inspection. |
| [001C](experiments/001-developmental-expression/001c/findings.md), [brain pilot](experiments/001-developmental-expression/brain-pilot/followup.md) and [001E](experiments/001-developmental-expression/001e/findings.md) | Higher SETD5 RNA abundance in some oligodendrocyte-lineage labels motivated replication. Three candidate cohorts lacked paired coverage. Specific enrichment, maturation and dosage sensitivity remain open. |
| [002 · Research attention](experiments/002-chromatinopathy-bibliometrics/expanded-pilot-2026-12-13.md) | Archived report. Original counts, queries and code are missing. |
| [003A · Human neural responses](literature/003a-prior-art-2026-12-20.md) | Published correlations grouped by cellular state. Shared controls and selected gene lists limit claims of convergence. |
| [003B · Mouse perturbation](experiments/003b-mouse-perturbation/README.md) | **Blocked.** Matrix prefixes cannot be reliably mapped to individual fetuses. Historical calculations cannot establish inhibitory vulnerability. |
| [003C · Mouseome](experiments/003c-developmental-trajectories/comparative/README.md) | At embryonic day 14.5, all eleven models had larger mean radial-glia and smaller cortical-plate shares than controls. Setd5 and wild type shared no multiplex at this age. The comparison cannot separate genotype from batch or establish developmental delay. |

## Explore the scientific record

The [research programme](RESEARCH_PROGRAM.md) connects developmental expression and dosage, cellular responses, trajectories and fate, regulatory robustness, and quantitative phenotype comparison. The [founding memorandum](FOUNDING_RESEARCH_MEMORANDUM.md) records the original hypotheses. Use the [dataset catalog](research/datasets/catalog.md) for candidate sources and each study's own records for actual use.

The [scoping review](literature/chromatinopathies-scoping-review-2026-12-12.md) and other [literature syntheses](literature/) are working documents. The [Literature Evidence Auditor](lea/README.md) helps trace sources. Independent human review is outstanding. See the [audit record](literature/AUDIT.md) and [public repository readiness](READINESS.md) before relying on or redistributing material.

The [MIT license](LICENSE) covers software and associated software documentation. Retain applicable [Census attribution and terms](experiments/001-developmental-expression/data_sources.md) and study-specific notices. No additional license for research prose or third-party material is granted here.
