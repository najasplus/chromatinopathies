# 003A · independent checks of published summaries

Exploratory plan recorded 2026-12-20 after reading the paper, workbook headers, some rows and the earlier [assessment](../../literature/003a-2026-12-20.md), before computing the following summaries. No confirmatory inference. Each profile is a target × state contrast from pooled technical material. No biological resampling or independent-pair tests.

1. Reproduce the earlier balanced signed Pearson contrast with arithmetic means. Show all states, exclude iGABA, restrict to iGLUT ages, leave out each target, and compare SETD5 with peers. Check whether mature iGLUT has the largest within-state mean on both balanced and available panels. This measures density by mean signed correlation, without recreating network edges.
2. Count unique genes in Data 1-C/D per state and their overlap with day 21, ignoring direction and then requiring sign agreement. Check Data 1-B for SETD5 and all targets at adjusted P < 0.05, heterogeneity P > 0.05 and four concordant signs. Report any incomplete denominator.
3. Inspect Fig2_C for complete 2–5 target subsets of the common nine. Compare mean reported convergence proportions and count combinations before interpreting rankings. Do not equate this with the all-nine ratio.
4. Only if the reported correlation matrix is consistent with a common inner-product representation, consider a standardized-vector centering diagnostic. Otherwise stop. No reconstruction of original gene effects.

Run from repository root with Python 3.12 standard library only, no randomness. Use the [manifest](../../literature/003a-2026-12-20.sources.tsv) to obtain the two original workbooks in the indicated ignored directory. Run python3 experiments/003a-novelty/check.py and compare stdout to [results](results.txt). Base revision 8628bf8936554b211c892faf049e0b036a821e610f7e6aaef6102deb93948727 plus these files.

## Exploratory additions after steps 1–3

The balanced matrix passed the Cholesky check. Treat it as a Gram matrix of abstract unit vectors, without assuming observed genes are identical. Center each vector on its state's nine-target mean and renormalize. This has the same direction as subtraction of the other eight. Calculate same-target cosine across all six pairs and the iGLUT pair, plus SETD5's six pair values and leave-one-state-out means. A large score driven by one pair is weak support for recurrence. This diagnostic cannot exclude self transcripts or recover gene-level coefficients. The centered vectors sum to zero before renormalization, so mismatches are dependent. No null test.

The unique-label assertion failed on numeric workbook identifiers. Keep all rows for totals and exclude digit-only labels from overlap. Compare both the literal prop.converge column and n_fdr divided by nDEGs because the plot describes a ratio and the column names are ambiguous. This is a reconstruction, not an author-confirmed mapping.

After inspecting the SETD5 hits, cross-reference their signs against every reported peer row in Data 1-B and the pooled gene lists in 1-C/D. This is post hoc. Pooled lists include SETD5, and missing peer rows are uninformative.
