# Exploratory follow-up · 19 December 2026

Post hoc extension of the age-pooled pilot. Compare the oligodendrocyte
label with every other eligible label within donor and region, requiring
100 nuclei per label and three shared donors. Standardize to 200 raw counts
(the minimum observed brain library) by exact expected detection under
sampling without replacement. Expected CPM at common depth is mean
per-nucleus count fraction times one million. Compare with native pseudobulk
CPM. Each donor has one vote. No independence assumed across regions.

For the other 13 tissues, use the same 100/500 thresholds, separate cells
and nuclei, exclude unknown labels and non-normal profiles, and preserve
source annotations. Summarize within tissue and preparation only. These
age-pooled estimates complement the exact-week design of 001B.

## Within-donor results

All 12 cerebellar and six telencephalic comparisons had positive median
SETD5 differences for native CPM, equal-depth CPM and expected detection.
The median detection advantage at 200 counts ranged from 2.84 to 4.50
percentage points in cerebellum and 2.65 to 5.52 in telencephalon.
The sole reversal was against astrocytes in one of seven telencephalic
donors. Compared with astrocytes the median equal-depth CPM differences
were +153 in both regions. Comparisons share donors and reference nuclei.
These checks address depth and donor imbalance, leaving differences in
RNA composition, capture, cell annotation and age unresolved.

## Stage resolution

The pinned H5AD labels all 33,648 normal oligodendrocyte profiles as
Oligodendrocytes. Cerebrum clusters 1–6 contain 6,236, 2,254, 783, 4,772,
1,078 and 2,421 nuclei. Cerebellum clusters 1–5 contain 7,209, 1,271,
840, 2,343 and 4,441. No explicit precursor or mature subdivision emerged
from the label screen. [Cao et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC7780123/)
describe overlap with a mouse trajectory potentially corresponding to
precursors. This does not assign stages to these human clusters.

The separate [001C coverage screen](../001c/results/ref1_week.csv) found
712 week-23 Ramos precursor nuclei across four donor labels. No group
labelled oligodendrocyte passed even its 30-per-donor, three-donor gate.
A precursor versus mature comparison remains unresolved. Cluster numbering
does not establish temporal order. A next test needs validated lineage markers
or a reference with both stages represented in the same donors.

## Remaining tissues

The 1,219,734 other profiles were all primary, normal-labelled sci-RNA-seq3.
Exclude 93,635 unknown cell labels, including 90,876 in kidney. This leaves
1,126,099 profiles from 27 donor labels before coverage gates. Each tissue
had one preparation. Placental donor labels do not establish fetal origin.
Interpret placenta separately and avoid treating the atlas as uniformly fetal.

| Preparation | Tissues | Eligible groups at 100 | At 500 | SETD5 detection range at 100 |
|---|---:|---:|---:|---:|
| Nuclei | 9 | 59 | 29 | 7.5–25.8% |
| Whole cells | 4 | 23 | 11 | 8.7–26.8% |

All eight genes had positive median detection in all 82 additional groups.
Stomach had no eligible group at 500. With the brain pilot, 102 groups across
15 tissues passed the primary gate. This is broad detection under the chosen
coverage and age pooling. It cannot establish uniform abundance, cellular
vulnerability or brain specificity. For example, adrenal cortical nuclei
also showed high median SETD5 abundance (571 CPM). Cross-organ comparisons
are confounded by age, cell composition and preparation.

## Reproduction and provenance

AI-assisted exploratory analysis of [Cao et al. and CZ CELLxGENE Census
2025-11-08](../data_sources.md), CC BY 4.0, filtered and summarized here.
Same gene IDs, release and environment as [the pilot](data-provenance.md).
Run from this directory after the pilot, in the pinned pilot environment.

```sh
python check_depth.py
python depth.py
python lineage.py
python organs.py metadata
# Inspect coverage before continuing
python organs.py counts
python analyze.py --organs
```

The [001B alignment audit](../001b/provenance.md) supplies the dataset
boundaries. The two inclusive intervals in organs.py are the complement
of the verified contiguous brain block. No row-wise H5AD join was used.
On 19 December 2026 lineage.py read 72,646,083 bytes via version-checked
ranges (96 MiB cap, 294,744 KiB peak RSS). No source H5AD retained.
The additional sparse query had at most 9,757,872 entries, about 195 MB
logical payload. Budget 4 GiB RAM and 1 GiB disk based on the pilot.
Observed peaks 1,190,960 KiB for metadata and 3,798,752 KiB for counts.
Physical Census network transfer unmeasured. No random draws.

Local metadata and count inputs were 25,033,257 and 5,613,090 bytes.
SHA-256 respectively
`595d7273301b773172f1d38932ec7e9a0c32256e8096715290a740d6143064f6`
and `943c41e2faa53a381c2536acef58554c72c3c93d0c57b6c380d62fb764db2ee0`.
The original JSON sidecars identify the invoking checkout (56242dd) and
shared writer acquire.py. The acquisition driver was organs.py (SHA-256
`1440c93059bc6aa0017f2851dec8648a219cc3cc4993a479c1c6ab7f80a1f3ca`)
on top of 9a6e909. Results are in results/paired.csv and results/organs/.
The 320 original brain summary rows reproduced exactly apart from the added
preparation column. An independent double-precision recomputation matched
SETD5 donor counts, median detection and median CPM for both coverage gates.
