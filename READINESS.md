# Publication readiness · 13 December 2026

**Hold public release.** This candidate is ready for human review. The repository is private. No merge, history rewrite, credential change or visibility change was performed.

## Decisions before publication

1. **Owner privacy review.** The [founding memorandum](FOUNDING_RESEARCH_MEMORANDUM.md) preserves informal observations from patient communities in its motivation and ethics discussion. Consider whether the rare deletion and resemblance description could identify families by association. Confirm permission or choose a more general formulation. No community observations were used as experiment data.
2. **Output granularity.** In [001A](experiments/001-developmental-expression/data_sources.md), 12 of 76 strata have one nucleus and 21 have fewer than five. The 608 rows repeat each group across eight genes. Deterministic aliases and exact stage, tissue, cell type and library totals allow linkage. No direct donor names or alias key were found. Recommend publishing the tissue summaries and figure, retaining the detailed table privately pending an explicit decision. Removing a file from the tip alone leaves historical copies accessible.
3. **Identity and rights.** Review personal author and committer addresses in 0a42f7b and f3ad273 and malformed addresses in ac2b944 and d28e7e9. Confirm public attribution in LICENSE and GitHub account metadata. Decide whether historical exposure is acceptable before any release. History changes require separate authorization. Confirm rights to release the research reports and retain Census credit, changes and CC BY 4.0 notice with derivatives. MIT covers the software. The upstream [reuse statement](https://github.com/chanzuckerberg/cellxgene-census#reuse) distinguishes code from data. No new license was assigned.
4. **Scientific review.** Both [LEA gates](literature/AUDIT.md) are blocked. Resolve the priority queue before presenting these reviews as verified. If sharing working drafts, explicitly approve that status and keep the provenance and limitations visible.

## Checks performed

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

## Optional follow-up

Recover the [002 archive](experiments/002-chromatinopathy-bibliometrics/expanded-pilot-2026-12-13.md) bundle if available. The workspace, `git rev-list --objects --all` and connected Drive filename search yielded no original counts, scripts or exact queries. Neither analysis was reconstructed or rerun. Keep the report archival unless these materials and redistribution rights can be established. Local model triage could assist prioritization but cannot authorize publication.
