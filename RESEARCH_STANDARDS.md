# Research standards

These standards apply to new work. Read the study's protocol, dated amendments and findings together. Preserve the rules and limitations under which earlier work was done. Record departures prospectively where possible and never backdate a decision.

## Label the evidence

Use several labels when needed. State the scope, artifact version and evidence for each. A study may have an executed exploratory screen, a blocked primary test and a proposed extension.

| Label | Required basis |
| --- | --- |
| Proposed | A question or design is recorded. No execution implied. |
| Implemented | A method or code exists. Say which paths have been tested. |
| Executed | An actual run or assessment has logged inputs, outputs and failures. Specify stages. |
| Computationally reproduced | A separate replay or calculation agrees on named outputs within stated tolerances. Identify shared inputs, software and differences. |
| Exploratory | Hypothesis-generating work, including outcome-informed choices, selected examples and same-data extensions. |
| Independently validated | A specified claim survived a prespecified test on genuinely independent, appropriate evidence. Document independence, comparability, precision and scope. |
| Human-reviewed | An identified human assessed specified material at an exact revision. Record date, scope, disposition and unresolved objections. Review may reject a claim. |

Software tests establish only the behaviors tested. A merge records repository acceptance. Neither establishes biological validity. Different implementations, random seeds, model providers or agreeing AI agents using the same evidence do not supply independent biological replication.

## Before outcomes

