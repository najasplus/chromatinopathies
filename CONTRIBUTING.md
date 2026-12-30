# Contributing to the virtual lab

Choose a scientific question, a claim to challenge or a result to check. Several teams may investigate the same question. You can contribute without writing software or using AI. GitHub is the shared record. Keep durable work in English Markdown.

## Start here

1. Read the [programme](RESEARCH_PROGRAM.md), [roadmap](experiments/ROADMAP.md), [standards](RESEARCH_STANDARDS.md) and [public sharing concerns](READINESS.md). Choose a proposed challenge or an [open Issue](https://github.com/najasplus/chromatinopathies/issues). Some challenges are still drafts in Git. You can start with the linked brief alone.
2. Decide whether you will audit feasibility, reproduce an estimate, test a new hypothesis or challenge a method. Read the relevant protocol, amendments and provenance. Record prior exposure. For a planned blind comparison, follow the procedure below before reading competing results.
3. Fork or branch from current upstream main. Use a short name such as `plan/003d-reference`, `research/005a-switch` or `replication/001d-cohort`. Record your base SHA. An optional Issue comment can identify the scope and approach without reserving the question. Use the [issue templates](.github/ISSUE_TEMPLATE/) for new work. Propose a descriptive slug and coordinate a new ID with maintainers to avoid collisions.
4. Start with a protocol and metadata or theoretical assumptions. Freeze the plan in a separate commit before outcomes. Run only the eligible stages. Submit one coherent PR against main for the contribution, including a plan alone or a documented stop when appropriate. Keep commits scoped, for example `001D: freeze paired cardiac contrast` and `001D: report coverage failure`. Reference related Issues without closing other investigators' work.

**Example from a clone of the upstream repository** (use the upstream remote name in a fork)

```sh
git fetch origin main
git switch -c research/005a-switch origin/main
git rev-parse HEAD
```

## Ways to participate

| Starting point | Useful submission |
| --- | --- |
| Experimental or developmental biology | Review a cell identity or allele assumption. Show what independent observation could separate survival, lineage and timing. |
| Computational biology and bioinformatics | Reproduce an aggregate with an independent implementation, propose an alternative estimator or check whether a cohort can support replication. |
| Mathematics and physics | Compare dynamical models, identify confounded parameters or derive a prediction on which the models disagree. |
| Literature or scientific review | Locate a disputed claim, inspect primary evidence and document an alternative interpretation. Use the [review workflow](.agents/skills/literature-review/SKILL.md) for a synthesis. |
| Software engineering | Supply a minimal test, resource meter or portable replay that addresses a documented research failure. Show how outputs change or remain stable. |
| Independent investigations | Propose a new question, a counterexample or a negative result. Specify competing predictions, evidence and what would make the question unanswerable. |

Use Issues for bounded questions and PRs for evidence and review. Discussions were disabled at the programme review. If enabled later, use them for debate and summarize consequential decisions in Git. Keep private concerns out of public threads. Maintainers can tag reviewed, rights-cleared snapshots as releases with limitations and credit.

## Investigation package

Keep existing study paths and historical files. The 001 series lives under `experiments/001-developmental-expression/`. Later studies use `experiments/<lowercase-id>-<slug>/`. The shared README holds the question and links to implementations. Add your own subdirectory, for example `experiments/005a-canalization/investigations/team-name-switch/`. Choose a unique, public-safe slug. Never replace another investigator's results.

```text
investigations/<team-or-handle>-<approach>/
  README.md           scope, issue, base SHA, status, commands and credit
  protocol.md         frozen plan, decisions and amendment history
  config.*            sampling, thresholds, parameters and seeds
  provenance.md       sources, rights, hashes, resources and run history
  environment.*       pinned tools or lockfile
  src/  tests/        implementation and safe fixtures
  results/  figures/  permitted aggregates, gate log and diagnostics
  findings.md         effects, uncertainty, limitations and next evidence
```

Adapt to the method. A proof may use derivations and counterexamples, a screen may end at a coverage table. Explain omissions. Store only safe, necessary outputs. Use [dated reviews](literature/) and separate audit summaries for literature work. Update the shared index and [catalog](research/datasets/catalog.md) when a status or dataset fact changes, with links to the evidence.

## Comparing independent investigations

Agree on the target quantity, sign, eligibility, units, output schema, tolerances and comparison date before sharing predictions. Teams can independently freeze protocols and code in local Git, optionally post only a timestamped digest of a safe plan, then exchange frozen commits and signed-off summaries together. Public forks, Issues and PRs are visible. Keep interim work local if masking matters, including agent context. Never publish sensitive inputs or their identifying fingerprints. Record what each team saw and when, including shared code, AI prompts and prior reports. A digest alone cannot prove blinding.

After disclosure, compare inputs and exclusions first, then intermediate denominators, effect estimates, uncertainty and conclusions. Replay each implementation on a common permitted fixture. Publish a reconciliation table and preserve disagreements, including failures and unblinded follow-ups. Count shared datasets once when assessing biological support.

## Research PR and credit

Link the question, protocol freeze and any amendments. Summarize evidence labels, design, units, results or blocker, strongest alternative explanation, reproduction commands and outcomes, costs, privacy and rights checks. State what was skipped. Request human review of specific disputed choices. Preserve objections and subsequent corrections. Merge decisions and scientific assessments are separate.

List contributors using agreed names or handles and roles such as conceptualization, curation, analysis, software, validation, writing and review. Credit original data producers, prior work and independent replications. Disclose AI assistance, versions if known, affected steps and human verification. AI tools cannot take responsibility or be authors. Discuss any manuscript's roles, author order, accountability, consent and venue criteria with the humans involved as contributions evolve. Participation or merge guarantees no authorship.

## Starter prompt

```text
Read AGENTS.md, RESEARCH_PROGRAM.md, RESEARCH_STANDARDS.md and CONTRIBUTING.md.
Work on [ID] using [brief path or issue URL] from [base SHA]. Respect my
masking plan [scope]. Identify prior exposure, competing hypotheses, units,
access, costs and stop rules. Propose a discriminating test. Freeze a plan
before outcomes. Use a new investigation directory and only authorized inputs.
Record commands, uncertainty, failures, negative results and AI assistance.
Prepare a research PR for human review. Do not claim approval or merge.
```
