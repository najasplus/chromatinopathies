# 003C · What survives a change of reference?

Formal design proposal, 31 December 2026 UTC. Stable ID
`experiments/003c-developmental-trajectories/investigations/methodological-reanalysis/`.
No matching Issue located. Branch `plan/003c-methodological-reanalysis` from fetched main
`80182534807b2fdf274f23b3570c8f10665a3122b988d7018d1aea077dff5c84`.
Use the PR events for current state. Opening this design for review grants no execution authority.

[Protocol](protocol.md) · [Configuration](config.json) · [Input manifest](manifest.md) · [Validation and traceability](validation.md) · [Lifecycle pilot](pilot.md)

The scientific target is the size of a common reference shift sufficient to undo apparent E14.5 concordance. A second target is how reliably the [lifecycle](../../../../CONTRIBUTING.md#investigation-lifecycle) separates a proposal, a decision and permission to run. No new outcomes, code, amendments or execution records belong in this submission.

## Reconstruction and exposure

[PR 15](https://github.com/najasplus/chromatinopathies/pull/15) merged 29 December 2026 at 23:40:22 UTC. Its description still requested review. No review submissions, inline comments or issue comments returned for that PR. The following are main history prefixes in order. The [PR commits](https://github.com/najasplus/chromatinopathies/pull/15/commits) have different identities, including the workbook freeze 0102bbf, sample plan b0c0c2f and comparative plan 6122bb8. Preserve both records.

| Main revisions | Last evidenced work and remaining limits |
|---|---|
| d9f37ba → ec62884 → 1a15515 → 4634b80 | [v0.2](../../protocol.md), [frozen scope](../../config.yaml), [source audit](../../provenance.md), [run](../../run.log) and [findings](../../findings.md). Article, schema and allocation known before workbook effects per authors. A and descriptive B executed exploratorily. 251 retained mappings do not certify animals. Published RG1 and selected DE/pathway rows cannot supply an independent developmental axis. [S4C unavailable and PERT-006 mismatch](../../literature-evidence.md). |
| 41b8f1b → d492aa7 | [Exploratory amendment](../../followup/plan.md) after pooled results. [Sample report](../../followup/README.md) and [log](../../followup/run.log) describe equal weighting changing Setd5 RG from +7.76 to +6.46 points and plate from −7.67 to −7.07. Indirect RG +7.41 assumes additive transport. [P4 deficit](../../results/source_reproduction.tsv) of 3,986 localized post hoc to a unique same-batch Kmt5b pair. Exclusion rationale and downstream use unknown. Quarantine remains. |
| d8e237a → 5dfcab1 | [Comparative plan](../../comparative/plan.md), [report](../../comparative/README.md), [design](../../comparative/design.tsv) and [run](../../comparative/run.log). All eleven including contextual models shared RG up and plate down. Four-label persistence highlighted Kdm6b and Hnrnpu, with mixed MGE and P14 adjustment reversals. [Alternative solver](../../comparative/independent.py) and [checks](../../comparative/check.py) report agreement on 418 means, 418 indirect and 294 direct estimates, 124 direct failures. Shared observation cache, separate authorship unverified. Computational check only. |
| f140c54 → ca5a85c → 8018253 | Programme and governance updates. [PR 18](https://github.com/najasplus/chromatinopathies/pull/18) merged 30 December at 23:51:17 UTC. Its [procedural assessment](https://github.com/najasplus/chromatinopathies/pull/18#issuecomment-8238430584) flags reviewer provenance, legacy resumption, partial WT reuse and masking. No scientific authorization. No later 003C amendment found through base. |

[Original gate log](../../results/gate_log.tsv) records shared Setd5/WT sample counts 0/0 at E14.5, 2/2 at P4 and 2/3 at P14. All fail three per arm. C–F remain closed including RNA acquisition, reference calibration, timing, programme and convergence inference. Sample percentages did not complete C2 annotation checks or E2 compositional modeling. No reopening here, even with an estimable indirect contrast. The unrelated 003B unit stop also stands.

The external AI METHOD_REVIEW.md (reported scope f140c54) and a direct response were unavailable in checked history, PR discussions and file search. [Lifecycle cases](../../../../research/lifecycle-cases.md) summarize concerns about prior inspection (F1/6), shared WT (F2), composition and missing tests (F3/11/13), deletion ranges (F4), replay (F5/8) and gate drift (F7). These are secondary accounts. No original reviewer numerical analysis verified. The PR 18 comment separately restates zero direct overlap, the three-sample rule and male WT exception. Preserve any later critique and log additional exposure before revision.

On the proposal date OpenAI Codex (GPT-6 family) inspected the user brief, these historical records, study code, tests, ledgers and reported numbers, including sex, deletion, comparator and genotype highlights. The earlier-like composition hypothesis and the shared-control objection both informed endpoint choice. Article knowledge via the repository, possible prior model training and other investigators' exposure cannot be bounded. No blinding or independent preregistration. Newly proposed tipping margins, denominator checks and paired synthetic counterexamples remain unrun. No independent biological holdout identified. Avoid new outcome queries through review. No literature synthesis or new source adjudication.

Credit Schwarz et al. for Mouseome and the 003C contributors for prior analyses. The requester supplied the question and constraints. Codex reconstructed history, drafted the design and checked documentation. Investigator involvement precludes independent review. Other conflicts unknown. Human scientific, rights and release checks pending.

## Planning checks from repository root

```sh
git fetch origin main
git log --oneline origin/main -- experiments/003c-developmental-trajectories
python3 -m unittest discover -s tests
python3 -m json.tool experiments/003c-developmental-trajectories/investigations/methodological-reanalysis/config.json >/dev/null
git diff --check origin/main...HEAD
(cd experiments/003c-developmental-trajectories/followup && OPENBLAS_NUM_THREADS=1 python3 -m unittest test_followup.Checks.test_confounded test_followup.Checks.test_bridge)
```

Linux CPU, CPython 3.12.14, NumPy 2.3.5, openpyxl 3.1.5. Only synthetic local cases selected. Full [study tests](../../tests/test_results.py), [follow-up suite](../../followup/test_followup.py) and comparative replay read caches or recompute historical outcomes. Do not use them as planning checks. See [pilot](pilot.md) for handoff.