Follow the [investigation lifecycle](CONTRIBUTING.md#investigation-lifecycle). For open exploration document decisions and exposure as they occur. Prospective status cannot be acquired retrospectively.

1. **Define the claim.** Specify population, mechanism or allele, comparison, endpoint, denominator, direction, time window, target quantity and minimum effect of interest. Give plausible biological and technical alternatives, observations that discriminate them and a result that would change your mind. Separate existing observations from interpretations, hypotheses and speculation.
2. **Audit feasibility.** Inventory metadata and prior exposure, including papers, public PRs and pilot results. Include agent context, retrieval and possible model pretraining exposure. Unknown training data cannot establish blinding. Identify independent units, exclusions, eligible strata, precision or power, attainable test resolution, licenses and the resource budget. Decide in advance what fails each gate and which narrower report remains valid.
3. **Freeze formal work.** Obtain separate methodological approval and merge the protocol PR before execution. Before target retrieval or outcome inspection, commit protocol, input manifest, sampling rules or selection hashes, configuration, hypotheses, test families, missingness rules, thresholds, alternatives and stopping rules. Record the SHA and time in the subsequent log. Document unavoidable exposure. A local freeze is traceability, not independent preregistration. For a confirmatory claim use suitable unseen evidence, a time-verifiable plan, adequate precision and a prespecified decision rule. Explain how selection and prior knowledge were contained.
4. **Amend transparently.** For material changes pause affected work until a separate amendment PR is reviewed, approved and merged. Record a dated version, reason, old and new decisions, affected analyses and what was visible when. Keep the original result or blocker. Label post hoc extensions exploratory and reserve fresh evidence to test them.

## Design and inference

- **Units first.** Trace specimen → biological unit → library → observation using documented keys. A donor, animal, litter, independent differentiation or pool may be the unit, depending on assignment and dependence. Verify nesting, repeated measures and shared controls. A label alone is insufficient. Pair within donors where appropriate, aggregate technical splits and resample or model at the independent level. Cells, reads, guides, features, model pairs and simulation draws do not multiply biological replication. Stop unit-level inference if provenance fails.
- **Check identifiability.** Tabulate overlap by genotype, age, region, sex, background, preparation, batch and study. Verify design rank and contrast estimability, including after exclusions. If fully aliased, report the observed comparison and withhold attribution. State and stress-test assumptions behind borrowing across groups. Integration or batch correction cannot create missing comparisons.
- **Respect measurement.** Verify count layers, full-library denominators, normalization, assay, stage definitions and label mapping. Keep composition separate from within-state expression. Fractions share denominators and cannot establish absolute loss. Compare broad and fine labels, unassigned cells, recovery, stress and cell cycle. Adjustment for a mediator or selection on a perturbed marker can change the question.
- **Report attrition.** Tabulate exclusions and effective sample size by arm at each step. Distinguish true zero, below detection, absent feature, untested, suppressed, unreported and failed retrieval. Describe plausible missingness mechanisms. Justify imputation, propagate uncertainty and compare complete-case or bounded scenarios. Never fill selected published lists with zeros.
- **Quantify uncertainty.** Report signed effects, units, denominators, intervals with assumptions and meaningful margins. Use clustered uncertainty or exchangeable blocked randomization when justified. Show sensitivity to influential units. For small or dependent panels give descriptive estimates when inference lacks resolution. Test differences directly. Nonsignificance establishes neither equivalence nor absence.
- **Control search.** Define primary and secondary families, including stages, genes and directions. Specify a valid multiplicity procedure and its assumptions, for example Holm for a small primary family. Report all eligible tests, exclusions and exploratory searches. Do not select only significant endpoints or rank sensitivity by numbers of hits.
- **Avoid leakage.** Split by independent units, related cohorts and shared controls before selecting features, learning labels, normalization parameters, backgrounds, axes or thresholds. Fit preprocessing and tuning inside training folds. Keep test evidence untouched. Check original study overlap across portals and publications. Avoid evaluating a marker on classes defined by that marker or predicting a contrast from its own noisy control.
- **Challenge models.** State assumptions, alternatives, parameter identifiability, fit diagnostics and failure regions. Check simple baselines, sham contrasts, known positive and negative simulations, sensitivity to plausible parameters, sampling, annotation and processing. Separate numerical error, parameter uncertainty and biological variation. Compare on held-out predictions. A good fit alone cannot identify a mechanism.
- **Validate proportionately.** Define what must transfer across samples, platforms, species and doses. Document which sources are independent. Distinguish replication, related evidence, disagreement, low precision and lack of comparable data. Preserve nulls, failed checks and contrary evidence. A justified stop is a scientific result about feasibility.

## Sources and reproducibility

Use appropriately licensed public processed biological resources only. Check access, permitted analysis, derivative redistribution and attribution separately for each source and layer. Record source URL, accession/DOI, release, retrieval UTC, file or range, bytes, checksum, cohort overlap, format, feature IDs, transformations, terms and changes. Pin software versions and respect software licenses too. Public access alone grants no blanket redistribution rights. See [readiness](READINESS.md) before sharing.

Follow the [resource contract](experiments/ROADMAP.md#shared-resource-limits). Supply the [investigation package](CONTRIBUTING.md#investigation-package), exact commands from a clean checkout, seeds, environment, CPU/memory/disk and transfer logs, tests of invalid inputs and expected outputs with tolerances. Document cache dependence, failures and how to reacquire lawfully. Rerun offline where possible. If results diverge, isolate version, input and algorithm differences before changing the interpretation. Prefer a synthetic fixture over exposing restricted material.

For literature claims check identifiers, versions, notices, authors, methods, actual figures or tables, denominators, contradictory evidence and overlapping samples. Cite at the assertion, record access tier and distinguish author interpretation from measured results. An abstract or metadata match cannot verify a figure. Follow the [literature-review instructions](.agents/skills/literature-review/SKILL.md) and [LEA procedure](lea/README.md) for reviews, including the correction loop, separate summary, snapshot fingerprint and independent human adjudication. Keep blocked or stale audits visible.

## Responsibility and release

Do not collect individual clinical or genetic records, infer identities or link rare cases. Keep identifiers, granular or recoverable small groups, credentials, source files, private reviews and restricted content out of Git, public discussion and external AI services. Check figures, file metadata, logs, diffs and commit identities. If risk is unclear, withhold the material and seek private human review. Respect consent, applicable ethics oversight and source terms. No clinical advice or individual prediction.

Disclose AI tool/model and version when known, tasks, material limitations and human checks. Treat generated claims, citations and code as unverified. Human authors own scientific decisions, permissions and corrections. Request independent human review of design, execution, interpretation and release safety, recording each scope separately. Never manufacture approval. A stable scientific release should identify its exact revision, evidence labels, reviewers, rights, limitations and any superseded material.
