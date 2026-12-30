# Default-branch integration protection

[scientific-integrity-main.json](scientific-integrity-main.json) proposes the
single-maintainer policy for every PR targeting the default branch. Deployment
requires separate owner authorization and verification of the controls below.

[30901037-2026-12-30.json](30901037-2026-12-30.json) records the configuration
observed for [repository ruleset 30901037](https://github.com/najasplus/chromatinopathies/rules/30901037).
GitHub activated it on 30 December 2026 at 14:49:28 UTC. [PR #17](https://github.com/najasplus/chromatinopathies/pull/17)
opened at 14:52:42 UTC to version it. **Do not import a second copy.** Editing or
merging this file has no effect on GitHub settings.

## Existing protection and blocker

Following [the advisory review](https://github.com/najasplus/chromatinopathies/pull/17#issuecomment-8226195006),
we verified that the ruleset API and effective rules for main both showed one required approval,
stale approval dismissal and approval of the latest reviewable push by someone
other than its pusher. The PR author cannot self-approve. GitHub also requires
resolved review threads, prevents deletion and force pushes, and permits merge,
squash and rebase. No bypass actors are listed. Administrators can still edit
the ruleset.

The two fields omitted from the original snapshot are now explicit.
`required_reviewers: []` names no required reviewer or team.
`require_extra_approval_for_unattributed_changes: true` adds an approval for
unattributed Copilot PRs when the count is positive. It does not apply to
owner-authored #17 merely because an agent assisted.

The project has one human maintainer. A collaborator's write access does
not imply a commitment to maintain the repository or review PRs. No second
maintainer is expected to supply approvals. **Leave #17 blocked** while the
existing rule requires an unavailable approval. A top-level comment, another
AI session under the same login or a bot cannot substitute for human review.

## Proposed single-maintainer policy — pending owner decision

The proposal changes only these two parameters across all default-branch PRs.

| Parameter | Active | Proposed |
| --- | --- | --- |
| required_approving_review_count | 1 | 0 |
| require_last_push_approval | true | false |

Keep all other fields unchanged. At zero the extra Copilot approval has no
effect, stale dismissal only affects voluntary approvals and there may be no
threads to resolve. Anyone able to merge could integrate changes without a
review. Retain the current rules until the owner explicitly accepts this risk
and verifies **all** of the following controls. Reconsider one approval when
separate eligible reviewers are reliably available.

1. Reserve upstream merge and administration for the human owner. Isolate owner
   sessions and tokens from agents. Use local work or isolated forks with no
   upstream write rights. A separate write login generally still permits merges.
   Check every collaborator's effective merge rights, apps and tokens. Resolve
   any non-owner merge access before reducing the approval count. This PR used an owner-connected
   agent and does not demonstrate separation.
2. Require a durable human-authored decision before merging. Record the exact
   reviewed head SHA, link to the attributed AI review, disposition of each
   blocker, outstanding limitations and decision. Re-review every changed head.
   Keep sensitive evidence private. Retain the protocol freeze SHA and observable
   decision links separately from the final merge SHA because squash and rebase
   can change identities. Timestamps alone cannot establish prior knowledge.
3. Separately review and deploy required checks for review freshness, protocol
   and amendment status, evidence labels and applicable compliance. Bind each
   result to the exact candidate revision and a trusted issuer outside PR
   control. Reject self-asserted files, spoofed contexts and PR-modifiable
   self-passing workflows. Block on missing, stale, forged or wrong-revision
   evidence and unavailable services. Authenticate human decisions separately.
   No such checks exist in this snapshot. The decision process is procedural
   until enforced. Automation must never generate human approval.

## Scientific boundaries

A merge records repository acceptance. Owner authorization covers only the
specified action. Attribute AI advice even under the owner's login. Thread
resolution does not settle a scientific objection. Preserve identified
independent human adjudication for [LEA](../../lea/README.md), biological
units and any required design or interpretation review. Independent biological
replication requires independent evidence. Follow the [research standards](../../RESEARCH_STANDARDS.md)
and retain [003B's STOP](../../experiments/003b-mouse-perturbation/README.md)
regardless of merge or check status. Keep unmet gates blocked and label
permitted exploratory work accordingly.

The selector follows the current default branch. Check prior exposure,
prospective freezes, amendments, failed endpoints, privacy and release rights
before execution or publication as applicable. These rules cannot prevent local
runs or exposure through other branches, tags, forks, public PRs or releases.

## Reconciliation, changes and recovery

Before changes, after deployment and periodically, read the current default
branch, ruleset and effective rules with authorized credentials. From the
repository root, use Bash with GitHub CLI and jq. Compare against the dated
snapshot before the transition. After authorized deployment, set `expected` to
`.github/rulesets/scientific-integrity-main.json` instead.

```bash
expected=.github/rulesets/30901037-2026-12-30.json
repo=najasplus/chromatinopathies
branch=$(gh api "repos/$repo" --jq '.default_branch') &&
gh api "repos/$repo/rules/branches/$branch"
gh api "repos/$repo/rulesets/30901037" |
  jq -S 'del(.id,.node_id,.source,.source_type,.created_at,.updated_at,.current_user_can_bypass,._links)' |
  diff -u <(jq -S . "$expected") -
```

Investigate any errors, differences or additional overlapping protections.
Compare effective rules with the approved target, including separately managed
checks. Stop on unexplained drift. Never overwrite live changes automatically.

- In a disposable repository with representative identities, verify direct push,
  deletion, force push and unresolved-thread merges fail. Test the invalid check
  cases above, denial of agent merge/admin actions and a permitted human merge
  under the intended policy. Record failures and residual risks.
- Before any transition, obtain a separate explicit human owner decision outside
  the blocked PR. Privately record the actor, rationale, time, exact old and new
  configurations, test evidence and rollback plan. Only the owner may edit the
  existing ID. Read back both endpoints, compare with the authorized target,
  record results and reconcile Git. Never bypass protection to land a PR.
- For lockout or privacy incidents, pause integration and distribution, contain
  exposure privately and preserve restricted evidence. Seek GitHub Support if
  access is lost. Require separate owner authorization for recovery, including
  any history remediation. Restore the last authorized safe configuration,
  verify effective protection again and record the incident before resuming.
