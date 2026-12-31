# Exercising the investigation lifecycle

## Synthetic walkthrough

This is a rehearsal of the [transition rules](../CONTRIBUTING.md#formal-transitions). It records no actual decisions.

1. Propose a comparison of two estimators on generated tables. Open a protocol PR specifying the error metric, paired seeds, margin, test family, held-out scenarios and failure policy.
2. A reviewer should request changes if tuning and evaluation reuse seeds. Preserve the objection, split the seeds and link the revision in the response.
3. Wait for a separate review of that exact head, human integration decision and merge. Record the event links and integrated design SHA. Verify ancestry and execution authority.
4. Suppose a run exposes undefined errors for empty groups. Stop the affected endpoint. Keep the failed fixture, log and original rule.
5. Propose A001 in a new PR to report failure frequency and conditional error separately. Disclose the observed failures. Conditioning changes the estimand and can favor the estimator that fails most often. Mark the new comparison exploratory.
6. Have the reviewer compare against the original gate and check the new denominator. Only after approval and merge, verify the chain and log a fresh run. Preserve the blocked original comparison.
7. Submit a results PR linking both decisions and attempts. Ask a separate reviewer to recalculate denominators and challenge selective reporting. Resolve objections and renew review on the final head. Human integration and merge accept the scoped report. A fresh prespecified test would still be needed for validation.

## Retrospective challenges

The external AI methodological review (METHOD_REVIEW.md, scope f140c54) motivated these cases. Finding numbers refer to that critique. Evidence below comes from public study records through ca5a85c. These are prospective uses of old examples, without reruns or retrospective certification. The last column describes possible checks unless marked existing. Reviewers must decide adequacy.

| Failure and transition | Expected scientific response | Required evidence | Enforcement limit |
| --- | --- | --- | --- |
| [003B unit audit](../experiments/003b-mouse-perturbation/results/sample_audit.tsv), approved → executing | Four candidate mappings and zero documented animal links. Block fetal inference. Library counts cannot establish independence. | [v0.4](../experiments/003b-mouse-perturbation/protocol.md) requires exact prefix–GSM–fetus bijection, four distinct verified fetuses, independent verification, human approval and fresh passing audit. | Existing normalized path rejects a failed audit. Source truth and identity require external verification. |
| [003C design](../experiments/003c-developmental-trajectories/comparative/design.tsv), protocol and results review (F2) | E14 Setd5 and WT have zero shared multiplexes. Eleven comparisons reuse WT. Even independent mutant means inherit covariance equal to the variance of a common subtracted WT mean under independent arms. Demand a comparator sensitivity analysis where identifiable. Neither a WT artifact nor eleven independent responses follows from concordance. | Unit-by-batch table, control reuse map, rank check and explicit assumptions for indirect fits | Test overlap mechanically. Review exchangeability before permutation and withhold direct attribution. |
| [003C protocol C2 and E2](../experiments/003c-developmental-trajectories/protocol.md), execution → results (F3, F11, F13) | Percentage points alone cannot demonstrate compositional modeling or annotation robustness. Locate a balance or model where coverage permits and label sensitivities, or document unmet conditions. Do not equate an unreached stage with a failed implementation. | Requirement-to-code map, skip reasons, known-effect, null and leakage tests | Flag unmapped rows. Inspect actual coverage, denominator choice and calibration. |
| [003B v0.2–v0.4](../experiments/003b-mouse-perturbation/provenance.md) and [003C batch gate](../experiments/003c-developmental-trajectories/config.yaml), amendment → resumption (F7) | Presuming prefixes relaxed a stop. The later correction supersedes that exception. An exploratory additive bridge cannot satisfy the original direct-overlap gate for projection. | Cumulative gate diff and retained stop with new evidence for any reopening | Protect old files and require separate decisions. Semantic relaxation can still escape a file check. |
| [003C deletion ranges](../experiments/003c-developmental-trajectories/followup/README.md), results → acceptance (F4) | Deletion stability gives no interval coverage. Require justified unit-level uncertainty or explain why dependence or missing litter keys limit the claim to description. | Effect, margin, interval assumptions or explicit precision limit | Flag missing dispositions. Review whether resampling units are valid. |
| [003C alternative calculation](../experiments/003c-developmental-trajectories/comparative/independent.py), results → acceptance (F5) | A different solver on the same cache checks arithmetic. Verify who implemented it and reject biological validation claims. | Comparison tolerances, authorship, code and cohort overlap | Compare input fingerprints where safe. Distinct hashes cannot prove independence. |
| [003C follow-up plan](../experiments/003c-developmental-trajectories/followup/plan.md), proposal → amendment (F1, F6) | Pooled outcomes were known before sample-level work. Retain the exploratory label. Check model exposure too. Short commit gaps alone establish no misconduct. | Exposure chronology, PR events and run receipts | Reject missing or late approvals for prospective work. Unobserved access remains possible. |
| [003B approval fields](../experiments/003b-mouse-perturbation/src/audit.py), approval → execution (F12) | A writable name and boolean cannot authenticate a person. Hold without evidence tied to the exact crosswalk. | Private adjudication and authenticated decision bound to the evidence digest | Existing structural checks cannot prove authorship. A trusted separate signer can bind identity and scope. |
| [003C replay](../experiments/003c-developmental-trajectories/provenance.md), results review (F8) | Hashes cannot restore unavailable inputs. Verify lawful reacquisition or mark replay unverified. | Input manifest, cache dependencies and permitted fixture | Check hashes when available. Redistribution needs rights review. |
| [001B selected examples](../experiments/001-developmental-expression/001b/findings.md), replication design (F9–10) | Challenge depth sensitivity and optimistic power from a selected contrast. Require a meaningful margin independent of the observed extreme. | Full search family, depth diagnostics and replication precision plan | Count reported comparisons. Review selection bias. |
| [Literature audits](../literature/AUDIT.md), synthesis review (F14) | Identifier resolution leaves claim support and human review open. | Exact snapshot, citation gaps and human disposition | Existing LEA gate can flag missing records. Authenticate separately. |

## Negative rehearsal

Try advancing a protocol directly to acceptance, starting from an unreviewed merge, using a review from a previous head, editing frozen config in a results PR or replacing a failed audit with an author declaration. In order, require separate results review, hold execution, renew review, restore the baseline and propose an amendment, or retain the stop. These are manual rejection cases. The documentation tests cannot prevent any of these actions.

## Single-maintainer rehearsal

Synthetic cases for the [review procedure](../CONTRIBUTING.md#single-maintainer-review). Assume all unrelated prerequisites hold. These examples confer no decisions.

| Evidence | Expected action |
|---|---|
| A separate AI reviewer issues a scoped APPROVE on head A. The author account relays it. No human comment exists. | Hold for human attestation and decision. |
| The maintainer personally documents how they started a fresh reviewer session, checked its unaltered report and resolved all blockers, then records MERGE on A. | Human integration may proceed on A under applicable branch rules. Verify the integrated design and obtain separate execution authority before a formal run. |
| Same chat switches roles or an agent fills in the human comment. | Hold. Obtain genuine separation and a personal decision. |
| Reviewer requests changes and the maintainer resolves the GitHub thread. | Hold for reviewer disposition and an approving reassessment. |
| A typo fix moves A to B after both comments. | Renew both decisions on B. |
| An older comment includes APPROVE but calls the recommendation advisory only. | Preserve it. Obtain reviewer clarification of scope or a fresh assessment before relying on it. |
| Review and integration pass but a study requires independent human unit adjudication. | Keep that endpoint blocked until its own evidence passes. |
