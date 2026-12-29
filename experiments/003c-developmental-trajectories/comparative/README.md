# 003C comparative follow-up · Cortical composition across Mouseome models

**29 December 2026 · Executed exploratory secondary analysis · AI-assisted, awaiting human review.** [Analysis plan](plan.md) · [Study design](design.tsv) · [All sample summaries](composition.tsv) · [Adjusted estimates](adjusted.tsv) · [Run log](run.log)

**Kdm6b most clearly reproduced the four directions seen in Setd5 among the three histone modifiers.** At E14.5 the mean radial-glia share was 30.55% in Kdm6b versus 16.86% in WT. The cortical plate accounted for 32.90% versus 48.73%. All four directions held in each sex and after removing any single sample or multiplex. Kdm6b and WT shared no multiplex, so genotype and batch cannot be separated directly.

Across all 11 models, the mean share of radial glia was higher and the cortical-plate share lower than WT. This includes the comparison models. The shared WT baseline, compositional constraint and batch structure mean that this pattern alone cannot establish chromatinopathy specificity or a developmental delay. MGE interneurons differed in direction across the models.

![Differences from WT in percentage points at E14.5 and P14](comparison.svg)

### Which models resemble Setd5 at E14.5?

Values are mutant minus WT in percentage points, giving each sample equal weight. The last column asks whether **all four** directions match Setd5 and persist after deleting any one sample or multiplex from the unadjusted comparison. It does not measure significance.

| Model | Radial glia | Cortical plate | Intermediate progenitors | MGE interneurons | Persistent match |
| --- | ---: | ---: | ---: | ---: | --- |
| Setd5 | +6.46 | −7.07 | +1.75 | −2.28 | Reference |
| Ash1l | +1.30 | −4.89 | +0.46 | +1.15 | No |
| Kdm6b | +13.69 | −15.83 | +1.78 | −2.10 | Yes |
| Kmt5b | +5.67 | −3.04 | +1.17 | −2.89 | No |
| Wac | +1.82 | −8.57 | +0.75 | +3.25 | No |
| Hnrnpu | +9.28 | −13.82 | +1.83 | −0.90 | Yes |

**Kmt5b** matched all four signs initially. The cortical-plate difference could reverse when one multiplex was omitted. **Ash1l and Wac** had higher mean MGE shares than WT. The Wac difference survived individual sample and multiplex deletions.

**Hnrnpu** had the strongest direct batch coverage. It alone had at least three samples per arm in shared E14.5 multiplexes (four per arm across two batches). Its sex- and multiplex-adjusted direct differences were +10.35 points for radial glia, −13.62 for cortical plate, +1.01 for intermediate progenitors and −0.70 for MGE interneurons. The first three retained direction after individual multiplex deletions. The MGE estimate ranged from −1.58 to +0.19 and the unadjusted female and male contrasts differed in sign (+2.30 and −4.09). A common inhibitory phenotype remains uncertain.

![E14.5 sample distributions](samples_E14.svg)

### What the batch checks show

All three histone modifiers lacked direct WT multiplex overlap at E14.5. Indirect estimates use all genotypes and require a common additive sex effect and common additive multiplex effects across genotypes. In that model Kdm6b retained +13.54 points for radial glia and −14.61 for cortical plate. Even after dropping one batch or one other genotype, all four Kdm6b contrasts retained their signs. This sensitivity check cannot rule out genotype-dependent capture or litter effects.

The apparent common direction has exceptions under other specifications. For example, male Ptchd1 had +6.23 points for radial glia versus male WT, while its direct adjusted contrast was −0.57. Only one male sample per arm was in a shared multiplex. Inspect the [design table](design.tsv) alongside each fit. A contrast can be estimable yet rely on a single shared batch.

### P14 oligodendrocyte lineage

Every model had a lower unadjusted mean OPC share than its WT comparison. In the all-genotype fit, the sign reversed for Hnrnpu, Kdm6b, Trip12 and Usp7. Among histone modifiers, Kmt5b showed a lower OPC share (−1.86 points) and a higher post-mitotic oligodendrocyte share (+0.58), whereas Setd5 was lower in both. The pre-myelinating Kmt5b contrast was close to zero (−0.02). No model had three samples per arm in shared P14 batches. These results cannot establish accelerated maturation, cell loss or a common myelination phenotype.

![P14 sample distributions](samples_P14.svg)

### Scope, controls and reproducibility

The [Schwarz et al. supplementary notes and discussion](https://pmc.ncbi.nlm.nih.gov/articles/PMC13441911/#MOESM1) identify Ash1l, Kdm6b and Kmt5b as histone modifiers and Cul3, Trip12 and Usp7 as ubiquitin-related genes. We include Wac and Hnrnpu as broader regulatory candidates. These are working comparisons within an ASD mouse panel. The grouping does not assign clinical diagnoses. Bckdk is homozygous and Ptchd1 is male hemizygous. Remaining genotypes are heterozygous. Ptchd1 uses male WT for summary and direct estimates. All-genotype fits retain both sexes with a sex term.

We reused the [validated observation labels and GEO sample matches](../followup/README.md) for all 215 cortical samples. The [comparative plan](https://github.com/najasplus/chromatinopathies/commit/6122bb8d4acaf947c5bf2fa569795e87bb4ce3799e974784cf226af3f628888b) followed prior knowledge of the article and pooled summaries. P4 contributes only its 69-sample design because the reason for omitting two Kmt5b samples from the published count table remains unknown. E14.5 and P14 contribute 72 and 74 samples. No new biological downloads, animal independence assumptions, trajectory fits or significance tests.

- **composition.tsv** includes all 12 E14.5 and 26 P14 labels. Denominators are all annotated nuclei in each sample. Pooled percentages weight nuclei equally. Sample means weight samples equally. Zero counts are retained. The deletion ranges are sensitivity measures.
- **adjusted.tsv** uses the prior contrast estimability check. Direct fits use only the genotype and WT. All-model fits use the complete stage. Ranges omit failed fits. NA marks unavailable values. **design.tsv** counts failures, including refits when the original contrast was already nonestimable. Its WT and mutant counts describe the direct comparison even in the all-model rows.
- An independent calculation from the observation cache removed nuisance effects from each genotype indicator by singular value decomposition. All 418 unadjusted and 418 all-model contrasts agreed to the reported precision. All 294 direct estimates and 124 nonestimable cases agreed. Every original Setd5 summary, design and fit field reproduced.

After the [parent sample replay](../followup/README.md), from this directory run the following using the same temporary workspace and Python environment. Only aggregate outputs are published.

```bash
python run.py
sha256sum -c checksums.sha256
```
