# Evidence audit · cortical inhibitory neurons · 27 December 2026 UTC

[Review](inhibitory-neurons-2026-12-27.md) · **Blocked pending independent human review.** Identity matching cannot establish scientific support. No independent dispositions were supplied. No semantic triage ran. Ollama was absent and the loopback tags request failed with exit 7.

## Snapshot and reproduction

LEA at repository revision `f1014f18d20d8b3ae4d0e5446152df26679da98c7c96b4eab6bdded747cef620`. Search, retrieval and runs on 27 December 2026 UTC. Source requests were primed with LEA's Snapshot and resolve functions. From the repository root, each command below exited 1 and produced both reports.

```sh
review=literature/inhibitory-neurons-2026-12-27.md
python3 -m lea "$review" --cache .lea-cache --out lea-output/inhib-1 --gate
python3 -m lea "$review" --cache .lea-cache --out lea-output/inhib-2 --gate
python3 -m lea "$review" --cache .lea-cache --out lea-output/inhib-replay --offline --gate
```

- First draft fingerprint `6081e414448bb1a69dacc395b8384b06ae2960784eb1620a68a90c4f213ca7e5`
- Final Markdown SHA-256 `bfc306192dd45e090cd4d2fc33a59ecf692632ad564c0158077b7545148ecca9`
- Final online fingerprint `3c8e5cb2afea4b5f0ec84b8824ec36e656a2f35a1ad23b39f0e7f5b862ae61da`
- Final online JSON SHA-256 `eb5b934d3a94cf3e481c3a67291b112ac3cf358a6ea5d558825741f5d4f6cb9e`
- Offline fingerprint `27d8ffdff1c03a3be296369cca7255970a8dd3995aa235e8dd667e3057009303`

Both final runs matched all 12 citation identities, with five body texts, six abstracts and one GEO record. Of 61 candidate passages, 35 lacked inline citations and 22 had no citation candidate. These include headings, interpretation, local analysis links and search notes. Zero automated claims and zero human-reviewed passages. Review all 61 passages for claim coverage and attribution before sign-off. Raw reports and cached evidence remain local in ignored directories.

## Manual checks and remaining gaps

- Reviewed JSON and Markdown. Added inline citations and clarified neonatal physiology. LEA could not resolve the spreadsheet URL, so the final text identifies Supplemental Sheet 2 under the Moore PMID. Checked the article attachment name, the [snapshot](../experiments/003b-mouse-perturbation/snapshot.tsv) sheet3 hash and the top20ClusterMarkers tab. The two Dlx genes occur in clusters 3 and 6. The 003B proportions and overlapping classifications come from linked repository results, beyond GEO metadata coverage.
- Europe PMC XML requests for Pla and Delgado returned HTTP 500 on retry. We inspected full-text sections separately via PMC HTML. Offline replay differs only in the two sources' request and note fields and the resulting fingerprint because unsuccessful downloads were absent from the cache. Use the exact online JSON for adjudication. Pla Figure 4 and the authors' description of supplementary Figure 3 support the distinction between marker and reporter density. The latter images were unavailable. Recheck original figures and variable penetrance before interpreting the comparison quantitatively.
- Mayer's preprint flag reflects the linked PPR25208 record. The cited PMID is the 2018 Nature article. No correction or retraction flag was returned for the final records. The Crossref journal record for Onoda was absent from Europe PMC. Publisher access returned 503. Check the full text for group sizes, litter effects and interaction tests before inferring an exposure interaction. The preprint was counted with the article.
- Check cell classification in Burnett supplementary legend S7, age and species extrapolation, and independence of the four presumed mouse samples. A difference in marker prevalence cannot by itself establish functional impairment.
