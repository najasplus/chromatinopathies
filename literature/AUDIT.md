# Literature evidence audit · 13 December 2026 UTC

**Both gates blocked.** Codex ran LEA and inspected selected primary records. No independent human adjudication occurred. Zero automated claims and zero human-reviewed passages in each audit. `which gh gitleaks ollama go` found no Ollama executable. `curl -sS http://127.0.0.1:11434/api/tags` failed with connection refused (exit 7). No model tag, semantic triage, approvals or gate override.

## Results

LEA counts distinct citation keys within each document. A PMID and DOI can denote the same paper. Access columns give the highest available tier per key. A retrieved body means some JATS paragraphs were available. Scope counts include headings and table rows. Nearby citations need separate judgment.

| Review | Passages | No inline | No candidate | Identities matched | Body | Abstract only | GEO | Metadata only |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| [Scoping](chromatinopathies-scoping-review-2026-12-12.md) | 244 | 157 | 63 | 63/63 | 21 | 32 | 9 | 1 |
| [SETD5](setd5-literature-review-2026-12-12.md) | 294 | 235 | 183 | 58/58 | 17 | 27 | 9 | 5 |

No detected identifier remained missing or mismatched in the snapshot. All seven scoping and 17 SETD5 distinct pairs in passages with one DOI and one PMID agreed with the DOI in the PMID record. This check cannot exclude an unrelated real citation, a missing reference or an invented claim. ClinGen contributes a heading only in each review. SETD5 case reports PMID 34169511 and 35132768 and their DOI counterparts yielded only metadata. Original full-text access statements remain historical.

## Corrections and limits

- **Scoping, reading list and CHD8.** PMID 25294932 identifies Sugathan et al. (2014), previously attributed to Cotney. GEO GSE61492 links the paper and both subseries. Assigned PRJNA261291 and SRP047226 specifically to GSE61487. Occupancy does not prove a direct expression effect. Distinguished Nava and Arboleda's 2023 online and 2024 issue dates (37115317).
- **Scoping, clinical claims.** Removed EP300 from the row supported by a CREBBP paper (7630403). Narrowed the diagnostic superiority claim to the authors' recommendation (41177913) and separate methylation study (34906459). Retained 67/400 and 26/60 from 41957673. The abstract did not establish the additional 21-person exclusion detail, so it was removed pending methods review.
- **SETD5, clinical inventory and text.** PMID 27375234 lists Szczałuba first, Kot third. DOI 10.1186/s12920-026-02469-5 lists Park first, Hwang later (43155639). Added local anchors for the seven variants in 996 cases (24680889), deletion comparison (25138099), variable expression (27375234, 28881385), cohort percentages (39603091) and survey (42468298). Qualified deterministic dosage and missense mechanism claims (42986477). The HGNC:25566 record led to the dated ClinGen assertion. Direct inspection confirmed the definitive gene–disease classification. The ARID1B curation separately describes haploinsufficiency.
- **SETD5, mechanisms and data.** Standardized Wang as first author (32442403). Retained the conflicting Sessa (31515109) and Wang conclusions and removed detailed assay equivalence pending methods review. Corrected the Tbx1 summary from untested to no detected interaction in that design (34050709). Added Gabellini's identifier (36613611). GEO links GSE103912 to the paper separately from the two GSE127060 subseries. Study-specific reuse conditions still apply.

## Independent review queue

1. **Clinical risk and notices.** Inspect corrections linked to PMIDs 24614070, 31595951 (31989177), 32109418 (34087165), 37704762 (37964131) and 41957673 (42288864). Correction records do not establish impact. Check corrected tables, denominators, cohort overlap, ascertainment and variant classes before relying on frequencies or diagnostic utility. Check version relationships for preprint flags on 31465303, 29900417, 43136505, 37704762, PMC12468740 and 34857762. A related preprint can trigger the flag on a journal record.
2. **Mechanistic claims.** Compare assay controls and constructs in 31515109, 32442403 and 42552398. Assess the leap from cell culture rescue (41993368) to human development. Test whether apparent convergence reflects design, cell composition or dosage. Keep timing and canalization exploratory.
3. **Coverage.** Review every passage, starting with unanchored SETD5 case reports, cancer and homologue paragraphs and the scoping review's specificity models. Check that each table cell and sentence has support. Inspect metadata-only reports, figures and supplements. Verify BioProject, SRA and EGA references separately. LEA does not resolve them independently. Use the [human workflow](../lea/README.md) on the exact chosen snapshot.

## Execution record

CPython 3.12.14, standard-library LEA (HTTP agent 0.1). Original main `6e54368aefb007f215fa9e6cd7614a85a12d7263923dae9b5c9b80d90fa7cf8b`. Corrected inputs and auditor at `32f176eb474daa103547d216e640750d17db63176568202ed2d3ecdd432e5a9c`. SHA-256 values below are over the exact Markdown bytes and LEA snapshot fingerprints respectively.

