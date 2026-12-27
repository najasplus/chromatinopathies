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
