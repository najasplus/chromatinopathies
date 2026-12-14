# Source, environment and execution record

Credit Cao et al., [A human cell atlas of fetal gene expression](https://doi.org/10.1126/science.aba7721), Science (2020), [GSE156793](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE156793) and CZ CELLxGENE Discover Census, release 2025-11-08, dataset f7c1c579-2dc0-47e2-ba19-8165c5a0e353. Derived outputs filter, sample, aggregate and visualize the public atlas under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) per [Census Reuse](https://github.com/chanzuckerberg/cellxgene-census#reuse), rechecked 14 December 2026. Preserve attribution, terms and changes. The software license applies separately. Accession, collection and Ensembl provenance follow the [001A record](../data_sources.md).

## Identity and normalization

The [release index](https://census.cellxgene.cziscience.com/cellxgene-census/v1/release.json) listed the specified build and both paths under s3://cellxgene-census-public-us-west-2/cell-census/2025-11-08/. Used explicit build paths. [Census membership](results/census.log) confirms dataset join ID 1826, version dd2564a6-27a0-433a-893c-72475e4a39fe, DOI, collection, title and 4,062,980 observations. The same historical version and DOI appear in the [H5AD citation](results/inventory.log). The pinned 20,030,193,091-byte object has schema 7.0.0, human raw CSR with 45,676 features. Each range checks HTTP 206, offsets, length and the inherited ETag. Current curation was never substituted. All eight IDs mapped uniquely in raw/var and to the expected Census symbols. The dataset presence matrix returned eight true entries.

Following the [query guide](https://chanzuckerberg.github.io/cellxgene-census/notebooks/api_demo/census_query_extract.html) and [schema](https://chanzuckerberg.github.io/cellxgene-census/cellxgene_census_schema.html), locate this large contiguous dataset by scanning join IDs every four million rows with a dataset filter, then restrict and verify the full interval. Census join IDs 134911934–138974913 are consecutive. All eight requested annotation fields agreed row by row across sources in a subsequent alignment audit. Cumulative Census nnz matched the raw CSR endpoint (2,375,982,785 entries) and all boundaries checked during extraction.

Census raw_sum ranged from 127 to 202,357 with median 608. [Fifteen explicit sums](results/validation.log) agreed exactly. All rows spanned by the 318 selected windows also matched, including every selected row in either draw. Thus raw_sum is suitable for this panel and version. Original obs/n_counts was larger in every row, with median excess 60 and mean excess 94.68. Its provenance does not justify attributing the difference to any particular filter. No assumption of identical whole feature universes. No use of normalized X, read totals or panel sums as denominators.

## Codex Cloud, 14 December 2026

Two CPU equivalents, 8 GiB cgroup memory, about 7.5 GiB free disk initially. No GPU or paid compute. Sandbox proxy connection failed on port 8080. Approved Cloud HTTPS worked, including anonymous S3 listing and ranges. CPython 3.12.14 with [analysis](requirements.txt) and [API](census-requirements.txt) versions. Original Cloud analysis runtime used h5py via PYTHONPATH. Separate API environment used the same h5py. Set one OpenBLAS thread. RAM limit via RLIMIT_AS 3.9 decimal GB, SIGALRM 1,800 seconds per acquisition.

| Step | Seconds | Peak RSS KiB | Accounting |
|---|---:|---:|---|
| Source schema benchmark | 14.73 | 46,272 | 30,217,283 B cumulative range ledger |
| First H5AD metadata pass | 194.48 | 223,116 | Interrupted during scattered indptr reads at 320,672,835 B |
| Census filtered totals | 13.88 | 748,900 | 51,250,494 B cumulative SOMA ledger |
| [Metadata replay with nnz](results/inventory.log) | 3.94 | 761,384 | No additional ranges |
| [Five-row SOMA X failure](results/soma_failure.log) | 11.12 | 2,196,436 | 89,906,800 B cumulative SOMA |
| [Source validation](results/validation.log) | 6.99 | 250,100 | 330,110,019 B cumulative ranges |
| [First range window](results/benchmark.log) | 3.39 | 164,196 | Additional 4,194,304 B |
| [Both draws](results/acquisition.log) | 262.46 | 189,816 | 741,151,811 B final ranges |
| [Census alignment audit](results/census.log) | 15.35 | 752,032 | 96,809,042 B final SOMA |

The initial SDK attempt lacked h5py. The loopback path parser initially rejected bucket listings. Default SDK buffers then failed allocation. After reducing buffers to 2 MB, metadata succeeded. The five-row X query exceeded TileDB's internal 30 MB array allocation with 206,547,478 bytes already in use. Switched to the pinned range reader. It reads compressed blocks containing additional features and neighboring rows, verifies complete sums, and extracts only selected panel records. Window boundaries optimize I/O after sampling. They never define inclusion.

Final cumulative reservations **837,960,853 bytes**, including failures, retries, two 10 MB preflight allowances and cached read-ahead. These bound application response payloads, excluding transport headers and software installation. Cached range replay was offline. The public validation log summarizes that replay to avoid releasing row coordinates. Timings above describe original network runs. [Draw hashes](results/design.log) reproduced in the [replay](results/replay.log). [Tests](results/tests.log) cover synthetic inputs, the unchanged pilot and the Literature Evidence Auditor. The auditor's blocked synthetic gate is expected.