| Review | Original document | Corrected document | Offline audit |
| --- | --- | --- | --- |
| Scoping | `b081d9acc5af4f569ff4159c3dfbb5d1f334bf9159495543b9e0242d3a8d731b` | `a80f522cf77d02098cb62efc7f48ba2affe3fa97ea38e914d60a469cde7223c3` | `60742afc0b3b823152aedb85dbb9210eb50f0f20830efbf05599925fa56cb1e8` |
| SETD5 | `0e5f5d4668f4eb909aa32643ed1e720f4d0dcd242f81ada3b1f15bda4e1bdb74` | `5583ce9365b0650fed0952444542b8069fadc32c193586c5352ccac506d7a951` | `c1e8676bba405b44474f053712482152615e25322262c927b7e9ece6de73cfc9` |

The first loop ran on original main before this file existed. The next two ran at 32f176e. From the repository root, each LEA command returned 1 and wrote `audit.json` and `audit.md` under the indicated directory. Raw responses and detailed reports stay in the private working checkout. Preserve the cache for replay. A fresh retrieval can change timestamps, availability and fingerprints.

```bash
for f in literature/*.md; do date -u; python3 -m lea "$f" --cache .lea-cache --out "lea-output/base/${f##*/}" --gate; echo $?; date -u; done
for f in literature/*-2026-12-12.md; do (date -u; python3 -m lea "$f" --cache .lea-cache --out "lea-output/final/${f##*/}" --gate; echo $?; date -u) & done; wait
for f in literature/*-2026-12-12.md; do date -u; python3 -m lea "$f" --cache .lea-cache --out "lea-output/snapshot/${f##*/}" --offline --gate; echo $?; date -u; done
```

At 20:11:16 the sandbox denied network operations (Errno 1). All 63 and 27 original keys were unresolved. Retried outside that restriction using the first loop with `base` replaced by `online`. That sequential run (20:11:24–20:21:01) spanned edits and is excluded from the comparison. During retrieval, temporary Python helpers called LEA's `resolve` with `Snapshot(".lea-cache", timeout=35)` across candidate keys (five workers and a three-worker SETD5 pass). Selected timeout and notice checks used 50 seconds. Source checks included Europe PMC, Crossref, GEO and ClinGen. Failures included read timeouts and HTTP 500. No failed response was treated as evidence of fabrication.

For a clean baseline, ran the following in a sibling clone of main at 20:19:46–47.

```bash
for f in literature/*.md; do date -u; python3 -m lea "$f" --offline --cache ../chromatinopathies/.lea-cache --out "../chromatinopathies/lea-output/original/${f##*/}" --gate; echo $?; date -u; done
```

Original scoping had 241 passages, 61 without candidates, 62/63 matched (ClinGen unresolved). Original SETD5 had 295 passages, 253 without candidates, 27/27 detected keys matched but all 30 distinct space-separated PMIDs were missed. The parser now recognizes plain and bold numbers. The resolver checks the exact ClinGen permalink and heading, including the version suffix.

The corrected offline snapshot ran at 20:19:23–25. It contained 91 and 93 successful request records with 17 and seven missing JATS responses respectively, including repeated URLs across identifiers. Successful responses span 20:11:41–20:19:13. Offline misses differ from live errors and therefore change fingerprints.

Replayed from the fresh checkout at 20:21 UTC. Both offline fingerprints matched.

```bash
for f in literature/*-2026-12-12.md; do python3 -m lea "$f" --offline --cache ../chromatinopathies/.lea-cache --out "lea-output/replay/${f##*/}" --gate; echo $?; done
```

### Live retrieval with the shared cache

Both corrected runs started at 20:18:37. Identity, access tiers and gate outcomes agree with the offline snapshot. All remaining failures concerned Europe PMC fullTextXML.

| Review | End UTC | HTTP 200 | HTTP 500 | Read timeout | Live audit SHA-256 |
| --- | --- | ---: | ---: | ---: | --- |
| Scoping | 20:22:37 | 91 | 3 | 14 | `3c21aa319fd09c1748b38fd1520a809457735554f3105ef6611ebfdb2cd58ed5` |
| SETD5 | 20:20:11 | 93 | 4 | 3 | `18f70e00793b8c8000b67254921601293224e67ae0771bb68fb4891579756b11` |

Missing bodies by PMID, deduplicating DOI retries, were 25184531, 20711175, 24680889, 31465303, 41177913, 25138099, 38528056, 12807965, 22726846, 25294932, 23746550, 31595951, 32109418 and 26119816 for scoping, and 24680889, 25138099, 32442403 and 27864380 for SETD5.
