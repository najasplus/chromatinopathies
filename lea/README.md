# Literature Evidence Auditor

LEA audits claims in a Markdown review against cited sources. It records source identity,
source access, automated judgments, and independent human review in the same report.

## Run an audit

From the repository root, use Python 3.10 or later.

```bash
python3 -m lea literature/chromatinopathies-scoping-review-2026-12-12.md \
  --cache .lea-cache --out lea-output
```

This run identifies candidate passages and citations, resolves sources, and selects passages
for inspection. For atomized claims and semantic triage, run with Ollama listening on
`127.0.0.1:11434` and pass an installed local model tag. Model selection is explicit. The
auditor sends review text and retrieved excerpts to the loopback service.

```bash
python3 -m lea path/to/review.md --ollama-model YOUR_INSTALLED_MODEL_TAG
```

[Ollama chat API](https://docs.ollama.com/api/chat)

The Markdown report is the reading view. The JSON report includes original review blocks,
line ranges, claim anchors, candidate citations, exact source excerpts and locations,
automated and human decisions, source request URLs and retrieval times, and content hashes.
An uncited sentence stays visible. Citations from other sentences in the same paragraph are
marked as nearby and require an explicit scope judgment.

### Sources and evidence

- **PMID and PMCID** are matched to exact Europe PMC records. The resolver fetches JATS
  body paragraphs when accessible and records abstract access separately.
  [Europe PMC REST API](https://dev.europepmc.org/RestfulWebService)
- **DOI** is checked against Crossref and Europe PMC. A bibliographic record can establish
  publication identity. [Crossref REST API](https://www.crossref.org/documentation/retrieve-metadata/rest-api/)
- **GEO Series** records are checked against the exact Series accession in NCBI SOFT metadata.
  Dataset metadata can support claims about deposited data. [NCBI GEO data access](https://www.ncbi.nlm.nih.gov/geo/info/download.html)

The audit records zero-result searches, identifier mismatches, competing records, provider
errors and known publication notices. A zero-result lookup is a reason to investigate possible
citation fabrication. Publication notices can be incomplete or delayed.

### Reproduce a run

Keep the input review, the cache directory, and the LEA source version. Rerun with the
same options and `--offline` to replay cached source and model responses without network or
model calls. Model responses are keyed by the exact prompt, evidence and model tag. Cached
provider response hashes are checked on replay. A cache miss is reported as an evidence gap.
Use `--refresh` to fetch new responses. A new retrieval timestamp, changed evidence, or
changed judgments can require new human review. Keep snapshots in a location appropriate
for the source licenses and any private review text they contain.

## Independently adjudicate a claim

For each candidate passage, check that its factual assertions were found and split correctly.
Confirm citation scope, read the cited study in context, and check the claim's population,
sample, study design, outcome, effect direction, causal language, and qualifications. Use
`audit.json` to locate source and passage IDs. A ranked excerpt shows where to look. A
verbatim match establishes provenance for the excerpt.

Record the disposition in a human-authored JSON file. This illustrative record covers one
unit. Use exact values from the actual report.

```json
{
  "audit_sha256": "<audit fingerprint>",
  "reviewer": "<reviewer name or lab ID>",
  "units": {
    "U0001": {
      "coverage_checked": true,
      "disposition": "verified",
      "reason": "The Results passage reports this outcome for the stated population.",
      "claims": [
        {
          "claim": "Ten participants completed follow-up.",
          "evidence": [
            {
              "source": "pmid:123",
              "passage": "P0004",
              "quote": "Ten participants completed follow-up."
            }
          ]
        }
      ]
    }
  }
}
```

Use `nonfactual` with an empty claims list for passages with no verifiable assertion. Record
`unsupported`, `contradicted`, `needs_qualification`, `insufficient_evidence`, or
`unresolved` when the review requires revision or additional evidence. Verified claims
need quoted evidence from a resolved source associated with the passage. The reviewer
attests to claim coverage and scientific judgment.

### Use the gate

```bash
python3 -m lea path/to/review.md --offline --cache .lea-cache \
  --human-review independent-review.json --gate
```

Repeat the model option from the initial audit if one was used. The gate exits 0 when all
passages have passing human dispositions and citation identities are resolved. It exits 1 for blocked audits and 2 for input or I/O errors. Reports are written for blocked audits.
A CI job should obtain adjudication from a trusted review or protected branch. The JSON
file records attribution and exact reviewed inputs. Repository permissions establish who
can submit that adjudication.

## Coverage limits

- The parser treats sentences, headings and table rows as candidate passages. It handles inline links,
  reference links, common numbered citation forms and explicit identifiers. Author–year
  styles without explicit identifiers, title-only citations and unsupported source URLs
  require manual handling. Space-separated PMIDs, including bold numbers, are supported.
- For canonical ClinGen gene-validity assertion URLs LEA checks the exact embedded link
  and retrieves the gene–disease heading only. Review classification and mechanism
  directly in the curation. Other URL formats remain manual.
- Triage sees a ranked subset of accessible paragraphs and can miss decisive context.
  Figures, tables within cited papers, supplemental files, publisher-only full text and
  experimental data require further inspection.
- Automated support, contradiction, overinterpretation and missing qualifications are
  preliminary judgments. An abstract-only support candidate remains provisional. Evaluate
  performance against independently adjudicated claims before using triage scores to
  prioritize a larger corpus.

Run the fixture tests with `python3 -m unittest discover -s tests -v`.
