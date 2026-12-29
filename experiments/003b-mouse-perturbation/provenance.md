# Stage A evidence · 27 December 2026

Main was 5da54c13d1cf66f8caed1c21cf49e11ac064d9f8eae6e70e7dc078ba0143440d. The dedicated branch includes protocol v0.2 (9cec7da) and the pre-matrix settings and manifest (a6bc8f0). See [endpoints](sources.tsv) and [UTC starts, payload bytes and SHA-256](snapshot.tsv), joined on id.

## Design review

[GSE120960](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE120960), updated 19 March 2019, and GSM3422133–36 describe two WT and two heterozygote C57BL/6J libraries. All four used E18.5 mouse cortical CD24+ CD45− FACS, Chromium single-cell 3′ v2 and HiSeq 4000. Moore et al. [Methods and Fig. 3](https://pmc.ncbi.nlm.nih.gov/articles/PMC6336863/) identify the Setd5 GFP line and two fetuses per genotype. Supplemental Methods (MOESM1, sc-RNA-Seq) describe loading suspensions per sample without resolving pooling. Littermate references in other assays do not establish scRNA pairing.

SRP164669 (PRJNA495145) RunInfo and ENA agree on four experiment/BioSample combinations, each with 12 runs. Subject_ID and Sex are empty. Neither the ENA aliases nor SRA experiment pages reviewed provide a prefix key. The four 10x indices distinguish libraries but do not document aggregation order. Neither replicate numbers nor barcode suffixes establish animal identity. Preparation batch, litter, sex, pairing and genotype/block confounding remain unknown. The local crosswalk records candidate prefixes only. No expression matching was used.

GEO lists one processed CSV and no individual supplementary files. The three article workbooks cover enrichment, top cluster markers and volumes. No cell-level assignment or QC table was identified. Review the supplemental PDF with `pdftotext data/methods -` and workbook sheet names with `unzip -p data/sheet3 xl/workbook.xml` (repeat for 2 and 4).

## Measurement review

GSM processing and supplemental methods agree on Cell Ranger 2.1, mm10, Seurat 2.3.0, genes in ≥3 cells, initial ≥200 genes/cell, then 600 < genes < 5000, 500 < UMI < 15000 and mitochondrial fraction <6%. These are upstream filters, not independently reproduced QC. The CSV description alone does not identify a Seurat slot. Its cell count matches the retained population. For every column the sum of expm1 over supplied entries differs from the documented LogNormalize scale of 10,000 by less than 0.00001. This checks scale without recovering counts. Gene symbols include Setd5. Exact annotation release and prefilter totals remain unknown.

## Acquisition and deviations

Public GEO and SRA records were accessed for research. The article specifies CC BY 4.0. No separate matrix redistribution grant was established. Retain source files and identifiers locally. Only aggregate audit outputs are published.

Before matrix inspection, a full GEO family probe hit its 2,000,000-byte cap in platform metadata. Separate series and GSM requests succeeded. Nature returned 503 and PubMed a challenge page (203). Europe PMC and PMC supplied the article and supplements. Additional metadata mirrors and SRA lookups were added during the design audit, including after format inspection. The EUtils search failed (500). These are acquisition changes only. No genotype effects were inspected, no thresholds changed and no marker panel was applied or validated.

The fetch commands used `python3 src/fetch.py --fetch` with groups `series samples runs paper pubmed`, `epmc`, `article supplements`, `matrix`, `pmc pmc_html`, `files methods`, `sheet2 sheet3 sheet4 sra`, `xmlruns xmlsra`, and `srx5 srx6 srx7 srx8`. Snapshot payload was 130,596,465 bytes plus the capped family probe. Total conservative reservation including failures was 265,000,000 bytes. Disk initially had 7.5 GiB free. CPU only, single-threaded parser, 3.9 GB address-space and 1,800 s invocation limits. Highest reported acquisition parent/child RSS was 26,744/10,656 KiB.

Offline `time python3 src/audit.py` took 32.344 s (first 100 rows 0.159 s), peak RSS 15,772 KiB. Both tables matched first-run SHA-256 checksums. Four synthetic tests cover the executed gate. Downstream estimator tests are deferred with the unexecuted stages.

## Conditional normalized run · 27 December 2026

The original v0.2 decision remains in sample_audit.tsv. [Fig. 3B](https://pmc.ncbi.nlm.nih.gov/articles/PMC6336863/#Fig3) uses two colors per genotype and the caption reports two fetuses per genotype. Supplemental Methods describe plots by sample of origin. Summing SRA spots over the twelve runs of each GSM in accession order and dividing by 2,066, 2,858, 2,645 and 2,269 cells gives 54,534, 39,805, 48,174 and 56,267 reads per cell after truncation. These match the published ranges. This consistency check uses the caption endpoints, not independent pre-QC cell counts. It cannot identify post-QC prefixes or rule out pooling.

Commit 23b13ab froze the conditional analysis after that review and before contrasts. We used the entire hash-verified matrix. No source-excluded cells were available for alternative QC. The sample QC table includes the separate dual-positive cycling flag. All frozen markers were available. Annotation used only marker values, without sample or genotype input. No external atlas, independently validated marker thresholds, doublet calls, count reconstruction, age calibration or inference were used. Sample aliases are local to the analysis and do not encode accession order or matching.

The first offline run of `time python3 src/normalized.py` took 70.833 s with 24,152 KiB peak RSS. Commit 2b5ded7 preserved the seven tables before adding the post-outcome marker overlap diagnostic. Replay with that diagnostic took 59.497 s with 24,216 KiB peak RSS. SHA-256 matched for all seven prior TSVs. No new downloads. The figure reads released tables only. The nine experiment tests include checks on all 99,600 effect rows. The repository suite passed 18 tests. Software checks do not verify biological independence.


## Review correction · 30 December 2026

The v0.3 conditional run was based on the published design rather than a verified individual crosswalk. The strict STOP is retained. Amendment v0.4 removes the execution bypass and requires a human-approved explicit crosswalk and independently verified unit independence, recorded with source evidence and the exact matrix digest. The old tables remain unchanged as historical prefix-level calculations; the historical SVG caption has been corrected to indicate unverified mapping. Future verified-unit outputs are separate. No new biological evidence or approved mapping was obtained during this correction, and no new biological analysis was executed. Historical checksums and test counts above describe the original run only.
