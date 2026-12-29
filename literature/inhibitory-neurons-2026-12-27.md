# Cortical inhibitory neurons from embryonic identity to circuit function

*Consensus review · 27 December 2026 · AI-assisted working synthesis · [Evidence audit](inhibitory-neurons-2026-12-27.lea.md)*

**What can a lower fraction of cells expressing inhibitory markers tell us?** In developing cortex, lineage, current gene expression and circuit function are three different measurements. A mouse genetic study found fewer cells expressing GABA synthesis genes at birth even though the density of genetically labeled interneurons was still normal [PMID:29028947](https://pubmed.ncbi.nlm.nih.gov/29028947/). That distinction matters for interpreting our [Setd5 pilot](../experiments/003b-mouse-perturbation/findings.md).

## What inhibition does

Most cortical interneurons communicate locally using gamma-aminobutyric acid (GABA), and their effects depend on which cells and which parts of those cells they contact [PMID:35833090](https://pubmed.ncbi.nlm.nih.gov/35833090/).

| Example in mature cortex | Typical connection and consequence |
| --- | --- |
| Parvalbumin (PV) basket cells | Contacts near a projection neuron's cell body can tightly control when it fires [PMID:35833090](https://pubmed.ncbi.nlm.nih.gov/35833090/). |
| Somatostatin (SST) Martinotti cells | Contacts on distal dendrites can regulate how incoming signals are integrated [PMID:35833090](https://pubmed.ncbi.nlm.nih.gov/35833090/). |
| Vasoactive intestinal peptide (VIP) interneurons | In mouse visual cortex these preferentially inhibit SST cells, which can release nearby projection neurons from inhibition [PMID:23817549](https://pubmed.ncbi.nlm.nih.gov/23817549/) [PMID:35833090](https://pubmed.ncbi.nlm.nih.gov/35833090/). |

These examples explain why counting all inhibitory cells together cannot predict the direction of a circuit change [PMID:23817549](https://pubmed.ncbi.nlm.nih.gov/23817549/). Even the effect of GABA on membrane voltage can be misleading [PMID:26177896](https://pubmed.ncbi.nlm.nih.gov/26177896/). In anesthetized mice at postnatal days 3–4, Kirmse and colleagues found that GABA depolarized most immature neurons studied in occipital cortex but failed to trigger spikes, and blocking GABA-A receptors increased spontaneous network activity [PMID:26177896](https://pubmed.ncbi.nlm.nih.gov/26177896/). The finding concerns a particular neonatal circuit and leaves the timing in embryonic cortex open.

## Where the cells come from

In mice, many cortical interneurons originate in ventral forebrain regions called ganglionic eminences and migrate tangentially into cortex [PMID:35833090](https://pubmed.ncbi.nlm.nih.gov/35833090/). Anderson and colleagues observed migration in tissue preparations and found that mice lacking both Dlx1 and Dlx2 had severely impaired migration and few cortical GABA-expressing cells [PMID:9334308](https://pubmed.ncbi.nlm.nih.gov/9334308/). The timing of the genetic change matters because these transcription factors also regulate later differentiation [PMID:29028947](https://pubmed.ncbi.nlm.nih.gov/29028947/).

Single-cell profiles across mouse development reveal distinct precursor programs before mature interneuron properties appear, including early separation of cells on PV and SST trajectories [PMID:29513653](https://pubmed.ncbi.nlm.nih.gov/29513653/). An embryonic cell can therefore carry information about its future subtype without yet performing that subtype's adult circuit function [PMID:29513653](https://pubmed.ncbi.nlm.nih.gov/29513653/).

The ventral route is a starting point for understanding human development. Delgado and colleagues traced individual human cortical progenitors in culture and xenografts and found that some could generate both excitatory neurons and interneuron-like descendants [PMID:34912114](https://pubmed.ncbi.nlm.nih.gov/34912114/). A 2026 review also describes intermediate progenitors with interneuron and glial potential in mouse and human models [PMID:41925473](https://pubmed.ncbi.nlm.nih.gov/41925473/). These observations establish developmental possibilities while leaving the relative contributions of different origins in intact human cortex uncertain.

## Why four marker genes can give one correlated signal

In [003B](../experiments/003b-mouse-perturbation/config.yaml), two positive genes among *Dlx1*, *Dlx2*, *Gad1* and *Gad2* qualified a cell for the inhibitory group if it did not also qualify for another group. The first two encode developmental transcription factors and the latter two encode enzymes that synthesize GABA [PMID:29028947](https://pubmed.ncbi.nlm.nih.gov/29028947/). Pla and colleagues found evidence that DLX2 directly promotes expression of both *Gad* genes, so the four markers can change together [PMID:29028947](https://pubmed.ncbi.nlm.nih.gov/29028947/).

**A useful comparison comes from conditional Dlx1/2 deletion in mice.** At birth the authors reported normal density and layer distribution of genetically labeled cortical interneurons, yet the density of Gad2-positive cells averaged 141 versus 284 cells per square millimeter in mutants and controls respectively (Figure 4g, three per group) [PMID:29028947](https://pubmed.ncbi.nlm.nih.gov/29028947/). At postnatal days 14 and 30, labeled interneuron density was about 30% lower in mutants [PMID:29028947](https://pubmed.ncbi.nlm.nih.gov/29028947/). The early marker difference and later density difference illustrate why one time point cannot separate altered expression from subsequent cell loss. The perturbation was Dlx deletion, so the study supplies a comparison for interpreting measurements and leaves a SETD5-to-DLX mechanism unproven [PMID:29028947](https://pubmed.ncbi.nlm.nih.gov/29028947/).

## What the Setd5 studies contribute

**Embryonic cortex.** Moore and colleagues profiled sorted cortical cells from two E18.5 mouse fetuses per genotype and reported the largest number of differentially expressed genes in cluster 3 [PMID:30655503](https://pubmed.ncbi.nlm.nih.gov/30655503/). Their Supplemental Sheet 2 (top20ClusterMarkers) includes Dlx1 and Dlx2 in both clusters 3 and 6 [PMID:30655503](https://pubmed.ncbi.nlm.nih.gov/30655503/). Our broad group cannot uniquely identify cluster 3.

**Reanalysis of the same dataset.** Our historical prefix-level [reanalysis of GSE120960](../experiments/003b-mouse-perturbation/results/composition.tsv) found that 22.72% of recovered cells in wild-type samples and 17.10% in heterozygous samples met the marker rule, averaging sample percentages equally. Both heterozygous samples fell below both controls, including when we [allowed overlapping marker groups](../experiments/003b-mouse-perturbation/results/posthoc_overlap.tsv). We assumed one fetus per sample prefix because the [public records](../experiments/003b-mouse-perturbation/provenance.md) leave individual mapping and pooling unresolved. This analysis reuses the published material [PMID:30655503](https://pubmed.ncbi.nlm.nih.gov/30655503/). Changes in transcript abundance, migration, maturation, survival, recovery during sorting or the abundance of other cells could shift the fraction.

**Other circuits and contexts.** Burnett and colleagues found reduced excitability in the dorsal periaqueductal gray of Setd5 heterozygous mice, with a firing difference in putative glutamatergic cells and no clear difference in the small putative GABAergic group (Supplementary Figure S7H, five wild-type and six mutant cells classified by firing) [PMID:38857283](https://pubmed.ncbi.nlm.nih.gov/38857283/). This limits a broad claim about inhibitory dysfunction across brain regions.

Onoda and colleagues reported reduced prefrontal PV-positive interneuron density alongside behavioral differences in male mice with both Setd5 haploinsufficiency and prenatal carbon nanoparticle exposure [journal abstract](https://doi.org/10.1186/s12989-026-00705-5). The combined exposure, sex-specific observation and PV endpoint leave the effect of genotype alone on embryonic cortical lineage size unresolved.

**Most informative next question.** In independently identified animals, does the number of cells traced to the lineage change alongside the amount of marker RNA per traced cell? Measuring both across developmental stages would help separate altered molecular identity from changes in cell abundance. Establishing impaired inhibition would additionally require a functional readout. The present evidence does not establish a human SETD5-related inhibitory deficit.

## Scope and reading record

This consensus review was chosen for orientation on cortical interneuron development and function, with 003B as an application. It samples mammalian evidence, primarily mouse, through 27 December 2026. It does not attempt to catalog every SETD5 study or cover treatment.

Europe PMC searches combined cortical interneuron reviews, Dlx migration, Gad1/Gad2 regulation, single-cell diversification, human lineage tracing, VIP connectivity, neonatal GABA and Setd5 with inhibitory, GABAergic or parvalbumin terms. We prioritized experiments separating origin, marker expression and function, checked newer work and followed the Llorca and Deogracias review to the visual cortex circuit study. A Crossref search for Onoda, Setd5, carbon black and parvalbumin identified the journal record corresponding to the preprint, counted once.

We inspected relevant full-text sections for Llorca and Deogracias, Mayer, Pfeffer, Delgado, Pla, Moore and Burnett, including selected figure legends, the Moore supplement and the local analysis. Anderson, Kirmse, Kebede and Onoda were assessed from abstracts. The Pla supplemental images and Onoda full methods were unavailable for independent inspection. No new biological analysis was performed.
