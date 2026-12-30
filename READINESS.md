# Public repository readiness

**Reassessment · 30 December 2026 UTC · AI-assisted, awaiting owner and scientific review.** GitHub reports a public repository with default branch main. The earlier private-candidate warning predates public access. Existing exposure does not settle permission, privacy or scientific review. Prioritize the following decisions now and before further redistribution or a stable release. No change of visibility, license or history is proposed in this PR.

## Privacy and attribution decisions

1. **Owner review of indirect identification.** The [founding memorandum](FOUNDING_RESEARCH_MEMORANDUM.md) includes informal community observations. A rare condition combined with contextual details and public author identity can identify families by association. These observations are motivation only. Review consent and necessity privately. Consider an explicitly documented generalization of the passage if appropriate. Avoid repeating it in public Issues.
2. **Granularity of public outputs.** The [001A source record](experiments/001-developmental-expression/data_sources.md) warns about deterministic aliases. Rechecking the tracked summary confirms 608 rows, 76 groups, 12 with a single nucleus and 21 with fewer than five. Exact stage, tissue, annotation and library totals can support linkage. A nucleus is not a donor, and removal of names does not ensure anonymity. Pause further redistribution of this detailed table pending owner review. Consider approved coarser summaries, suppression and a documented corrective change. Review later [001B distributions](experiments/001-developmental-expression/001b/README.md), [001C outputs](experiments/001-developmental-expression/001c/README.md), small strata, figures, ranges and logs together for possible reconstruction across files.
3. **Historical identity.** Personal and malformed author or committer addresses remain in main history, including the previously flagged 0a42f7b, f3ad273, ac2b944 and d28e7e9 and later commits. Confirm intended attribution in [LICENSE](LICENSE), account metadata and commits. Check author and committer settings before pushing, using a verified no-reply address where appropriate. Removing a current file cannot withdraw old commits, forks or cached copies. Decide privately whether remediation is needed. History changes require explicit authorization.
4. **Future submissions.** Keep linked records, caches, approvals and audit reports private. Inspect diffs, staged files, notebooks, images and metadata manually. The [003C replay](experiments/003c-developmental-trajectories/README.md) belongs outside Git. Its sibling cache was not covered by the original ignore rules when run in place. A narrow ignore rule now covers that path only. Ignore rules cannot protect tracked content. Repeat a redacted full-history and release-artifact scan before release. The earlier nine-commit scan below does not cover subsequent work.

## Rights still to check

- **Software and prose.** Retain the MIT software notice and attribution with associated software documentation. Do not infer a separate open license for the memorandum, research reports, literature syntheses, figures, data or third-party material. Confirm authorship, permission for contributions and AI-assisted provenance before wider reuse. Agree prospective research-text terms with rights holders separately.
- **Atlas derivatives.** Retain Cao and CZ CELLxGENE Census release and dataset credit, source links, modifications and [CC BY 4.0 notice](experiments/001-developmental-expression/data_sources.md). Check [001C source-specific terms](experiments/001-developmental-expression/001c/provenance.md) and [001E metadata limits](experiments/001-developmental-expression/001e/provenance.md). A portal metadata check cannot license an expression matrix.
- **Other sources.** Review rights per output, including [003A source tables](literature/003a-2026-12-20.sources.tsv), [003B](experiments/003b-mouse-perturbation/provenance.md), [003C](experiments/003c-developmental-trajectories/provenance.md) and [portal-derived summaries](experiments/003c-developmental-trajectories/followup/README.md). Article licenses can have third-party exceptions and do not automatically cover separate matrices. Confirm public derivative rights and attribution with data providers where unclear. Keep source workbooks, licensed texts and restricted annotations out of Git. The 002 archive lacks the original bundle and a basis for redistributing source counts.

## Evidence review queue

The [December audit](literature/AUDIT.md) and subsequent summaries record blocked gates. Identifier matching and computation checks cannot authorize scientific claims. No new LEA review was executed for this programme update. Comparison of review file SHA-256 values with recorded snapshots found the following.

