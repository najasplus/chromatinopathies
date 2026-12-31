# Human maintainer decision

The human maintainer personally completes and posts a new PR comment after review. Agents must leave this template blank. Use [single-maintainer review](../../../../CONTRIBUTING.md#single-maintainer-review) for a shared account. Record only public-safe evidence.

```yaml
maintainer: <human name or handle and involvement in the work>
date_utc: <timestamp>
pr: <URL>
scope: <stage, investigation or governance change and exclusions>
reviewed_revision: <full final PR head SHA>
review: <permalink to scoped verdict and any clarification>
reviewer_separation: <how you verified a fresh session outside the team and faithful relay, or why unresolved>
blocker_dispositions: <each finding ID and reviewer closure link, unresolved items or none>
remaining_limits: <nonblocking objections, retained gates and provenance limits>
decision: MERGE | HOLD
reason: <your own rationale>
```

Choose HOLD if required evidence is absent or disputed. For an independently authenticated reviewer give the provenance link in place of a relay attestation. Recheck the head before merging. A changed head requires both decisions again. MERGE permits integration only. Execution requires separate authorization after integration checks.
