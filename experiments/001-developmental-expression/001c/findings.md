# 001C | Broad detection in prenatal frontal cortex depends on depth

In the Ramos subset of Velmeshev et al., all eight panel genes reached 10% median donor detection in each of four supported week-23 cell annotations. That is **32 of 32 gene–population combinations** in both draws. After thinning to 250 counts, only **7 of 32** reached that threshold. Detection breadth at native depth is a property of this assay and sample. The matched-background question remains open.

![Donor detection across four annotations and three windows](results/detection.png)

OPC denotes oligodendrocyte precursor cell. “Neural cell” is the source's broad category. The panels share data. Week 23 is included in weeks 20–24.

## SETD5 at week 23 post-fertilization

| Source type | Nuclei | Median donor detection | Median donor CPM |
|---|---:|---:|---:|
| Oligodendrocyte precursor cell | 659 | 82.3% | 480 |
| Astrocyte | 800 | 70.3% | 424 |
| Microglial cell | 445 | 58.9% | 310 |
| Neural cell | 800 | 53.5% | 243 |

All four populations share the same four source donor labels. The OPC and neural cell CPM ranges across donors were 456–582 and 224–294. OPCs had the highest SETD5 median CPM across both draws in all three windows. With thinning, astrocytes ranked first in weeks 15–19. At week 23 the detection range across types fell from 28.8 to 5.8 percentage points. Neither draw nor thinning constitutes replication. The 250-count check is severe given a minimum sampled library of 830.

At week 23, median CPM tau varied from 0.049 (CHD8) to 0.412 (KMT2D), with SETD5 at 0.321. These four annotations mix broad and narrow classes. Differences can reflect composition, tissue processing, retained features and sampling. No cell vulnerability, selective dosage effect, syndrome mechanism or trajectory follows from these estimates.

## Coverage and independence

REF-001 had 709,372 primary nuclei from 106 labels, each associated with one study and stage. Among 408,061 named, eligible-age nuclei from 41 labels, 4/230 week-specific and 15/148 banded populations met the gate. The four exact-week passes all came from Ramos. Eight banded passes were Ramos and seven were Velmeshev. We restricted expression to Ramos to hold region, assay and cohort constant within the available transfer budget. Age bands span different donors, with 5 supported labels per type at weeks 15–19 and 5–7 at weeks 20–24.

REF-002 contributed a coverage screen of 1,665,937 cells, 26 labels, 31 tissue names and 12 classes. Of 817 completed-week populations, 27 passed, all in weeks 6 or 8 PCW with v2 chemistry. Banded support was 71/540. Fractional ages within a completed week differ. These counts describe the deposited annotations, without additional doublet filtering. The screen does not establish comparability with Ramos.

**Matching gate failed before gene selection.** Braun has earlier whole cells. Velmeshev uses v2 nuclei, Trevino uses multiome and Herring lacks replicated stage-region support. Herring and Ramos also occur in REF-001, so their original uploads cannot automatically count as independent validation. No matched or regulator background, caliper sensitivity or enrichment estimate is available. The next comparison needs an independent prenatal frontal-cortex 10x 3′ v3 nucleus cohort with comparable annotations and confirmed donor independence.

## Post hoc paired check

In [paired comparisons](results/paired.csv), each of the four week-23 labels showed higher SETD5 CPM in OPCs than in the broad neural class. The median within-label difference was +230 CPM, with a range of +177 to +358. The direction held in the alternate draw and thinning for CPM. One label reversed for thinned detection. Prioritize this contrast for independent replication. The contrast was selected after examining the profiles.

[Coverage logs](results/replay.log) · [Donor aggregates](results/donors.csv) · [Expression and uncertainty](results/expression.csv) · [Breadth and tau](results/comparisons.csv) · [Reproduction](README.md)
