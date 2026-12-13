# Experiment 001 — Developmental expression landscape of chromatinopathy genes

Status: 001A completed. Coverage insufficient for 001B. See [findings and reproduction commands](findings.md) and [source record](data_sources.md).
Date: 2026-12-13
Scope: cloud-only feasibility and small exploratory pilot.

## Scientific rationale

See [Founding Research Memorandum](../../FOUNDING_RESEARCH_MEMORANDUM.md), especially H1 (Selective Developmental Vulnerability). Test the prerequisite assumption that SETD5 and other chromatinopathy-associated genes are broadly expressed during human development. Normal expression is not a direct measure of dosage sensitivity, mutant response, protein activity, or phenotypic severity. This experiment cannot distinguish developmental vulnerability mechanisms by itself.

Primary question: How heterogeneous are the expression abundance and detection of SETD5 across annotated human fetal tissues and cell types, compared with other chromatinopathy genes and suitable expression-matched controls?

Candidate gene panel (provisional): SETD5, CHD8, ARID1B, KMT2D, KDM6A, EHMT1, NSD1, CREBBP. Resolve gene symbols to stable identifiers. Record missing genes, not as zero expression.

## Candidate sources

- Cao et al., A human cell atlas of fetal gene expression (2020): https://doi.org/10.1126/science.aba7721 ; GEO https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE156793
- CELLxGENE Census: https://chanzuckerberg.github.io/cellxgene-census/

These are candidate sources, not verified usable inputs. Check the paper, accession, dataset identifiers, availability in a pinned Census release, licensing, data modality and metadata before analysis. If the atlas is unavailable, document the blocker and propose an equivalent public fetal dataset; do not silently substitute it.

## Prespecified milestones

### 001A — Technical feasibility
Use a fixed seed (001) and sample round-robin across donor × tissue × cell type × age strata within one assay and suspension type. Restrict to primary, normal fetal observations. Record exclusions and repeated donors. Require complete donor, tissue, cell type, developmental age, assay and positive full-library counts for retained cells. For progression require verified SETD5 coverage and at least two tissues with a shared age band and cell type, each with ≥3 independent donors contributing ≥30 cells each in that stratum. These are provisional feasibility thresholds, not a power calculation. Report failures even if aggregation succeeds.

### 001B — Expression landscape
For a larger representative sample, compare like cell types within overlapping age bands and assays. Report age coverage and depth by donor. Do not separate tissue and age effects where confounded. Define breadth as the proportion of eligible tissue strata with median donor detection ≥10% (repeat at 5% and 20%). Report numerator and denominator. For ≥2 tissues report specificity tau = sum(1 − x/max(x))/(n − 1) using median donor pseudobulk CPM per tissue, undefined if all zero. Weight donors equally. Avoid population conclusions from 001A.

### 001C — Comparative analysis
In an independent, assay- and stage-matched reference, exclude panel genes and select up to ten protein-coding controls per target within 0.25 log2(CPM+1), five percentage points of detection and 20% of transcript length. Rank by scaled Euclidean distance with stable ID tie-breaks. Defer if fewer than five matches or reference metadata are insufficient. Compare breadth and tau descriptively.

Uniform expression motivates testing differential sensitivity. Tissue enrichment motivates replication in matched populations. Stage restriction motivates a timing study. Weak detection requires depth and assay checks and independent validation before interpreting absence. None establishes a dosage mechanism.

## Cloud task for Codex

Work on a new branch or the provided research branch, preserve existing repository conventions and the Literature Evidence Auditor. Use only public, appropriately licensed processed biological data; do not access or transfer individual clinical/genetic records. No GPU or local workstation. Do not merge to main.

1. Inspect the repository and cloud network/runtime constraints. Record Python version, CPU/RAM, disk limits and available network access. Use an isolated, reproducible environment; pin dependencies. Do not modify the existing auditor's dependencies or tests unnecessarily.
2. Verify public data access and candidate atlas metadata before downloading expression data. Prefer targeted remote queries via CELLxGENE Census. Confirm source dataset IDs, primary-data flags, feature identifiers, raw/normalized count semantics, assay, tissue/cell type annotations, donor/sample identifiers, developmental age and library-size availability. Record which fields are missing and whether donors are independent across tissues.
3. Implement a bounded smoke test with at most 5,000 cells and the target panel, retrieving metadata and appropriate full-library-size totals. Use sparse matrices and query restrictions at the server where supported. No full-atlas downloads. Pilot budget: at most 30 minutes runtime, 2 GB newly downloaded data and 4 GB peak memory (or lower if the environment requires); stop and report if these limits cannot be enforced or exceeded. Do not provision paid compute or increase network privileges automatically.
4. If the smoke test succeeds, produce exploratory per-donor, per-tissue, per-cell-type summaries for the small pilot: number of cells, fraction with nonzero raw counts, library-size-aware normalized abundance and pseudobulk count/offset summaries where valid. Document the pilot sampling strategy and limitations. Prefer a small explicit subset with adequate donor representation; do not infer fetal-wide expression from the smoke test. Never compute library sizes from the restricted gene panel.
5. Design expression-matched control selection using independent/reference whole-transcriptome summaries where available; defer actual comparisons if an appropriate reference is unavailable. Distinguish true low expression from detection limitations, technical differences, assay and cell-type sampling. Cells are not independent biological replicates; avoid pooled-cell significance testing. Treat this phase as descriptive and exploratory.
6. Write minimal tests for aggregation, normalization and handling absent genes, using synthetic data. Run existing relevant tests and new tests. Save small aggregate tables and a figure only if real data are retrieved. Keep raw matrices, caches, secrets, and cell-level donor identifiers out of Git.
7. Document commands, pinned versions, source identifiers, query filters, sampling seed, counts, execution status, limitations and failures. Explicitly separate observed results from hypotheses and simulated test fixtures. Report whether a larger analysis is feasible and what resources it requires. If the network is blocked, still deliver the tested offline implementation and exact blocked command; do not fabricate results.

## Deliverables

Within this experiment directory, create only what is needed:
- `data_sources.md`: verified accessions, dataset/release IDs, provenance, metadata and access limitations.
- `config.yaml` or equivalent: gene identifiers, query restrictions and pilot resource limits.
- A runnable acquisition and aggregation script, documented environment and tests.
- `results/`: small aggregate outputs and figures, if actually generated.
- `findings.md`: execution status, observations, methodological decisions and next scientific question.

Acceptance criteria: an independently reproducible, bounded cloud pilot with actual outputs, or a clearly documented reproducible blocker and tested partial implementation. No claims of universal expression or selective vulnerability from a convenience sample. No large download, paid compute or automatic merge without approval.

## Handoff

In Codex Cloud select this repository and branch, read this README and the founding memorandum, and execute the cloud task above. Submit changes for human review, including the exact commands run, their exit status, output paths and unresolved issues.
