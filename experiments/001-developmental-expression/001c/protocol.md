# 001C | Prenatal neural expression

Exploratory follow-up to 001B. Freeze the design before panel access. Test whether the same eight genes are detected broadly across supported prenatal populations and whether dispersion exceeds comparable genes. Absolute detection can reflect sequencing depth. No disease or causal inference.

## Coverage

Screen REF-001 primary normal nuclei and REF-002 brain cells separately. Preserve published donor labels, study, region, tissue, cell annotation, assay and suspension. Count labels with at least 30 observations and require three per population. Keep exact source weeks separate. Also report early (5–9 PCW) and late (10–14 PCW) first-trimester/early fetal windows for Braun and 15–19, 20–24, 25–29, 30–34 and 35–37 post-fertilization weeks for Velmeshev. These windows limit mixing across rapid developmental transitions while increasing replication. Exclude open-ended and postnatal stages. Never shift gestational ages into these windows. Check source overlap before any replication claim.

## Matching gate

Require a distinct study with documented donor independence, same stage window, chemistry and suspension, comparable regional and cell annotations, and complete raw libraries. Use GENCODE v44 longest spliced transcript per gene. Exclude the panel and non-protein-coding genes. Rank by Euclidean distance after dividing deviations by calipers (0.25 log2(CPM+1), 0.05 detection fraction, 20% of target length) on equal-population averages of donor medians, then Ensembl ID. Keep up to ten within all calipers, defer below five. Report reuse, repeat at 0.8× and 1.2× widths and compare breadth and tau against matched distributions. Matching variables are not outcomes of this comparison. Without independent matching data report expression only.

## Frozen count subset

The only exact-week support is in Ramos. Restrict retrieval to this cohort, which also supplies two adjacent supported bands. Keep all eligible named cell types. Sample separately per resolution, donor and population without replacement, up to 200 rows per draw using NumPy default_rng seeds 1 and 2. Hash sorted row indices before fetching counts. Reject incomplete or nonpositive raw libraries, nonintegral entries and CSR misalignment. Treat features outside raw/var as unavailable. Use full raw.X row sums across all deposited features. These are deposited-library CPM, potentially affected by source filtering.

Report donor-level fraction positive, pseudobulk CPM and library depth. Summarize medians, range, leave-one-label-out median bounds, breadth (fraction of cell types with median detection ≥5%, 10% primary and 20%) and tau (sum of 1 − median CPM / maximum, divided by types minus one, undefined at zero maximum or <2 types). Compare types within each window, without pooling. Repeat with the second draw and with marginal hypergeometric thinning to 250 counts (seed 3) on sufficiently deep primary rows, reapplying both gates. No significance tests. Exclude unknown cell types. Braun serves as a separate coverage screen given the full-library read cost of its dense, gene-blocked matrix.
Post hoc paired comparisons use all cell-type pairs within each window, require at least three shared labels and report within-label differences. These were added after seeing the population medians. design.json transcribes the frozen protocol settings for replay. For Braun, fractional PCW ages are grouped by completed week (floor) for the week screen. These are distinct from the REF-001 ordinal stage labels.
