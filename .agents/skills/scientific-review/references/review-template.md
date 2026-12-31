# Review of <investigation path and PR>

Post a new attributed review for each round. Replace alternatives with one value. This Markdown prompt supplies no authentication.

```yaml
verdict: APPROVE | REQUEST_CHANGES | BLOCKED
review_type: protocol | amendment | results
reviewed_revision: <full PR head SHA>
base_revision: <full base SHA>
reviewer_identity: <reviewer role or handle and provenance link if available>
posting_account: <GitHub login and whether relayed>
provenance: <independently verified, pending maintainer attestation, or unverified>
separation: <fresh context, materials supplied, investigation roles and conflicts>
reviewer_type: human | agent
model: <provider and version if known, unknown or inapplicable>
prior_exposure: <involvement, conflicts, shared context and outcomes seen>
scope: <paths, claim IDs, applicable revisions and exclusions>
date_utc: <timestamp>
```

For [single-maintainer review](../../../../CONTRIBUTING.md#single-maintainer-review), distinguish your methodological verdict from its eligibility pending human attestation. State any advisory-only restriction explicitly. Leave the [separate decision](maintainer-decision.md) to the human.

State the strongest supported claim, rival explanation, primary evidence inspected, independent calculation and limits. Include prior review links and what changed.

| Finding ID and severity | Exact evidence location | Scientific consequence and plausible magnitude | Required correction or recommendation | Residual uncertainty and closure test |
| --- | --- | --- | --- | --- |
| <ID, blocking or nonblocking> | <source> | <impact> | <action> | <test> |

Justify APPROVE for the scoped record only if no blocker remains for its acceptance. Use REQUEST_CHANGES for remediable defects and BLOCKED when necessary evidence, authority or access is unavailable. Identify remaining endpoint stops even on approval. Append author responses and reviewer dispositions by finding ID and revision. Keep private adjudication outside Git and link only safe evidence.
