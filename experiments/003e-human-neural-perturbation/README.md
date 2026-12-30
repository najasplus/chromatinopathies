# 003E · Does a mouse cortical composition pattern recur in human neural models?

**Proposed open challenge · human model and design audit.** Work independently of 003D. Use the [standards](../../RESEARCH_STANDARDS.md), [catalog](../../research/datasets/catalog.md) and a new [investigation package](../../CONTRIBUTING.md#investigation-package).

## Target and rival explanations

[Mouseome sample summaries](../003c-developmental-trajectories/followup/README.md) suggest a larger recovered radial-glia fraction at E14.5. Multiplex confounding prevents a direct genotype interpretation. The [003A prior-art assessment](../../literature/003a-prior-art-2026-12-20.md) notes an already reported CHOOSE ventral radial-glia observation. Reproducing a reported human analysis is useful calibration. Ventral progenitors and a pooled mouse forebrain label cannot be assumed homologous.

Ask whether **the fraction annotated as radial glia among comparable recovered human neural cells differs between SETD5 perturbation and matched negative controls**. A conserved representation shift predicts positive differences in comparable windows across independent systems. A region- or dose-specific response predicts divergence by lineage or perturbation. Guide assignment, differential survival, background, mosaic interactions, stress or changed marker expression could create apparent enrichment. A null or opposite result in a comparable, precise design would weaken simple conservation.

## Screen before selecting a contrast

| Candidate | First check | Limit |
| --- | --- | --- |
| [Li et al. CHOOSE](https://doi.org/10.1038/s41586-023-06473-y), COMP-001 | [Zenodo deposit metadata](https://api.datacite.org/dois/10.5281/zenodo.7083558) identify supplementary data under CC BY 4.0. Inventory actual files and E-MTAB-13148/13140/13144 records, guide assignments, control definitions, organoid and batch keys. | Mosaic pooled disruption. The deposit listing was inaccessible during planning (HTTP 403). Confirm file-specific terms, contents and size. |
| [003A](../003a-novelty/README.md), COMP-002 | Inspect GSE319096 design, published summaries and independently replicated differentiations if available. | Induced states may support expression only. Shared controls and pooled technical material limit replication. Skip the 4.9 GB archive. |
| [Andersen et al.](https://doi.org/10.1038/s41586-026-11236-6), COMP-005 | Inspect Supplementary Tables 16–65 and GEO designs for [GSE307246](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE307246) mosaic organoids and [GSE305954](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE305954) progenitors. Check which arms support a SETD5 contrast. | Knockdown differs from knockout. Verify shared line and controls, block keys and permitted summary access before considering matrices. Bulk progenitor expression cannot estimate organoid composition. |
| COMP-003 and PERT-005 | Check target representation, developmental window, donor backgrounds and public processed access. Search GEO for additional isogenic SETD5 human neural series, logging exclusions. | Do not assume SETD5 is present in COMP-003. A missense astrocyte comparison is distinct from isolated dosage loss. Exclude controlled records. |

Create a table per system of target, allele, measured residual expression or editing evidence, guides, controls, cell assignment uncertainty, line, clone, independent differentiation, organoid, pool, batch, region, age, cell types and source reuse. Separate verified heterozygous loss, complete knockout, partial repression and uncertain disruption. Record mosaicism separately from allele dosage. A guide label does not determine zygosity. Identify whether exposure and comparison occur within or across organoids and whether controls share perturbed neighbours.

## Design to freeze

1. Use methods and control annotations to predefine a lineage and stage crosswalk with explicit nonmatches. Prefer comparable dorsal forebrain material where supported. Freeze numerator labels, denominator, timing, assignment confidence, multiplets, exclusions, guide pooling and minimum independent blocks based on precision. If only ventral data exist, report a distinct human question. No direct mapping of culture days to embryonic age.
2. Estimate within-block differences in radial-glia percentage points, SETD5 minus non-targeting controls at a fixed window, then summarize across independent biological blocks with uncertainty. Include valid zero numerators. Model line, differentiation and organoid nesting and re-used controls. Check guide consistency, assignment dropout, library depth and batch balance. Never count cells or guides as independent cultures. With only published totals, report denominators and descriptive reconstruction only.
3. Check alternative label maps, denominators, exclusion of ambiguous calls, guide/line/batch omission and proliferation or stress effects. Test *within-state* programmes separately on unit-level aggregates, with a frozen feature family and multiplicity plan. A fraction cannot establish death, delay or functional impairment. Alternative compositional models are welcome with explicit estimands and diagnostics.
4. Classify evidence separately as author-result reproduction, human within-model support, cross-system directional consistency or non-comparability. Do not pool incompatible doses or treat agreement with confounded Mouseome as independent confirmation of a mouse mechanism.

## Completion and open questions

Deliver the resource and homology table, eligibility decisions, protocol, input hashes, environment and commands, synthetic tests for nesting and zero denominators, and permitted estimates with sensitivity plots if eligible. Stop for missing controls, untraceable independent units, unresolved batch aliasing, uncertain rights or unbounded transfers. A design audit identifying the smallest missing key is complete. Target summary files first (<100 MB if possible), moderate CPU analysis, bounded slices only within [shared limits](../ROADMAP.md#shared-resource-limits).

Can variation in assignment efficiency be separated from survival? Is there a comparable independently replicated human heterozygous model? What would distinguish a cell-autonomous effect from a shared organoid environment?
