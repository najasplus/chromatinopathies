# Fetal atlas data provenance and feasibility

Checked on 2026-12-12 using the publication, source catalogs, HTTP headers, and bounded metadata requests. No expression matrix, full cell metadata table, or raw sequencing file was downloaded. No expression analysis was run.

## Study and access

Cao et al., *Science* 370, eaba7721 (2020), used sci-RNA-seq3 to profile 121 specimens from 28 fetuses across 15 organs. The reported estimated postconceptional ages span 72–129 days. The paper reports 4,062,980 profiles from 112 specimens after filtering. GEO's sample processing description gives 4,062,965 for the deposited high-quality cell metadata and the CELLxGENE full dataset catalog lists 4,062,980. Audit actual dimensions and IDs before joining releases or attributing the difference. [Publication](https://doi.org/10.1126/science.aba7721) · [GEO sample processing record](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSM4744559)

Processed GEO and CELLxGENE assets are publicly listed and respond without credentials. Raw sequencing access is controlled through dbGaP study `phs002003.v1.p1` and is outside this experiment's scope. [GEO GSE156793](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE156793) · [dbGaP study](https://www.ncbi.nlm.nih.gov/projects/gap/cgi-bin/study.cgi?study_id=phs002003.v1.p1)

## GEO verification

The [HTTPS supplement directory](https://ftp.ncbi.nlm.nih.gov/geo/series/GSE156nnn/GSE156793/suppl/) lists the files below. Prefix each name with `GSE156793_`. Sizes are exact transfer bytes from HEAD or Content-Range. The file purposes are from the [submitter's overview](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSM4744559).

| File | Compressed bytes | Contents |
|---|---:|---|
| `S1_metadata_cells.txt.gz` | 349,206,575 | Cell annotations and QC |
| `S2_Metadata_genes.txt.gz` | 578,232 | Gene metadata |
| `S3_gene_count.loom.gz` | 13,007,903,046 | Per-cell gene counts in a gzip-wrapped Loom/HDF5 file |
| `S4_gene_expression_tissue.txt.gz` | 5,725,676 | Tissue-level expression (TPM) |
| `S5_gene_fraction_tissue.txt.gz` | 4,116,011 | Tissue-level positive-cell fractions |
| `S6_gene_expression_celltype.txt.gz` | 34,658,175 | Expression (TPM) by main cell type within organs |
| `S7_gene_fraction_celltype.txt.gz` | 26,784,791 | Positive-cell fractions by main cell type within organs |
| `S8_DE_gene_cells.csv.gz` | 13,901,664 | Author differential-expression results by main cell type within organs |

The first 16,384 compressed bytes of each metadata file were sufficient to confirm the comma-delimited headers. S1 fields include `sample`, `Fetus_id`, `Development_day`, `Sex`, `Organ`, `Assay`, `RT_group`, `Batch`, `Experiment_batch`, `Exon_reads`, `Intron_reads`, `All_reads`, `Main_cluster_name`, `Organ_cell_lineage`, `sub_cluster_id`, `sub_cluster_name`, and embedding and cross-atlas annotation fields. S2 contains `gene_id`, `gene_type`, and `gene_short_name`. The paper establishes the postconceptional age convention. The headers alone establish field availability. Verify the cell key semantics and uniqueness, donor coverage, missing values, numeric day coding, and whether any read-count field is a valid all-feature UMI denominator. Never join by row order without validating a source-provided correspondence.

S4–S7 can provide descriptive author summaries, with pooled cells and unknown donor balance for a given group until verified. They cannot answer the donor-aware question on their own.

## CELLxGENE verification

Discover's public collection ID is `c114c20f-1ef4-49a5-9c2e-d965787fb90c`, collection version `5702b2b9-cbdd-49e1-a36e-748bab27fa98`. The catalog lists normal and trisomy 18 labels. Both datasets list post-fertilization weeks 10 and 12–18 as ontology categories. Preserve those labels separately from numeric ages and verify the crosswalk. The two datasets represent overlapping views of one study. Use the full primary dataset for coverage, and do not pool it with the non-primary subset. [Discover collection](https://cellxgene.cziscience.com/collections/c114c20f-1ef4-49a5-9c2e-d965787fb90c) · [Public collection JSON](https://api.cellxgene.cziscience.com/curation/v1/collections/c114c20f-1ef4-49a5-9c2e-d965787fb90c)

| Dataset | Profiles | H5AD transfer bytes | Dataset ID | Dataset version ID |
|---|---:|---:|---|---|
| Survey of human embryonic development | 4,062,980 | 20,030,067,233 | `f7c1c579-2dc0-47e2-ba19-8165c5a0e353` | `ec0f91c4-01ac-448f-bf17-b3ed236156c6` |
| Survey of human embryonic development (1 million cells subset) | 1,001,288 | 4,941,803,071 | `fa27492b-82ff-4ab7-ac61-0e2b184eee67` | `f6271b1a-71f7-4c4e-a109-c9949ac42bc1` |

Both H5AD URLs are listed in the JSON record and responded to HEAD with matching sizes and advertised byte ranges. A capped range probe of the full Discover H5AD read 33,624 bytes of HDF5 metadata. It verified that `X` and `raw/X` are CSR matrices with 4,062,980 observations × 45,676 variables. Use `raw/X` as the candidate count layer and verify units before combining sources. The probe did not inspect expression values.

The full H5AD `obs` includes `donor_id` (28 categories), `Development_day`, `development_stage` (8 categories), `sample`, `tissue`, `cell_type`, `Main_cluster_name`, `sub_cluster_name`, `disease`, `sex`, `assay`, `suspension_type`, `RT_group`, `Batch`, `Experiment_batch`, `n_counts` and read QC fields. `sample` has 4,062,980 categories and should be treated as a candidate cell-level identifier until its encoding is checked. Verify specimen identity independently. Neither the category counts nor the existence of `n_counts` establishes completeness or denominator semantics.

## Census verification

The Python API returned the full dataset in the `census_info/datasets` manifest for builds `2025-11-08` and `2025-11-17`, queried by the full dataset ID above. Both contain 4,062,980 profiles under source dataset version `dd2564a6-27a0-433a-893c-72475e4a39fe`. This is a different H5AD version from the current Discover asset. Use `2025-11-08` as the candidate pinned build for the pilot and verify any cross-version join with explicit keys. [Census schema](https://chanzuckerberg.github.io/cellxgene-census/cellxgene_census_schema.html)

The checked build exposes `raw` and `normalized` RNA layers. Its `obs` schema includes `donor_id`, `development_stage`, `tissue`, `cell_type`, `assay`, `suspension_type`, `disease`, `sex`, `is_primary_data`, `observation_joinid` and `raw_sum`. Numeric `Development_day`, `sample` and source batch columns are absent from this schema. A Census-only pilot can assess donor and standardized tissue and cell type coverage. Claims requiring exact age or specimen-level QC need a verified metadata crosswalk or linked data from another release.

All eight symbols resolved uniquely in the pinned Census human RNA feature table and were marked present for the full dataset in `feature_dataset_presence_matrix` (dataset `soma_joinid` 1826 in that build). This check establishes feature availability.

| Symbol | Census feature ID |
|---|---|
| SETD5 | `ENSG00000168137` |
| CHD8 | `ENSG00000100888` |
| ARID1B | `ENSG00000049618` |
| KMT2D | `ENSG00000167548` |
| KDM6A | `ENSG00000147050` |
| EHMT1 | `ENSG00000181090` |
| NSD1 | `ENSG00000165671` |
| CREBBP | `ENSG00000005339` |

To repeat the manifest check, open `cellxgene_census.open_soma(census_version="2025-11-08")` and read `census["census_info"]["datasets"]` with `value_filter="dataset_id == 'f7c1c579-2dc0-47e2-ba19-8165c5a0e353'"`. For the H5AD verification, use a seekable HTTP range reader with a transfer cap and inspect only HDF5 group keys, matrix attributes and category shapes. The metadata probes used `cellxgene-census 1.18.0`, `tiledbsoma 2.3.0`, and `h5py 3.16.0` in a temporary environment.

The publication also points to [Descartes](https://descartes.brotmanbaty.org/bbi/human-gene-expression-during-development/). The collection links to the [UCSC Cell Browser](https://cells.ucsc.edu/?ds=fetal-gene-atlas) and [Human Cell Atlas project](https://explore.data.humancellatlas.org/projects/a9301beb-e9fa-42fe-b75c-84e8a460c733). Use these for annotation cross-checks where accessible. No alternative matrix, field mapping or size from these portals is relied on here.

## Memory-efficient acquisition

1. Prefer a pinned Census build containing the full atlas and verify its dataset version and metadata. Start with one bounded tissue slice. Resolve the panel to feature IDs, check the dataset feature-presence matrix, and stream selected obs columns and eight raw count features in sparse batches. Use all qualifying obs rows for detection denominators, including rows with no panel nonzeros. Use a verified `raw_sum` or equivalent all-feature UMI total for abundance. Accumulate donor-stratum and specimen-level summaries incrementally. Measure transfer volume and peak memory before expanding. [Incremental Census queries](https://chanzuckerberg.github.io/cellxgene-census/notebooks/api_demo/census_compute_over_X.html)
2. Verify whether the chosen release preserves donor, specimen, assay and age granularity. If GEO metadata is needed, stream S1 using validated join keys and read only relevant columns. If there is no verified crosswalk, use a single release whose linked counts and metadata can support the question. S2 is the low-cost GEO feature map. S4–S7 are optional exploratory reference summaries.
3. If Census is unsuitable, benchmark a capped byte-range pilot against one versioned H5AD. Inspect sparse layout and count-layer semantics first. Column selection on cell-oriented sparse storage may still read most of the data. A local backed H5AD is a fallback. For GEO Loom, the outer gzip stream prevents direct seeking in the HDF5 payload. If needed, allow disk for the compressed file, decompressed Loom and temporary outputs, then read bounded HDF5 blocks without densifying the atlas. Size the uncompressed footprint and measure I/O before choosing a fallback.

For each acquired input, record its URL or exact query, accession and version, retrieval date, bytes, access and reuse terms, and SHA-256 for any retained artifact. Record feature IDs, filters, count layer, selected metadata columns, exclusion and deduplication rules, and source row counts. The checks above establish catalog metadata and bounded access. No full-file checksum was computed.

## Brain pilot acquisition · 2026-12-19

Used only the public processed [Census](https://chanzuckerberg.github.io/cellxgene-census/cellxgene_census_schema.html)
build 2025-11-08, GSE156793, full dataset and source version above.
See [CELLxGENE terms](https://cellxgene.cziscience.com/tos). Local research
use only here. See the [Census attribution and CC BY 4.0 terms](../data_sources.md) for derived data. No controlled
reads, Discover join or pooled GEO summaries. The schema defines raw_sum as
the sum across features of the raw matrix for that observation.

The pilot used Python 3.12.3 with the existing atlas environment frozen in
pilot-requirements.txt. From this directory, in a fresh environment use
`uv venv --python 3.12.3 .venv` and
`uv pip sync --python .venv/bin/python pilot-requirements.txt`. Then run

```sh
.venv/bin/python acquire.py metadata
# Review coverage and continuity before querying the panel.
.venv/bin/python acquire.py counts
.venv/bin/python analyze.py
```

The original metadata run used the same metadata function before the counts
subcommand was added (snapshot in data/metadata-source.py). Local JSON
sidecars record exact queries, UTC retrieval, pinned release, code hash,
base revision, row counts, Parquet bytes and SHA-256. The working tree
includes uncommitted pilot code. Deterministic analysis, no random sampling.
The query includes all brain rows for a contiguous sparse read, then applies
the baseline exclusion offline. At most 22,745,968 panel entries (about
455 MB of uncompressed coordinates and values at 20 bytes each). Budgeted
4 GiB working memory and under 1 GiB local data on a host with 22 GiB free
disk and 12 GiB available RAM. Physical network bytes are unknown because
TileDB reads compressed tiles and metadata. Do not extrapolate Parquet sizes
to network transfer or expand to other organs without a fresh resource check.
