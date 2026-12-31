# Contributing to the virtual lab

Choose a scientific question, a claim to challenge or a result to check. Several teams may investigate the same question. You can contribute without writing software or using AI. GitHub is the shared record. Keep durable work in English Markdown.

## Start here

1. Read the [programme](RESEARCH_PROGRAM.md), [roadmap](experiments/ROADMAP.md), [standards](RESEARCH_STANDARDS.md) and [public sharing concerns](READINESS.md). Choose a proposed challenge or an [open Issue](https://github.com/najasplus/chromatinopathies/issues). Some challenges are still drafts in Git. You can start with the linked brief alone.
2. Decide whether you will audit feasibility, reproduce an estimate, test a new hypothesis or challenge a method. Read the relevant protocol, amendments and provenance. Record prior exposure. For a planned blind comparison, follow the procedure below before reading competing results.
3. Fork or branch from current upstream main. Use a short name such as `plan/003d-reference`, `research/005a-switch` or `replication/001d-cohort`. Record your base SHA. An optional Issue comment can identify the scope and approach without reserving the question. Use the [issue templates](.github/ISSUE_TEMPLATE/) for new work. Propose a descriptive slug and coordinate a new ID with maintainers to avoid collisions.
4. Choose the [investigation lifecycle](#investigation-lifecycle) route. Use scoped commits and the [PR template](.github/pull_request_template.md). Reference related Issues without closing other investigators’ work.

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

## Investigation lifecycle

Use [scientific-investigation](.agents/skills/scientific-investigation/SKILL.md) to plan or execute and [scientific-review](.agents/skills/scientific-review/SKILL.md) to assess a submission. Both work as plain Markdown. The [standards](RESEARCH_STANDARDS.md) govern scientific claims. The states below describe workflow, per investigation and affected endpoint. They apply to new work. Retain historical evidence labels and unresolved gates on resumption.

### Choose the route

**Formal investigations**, including prospective replications, require separate protocol and results PRs against main. A plan alone is useful. A planning request authorizes no biological execution. Before approval, limit work to design, public metadata, literature, synthetic tests and disclosed feasibility exploration consistent with masking. Keep new target data and outcomes unseen. If screening itself tests the target, defer it too.

**Exploration** can start without protocol approval within authorized scope, source permissions, budgets and existing gates. Inspect eligible public data, follow surprises and propose hypotheses freely. Use one exploration PR with a dated question, prior and new exposure, search space, selection and discarded paths, sources, commands or derivation, evidence, uncertainty and limits. Include a run record for computations. For feasibility give coverage and stop evidence, for theory give assumptions and counterexamples, for literature follow [literature-review](.agents/skills/literature-review/SKILL.md) and its audit procedure. For past work reconstruct what is known, mark gaps and date the reconstruction. Submit directly for results review proportionate to the claim. Never reopen a blocked analysis by renaming it exploration. Changes to a formal design follow the amendment route. Pursue validation in a new formal investigation on suitable independent evidence.

### Reconstruct before acting

Use the investigation directory relative to the repository as its stable ID. For a standalone literature review use the dated document path. Read its history on upstream main, open and closed PRs, reviews and responses, run logs, audit stops and later corrections. Reconcile each endpoint against the original design plus **all** merged amendments in order. Record the evidence links, current state, unresolved objections and next permitted action in the handoff. A README status is a hint. Missing, stale or conflicting evidence blocks the dependent action. Obtain clarification or submit a stop report. Never infer approval from a merge alone.

**Review rule for every transition through review.** Require a separate methodological reviewer outside the investigation team and a [scoped decision](.agents/skills/scientific-review/references/review-template.md) on the final PR head. Require an APPROVE verdict with verifiable reviewer provenance or use the [single-maintainer procedure](#single-maintainer-review). In either case require a separate human maintainer decision on that head before merge, linking the review and disposition of blockers. Request independent human review and retain all study-specific human gates. Owner integration authority alone cannot satisfy independent adjudication. Keep sensitive records private.

- Preserve each verdict and append responses by finding ID with reasoning, changed paths and revision. REQUEST_CHANGES keeps the PR in review. Revise within scope and seek reassessment. Resolve every blocker with the reviewer. On **any** new head obtain renewed decisions, with full reassessment of material changes. Thread resolution alone closes nothing scientific.
- Record PR URL, review permalink, full reviewed head SHA, merge UTC and resulting main SHA in the next record. Compare reviewed paths including config and manifest to their integrated versions. Verify the integrated commit is an ancestor of the run base, e.g. `git merge-base --is-ancestor "$integrated" "$base"`. Squash and rebase can change SHAs. Verify the PR association and content as well. Stop on mismatch or intervening material changes.
- Use externally observable merge and review times alongside run logs and input receipts to check ordering. Disclose missing or inconsistent provenance and withhold prospective status if unsupported. Neither Git nor a timestamp proves absence of earlier exposure.

### Single-maintainer review

A sole maintainer who authored the PR can record an integration decision in a PR comment. This procedure requires no native GitHub approval. Any stricter branch protections still apply. Use the same procedure for protocol, amendment and results reviews, including exploratory results. Governance proposals remain separate from research PRs and cannot authorize their own adoption.

1. **Separate the work.** Start a fresh AI review session outside the investigation team. Give it the PR, base and full head SHA, applicable rules, masking limits and prior review record. Exclude investigator chat history, implementation duties and instructions to reach a particular verdict. Disclose shared context, earlier related work, conflicts and possible correlated model biases. A different provider is helpful but optional. A role switch within the investigator session or a fork inheriting its context is self-review.
2. **Preserve the review.** The reviewer applies [scientific-review](.agents/skills/scientific-review/SKILL.md) and supplies a structured, dated PR comment with its own reasoning, scope, limitations, findings and verdict. An authorized relay through the maintainer's account may post the unchanged public report with clear AI attribution. Identify the posting account and distinguish it from the reviewer. Keep private prompts and sensitive evidence out of GitHub. Until attested, a shared-account report is advisory.
3. **Decide in a separate comment.** The human maintainer personally posts the [decision record](.agents/skills/scientific-review/references/maintainer-decision.md) after checking the final review and all objections. Explain how you established a fresh context, no investigator participation as reviewer and faithful transmission. Record any involvement of your own. Link the review permalink, full head SHA and dispositions. Only an explicit MERGE decision with supported separation and a scoped APPROVE can advance. Agents must never author or post this human decision. A merge click, chat acknowledgment or account name alone is insufficient.
4. **Verify before acting.** Anyone resuming work must check both comments against the current PR, scope, head and objection history. Hold on missing, disputed, altered or withdrawn evidence, unresolved blockers or an advisory-only verdict. Append corrections and seek reassessment. Any new head requires renewed review and a new human decision. Preserve earlier comments. After human merge verify integration as above. Before formal execution obtain separate explicit human authorization identifying the integrated revision and eligible stages. Record that authorization separately from the merge decision.

Call this **maintainer-attested AI review**. It relies on the maintainer's testimony. GitHub cannot establish session separation or distinguish a human from an agent using the same account. Report that limitation. This procedure supplies methodological review only. It cannot confer independent human adjudication, release clearance or biological validation, or lift a study stop.

For an open PR with a pre-existing comment, apply this rule only after its adoption on main. Check the original report against every requirement. An unchanged head can retain a complete scoped verdict if only the posting identity needed attestation. If the reviewer limited the verdict itself, or scope or separation is unclear, obtain a linked reviewer clarification or fresh assessment. Never upgrade a recommendation by editing its text or backdate a decision.

### Formal transitions

| From | Permitted action and evidence needed to advance | To |
| --- | --- | --- |
| New question | Record scope, rivals, disproof, prior knowledge, feasibility and independence plan in a unique package. Stop if unsafe. | PROPOSED |
| PROPOSED | Open a design-only PR with [protocol](.agents/skills/scientific-investigation/references/protocol-template.md), manifest, sampling and config. Identify unknowns and hard stops. | PROTOCOL_UNDER_REVIEW |
| PROTOCOL_UNDER_REVIEW | Apply the review rule, then verify merge to main. Freeze the integrated design permanently. | PROTOCOL_APPROVED |
| PROTOCOL_APPROVED or AMENDMENT_APPROVED | Verify execution authority, applicable gates and ancestry. Branch from updated main, implement and test the approved version, start a dated [execution record](.agents/skills/scientific-investigation/references/execution-record-template.md). Stop before any ineligible stage. | EXECUTING |
| EXECUTING or approved design needing change | Pause affected work immediately. Preserve the stop and prior outputs. Submit a separate [amendment](.agents/skills/scientific-investigation/references/amendment-template.md) PR with versioned replacements and cumulative comparison. | AMENDMENT_UNDER_REVIEW |
| AMENDMENT_UNDER_REVIEW | Apply the review rule and verify merge. Recheck inherited gates before resuming. Approval of a change alone cannot clear a failed prerequisite. | AMENDMENT_APPROVED |
| EXECUTING or documented stop | Open a distinct results PR with exact design chain, implementation, records, diagnostics, failures, deviations and bounded findings. Leave design files untouched. | RESULTS_UNDER_REVIEW |
| RESULTS_UNDER_REVIEW | Apply the review rule to evidence and interpretation, then verify merge. Index the accepted record and retain all blockers. | ACCEPTED |

Record the decision for each amendment in its PR and carry its permalink forward. A material change can affect eligibility, inputs, computation, interpretation or reportability, including bug fixes and cumulative small relaxations. If in doubt, pause and amend, even during results review. Resume with a new run record and fresh results review. For harmless spelling or layout changes use a linked erratum without replacing frozen bytes. Preserve accepted packages, review history and failed attempts. Link corrections or successor studies in both directions via the index.

**Exceptions at any stage.** Record scope, date, reason, evidence and reopening criterion. BLOCKED follows a failed gate or blocked review. Return only to the last supported stage after documented resolution and required reassessment, or propose an amendment while the stop stands. INCOMPLETE marks interrupted work with a resume point and missing tasks. Reconstruct before continuing. Record REJECTED for explicit rejection, WITHDRAWN for author withdrawal and SUPERSEDED with a successor link. Close those versions and start a linked proposal for new work. Closing without explanation confers no decision. An accepted negative, incomplete or stop report leaves untested claims untested.

See the [walkthrough and retrospective cases](research/lifecycle-cases.md) and [enforcement limits](.github/rulesets/README.md).

## Investigation package

Keep existing study paths and historical files. The 001 series lives under `experiments/001-developmental-expression/`. Later studies use `experiments/<lowercase-id>-<slug>/`. The shared README holds the question and links to implementations. Add your own subdirectory, for example `experiments/005a-canalization/investigations/team-name-switch/`. Choose a unique, public-safe slug. Never replace another investigator's results.

```text
investigations/<team-or-handle>-<approach>/
  README.md           scope, issue, base SHA, status, commands and credit
  protocol.md         immutable approved design
  manifest.*          input inventory and selection rules
  amendments/A001.md  dated design change and versioned artifact links
  runs/R001.md        execution record including failures
  config.*            sampling, thresholds, parameters and seeds
  provenance.md       sources, rights, hashes, resources and run history
  environment.*       pinned tools or lockfile
  src/  tests/        implementation and safe fixtures
  results/  figures/  permitted aggregates, gate log and diagnostics
  findings.md         effects, uncertainty, limitations and next evidence
```

Adapt to the method. A proof may use derivations and counterexamples, a screen may end at a coverage table. Explain omissions. Store only safe, necessary outputs. Use [dated reviews](literature/) and separate audit summaries for literature work. Update the shared index and [catalog](research/datasets/catalog.md) when a status or dataset fact changes, with links to the evidence.

## Comparing independent investigations

Agree on the target quantity, sign, eligibility, units, output schema, tolerances and comparison date before sharing predictions. Teams can independently draft protocols and code in local Git, optionally post only a timestamped digest of a safe plan, then exchange frozen commits and signed-off summaries together. Public forks, Issues and PRs are visible. Keep interim work local if masking matters, including agent context. Never publish sensitive inputs or their identifying fingerprints. Record what each team saw and when, including shared code, AI prompts and prior reports. A digest alone cannot prove blinding.

For formal work, submit and merge reviewed designs before execution. If public review breaks masking, revise the masking plan or stop.

After disclosure, compare inputs and exclusions first, then intermediate denominators, effect estimates, uncertainty and conclusions. Replay each implementation on a common permitted fixture. Publish a reconciliation table and preserve disagreements, including failures and unblinded follow-ups. Agreement between agents with common prompts, training material or sources may reflect shared bias. Count shared datasets once when assessing biological support.

## Research PR and credit

Link the question, protocol freeze and any amendments. Summarize evidence labels, design, units, results or blocker, strongest alternative explanation, reproduction commands and outcomes, costs, privacy and rights checks. State what was skipped. Request human review of specific disputed choices. Preserve objections and subsequent corrections. Merge decisions and scientific assessments are separate.

List contributors using agreed names or handles and roles such as conceptualization, curation, analysis, software, validation, writing and review. Credit original data producers, prior work and independent replications. Disclose AI assistance, versions if known, affected steps and human verification. AI tools cannot take responsibility or be authors. Discuss any manuscript's roles, author order, accountability, consent and venue criteria with the humans involved as contributions evolve. Participation or merge guarantees no authorship.

## Starter prompt

```text
Read AGENTS.md, RESEARCH_PROGRAM.md, RESEARCH_STANDARDS.md and CONTRIBUTING.md.
Work on [ID] using [brief path or issue URL] from [base SHA]. Respect my
masking plan [scope]. Identify prior exposure, competing hypotheses, units,
access, costs and stop rules. Propose a discriminating test. Reconstruct the current state and gates.
For formal work submit a protocol PR and stop until reviewed, approved,
merged and separately authorized to execute. Use a new investigation directory and only authorized inputs.
Record commands, uncertainty, failures, negative results and AI assistance.
Prepare a research PR for human review. Do not claim approval or merge.
```