| Record | Outstanding action |
| --- | --- |
| [Scoping review](literature/chromatinopathies-scoping-review-2026-12-12.md) | Recorded corrected input still matches. Resolve notices, nearby or missing citations, study overlap and mechanistic claims in the audit queue. |
| [SETD5 review](literature/setd5-literature-review-2026-12-12.md) | The recorded corrected hash matches 32f176e, before the Talaba update in 33c5e6b. Reaudit current text, check supplements, denominators and variant classes. |
| [003A assessment](literature/003a-2026-12-20.lea.md) and [prior art](literature/003a-prior-art-2026-12-20.lea.md) | Input hashes match. Address access failures, selected workbook comparisons and the unresolved Fig. 2c denominator. |
| [Oligodendrocytes](literature/oligodendrocytes-2026-12-17.lea.md) | Blocked offline audit with abstract-level retrieval. Check full texts and record the exact input hash on replay or fresh audit. |
| [Inhibitory neurons](literature/inhibitory-neurons-2026-12-27.lea.md) | The recorded final hash matches cdacb3c, before the prefix-level clarification in ae77b01. Reaudit current wording under the [003B stop](experiments/003b-mouse-perturbation/README.md). |
| [003C evidence](experiments/003c-developmental-trajectories/literature-evidence.md) | Supplementary Fig. S4C remains unverified. Keep the PERT-006 accession correction visible. Mouseome batch, litter and P4 exclusion questions remain open. |

Use the [review skill](.agents/skills/literature-review/SKILL.md) and [LEA human workflow](lea/README.md) for updated snapshots. Preserve earlier records, check original evidence and obtain independent human adjudication. Report evidence status separately from permission to publish.

## Scope of this reassessment

Reviewed merged main through 5dfcab1, repository metadata, study and audit records, tracked paths and commit identity patterns. Checked the 001A group-size disclosure, review file hashes and representative ignore rules. This was not a comprehensive new secret scan, ethics assessment, rights clearance or human adjudication. No original clinical records were sought.

---

## Historical checks · 13 December 2026

The following log describes the earlier release candidate. Its branch, network and test results apply only to that snapshot.

Git 2.56.1, CPython 3.12.14, pip 26.2.2, Linux. Cloned from GitHub after sandbox proxy failure. `git ls-remote --heads --tags origin` confirmed main at 6e54368, the research branch at 0a42f7b and no tags. Checked GitHub repository metadata, issue #2 and merged PR #1 including comments and PR review threads. No comments or review threads returned. No apparent additional credentials or patient records in those descriptions. No repository settings changed.

- Ran `/tmp/gitleaks git --log-opts="--all --full-history -m" --redact --no-banner .` using checksum-checked Gitleaks 8.24.2. All nine original commits scanned, exit 0, no findings. Inspected Git identities, messages, file inventory, CSV fields, SVG, research documents and source paths. Automated scanning cannot exclude all secrets or indirect identifiers.
- Checked relative Markdown destinations against the checkout and fetched 82 distinct original public links with Python urllib after removing expired sandbox links. 30 HTTP 200, 47 HTTP 203 (PubMed responses, insufficient for content verification), four 403 (CC BY, Cao and Zug DOI redirects, Taylor & Francis), one 503 (Europe PMC development docs, replaced with production URL checked at 200). Checked the added SETD5 link via LEA. Access errors leave destinations unconfirmed. Updated the Census fragment to match its Reuse heading.
- Ran `git check-ignore -v .env .env.local private-notes/x data/a .lea-cache/a lea-output/a`. All matched. Ignoring paths does not protect tracked files. Keep detailed audits, source snapshots and human records private.
- Before changes, `python3 -m unittest discover -s tests -v` passed 14 tests and `(cd experiments/001-developmental-expression && python3 -m unittest -v)` passed five. Ran the following setup from the working repository root. The sandboxed install with `--retries 0` found no distributions. The network-enabled install succeeded.

```bash
python3 -m venv --without-pip ../env
python3 -m pip --python ../env/bin/python install --only-binary=:all: numpy==2.2.6 h5py==3.14.0
git clone --no-local --branch release/issue-2 . ../clean
cd ../clean
../env/bin/python -m unittest discover -s tests
cd experiments/001-developmental-expression
export OPENBLAS_NUM_THREADS=1
py=../../../env/bin/python
$py -m unittest -v
$py coverage.py
git diff --exit-code -- results/detection.svg
```

All exited 0 at 32f176e. Sixteen LEA and five synthetic pilot tests passed. Reprocessing the committed CSV gave seven donor labels, coverage False and a byte-identical SVG. Summing rounded group detection counts confirmed 712 detections among 4,000 nuclei. No atlas download or independent biological replication. The [original run](experiments/001-developmental-expression/findings.md) documents acquisition and the failure to support matched tissue comparisons.

### Historical follow-up

Recover the [002 archive](experiments/002-chromatinopathy-bibliometrics/expanded-pilot-2026-12-13.md) bundle if available. The workspace, `git rev-list --objects --all` and connected Drive filename search yielded no original counts, scripts or exact queries. Neither analysis was reconstructed or rerun. Keep the report archival unless these materials and redistribution rights can be established. Local model triage could assist prioritization but cannot authorize publication.
