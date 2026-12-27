# 003B · Four libraries, unresolved animal identities

**Stage A stopped on 27 December 2026.** The public records reviewed do not establish which individual fetus or pool contributed to each processed sample. H1–H4 remain untested.

* [Design](results/sample_audit.tsv) — 48 sequencing runs resolve to four libraries. Even accepting the genotype tokens, exchanging the two prefixes within either genotype leaves four possible library assignments. Permuting labels within a group would preserve its mean. The consequential uncertainty is whether those four columns of a sample-level analysis would represent four independent animals at all.
* [Format](results/matrix_audit.tsv) — 16,600 unique feature names and 6,562 unique sample-barcode columns passed the full scan. Every cell matches the reported common log scale. Fractional entries exclude raw UMI analysis. Upstream feature filtering precludes assuming complete library denominators.

The normalized-only fallback still requires documented biological units. We therefore skipped per-sample QC, annotation, coverage, composition, signed effects and figures. Count diagnostics, ranking, baseline and program analyses and external comparisons were also skipped. There is no result about differential vulnerability or the published cluster 3.

To reopen, obtain the Cell Ranger aggregation sheet or equivalent prefix-to-library map **and** sample preparation records showing fetal identity, pooling or splitting, litter, sex and batch where available. Review independence and confounding before using supplied-scale means. Count-based questions additionally require verified counts. No raw read acquisition was attempted.

[Evidence and limitations](provenance.md) · [Replay](README.md)
