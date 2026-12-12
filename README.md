# chromatinopathies
Virtual lab for research on chromatinopathies

## Literature Evidence Auditor

The auditor maps scientific review passages to citations, retrieves public evidence, and writes
a traceable audit. Python 3.10+ is sufficient for citation and source checks.

```bash
python3 -m lea literature/chromatinopathies-scoping-review-2026-12-12.md
```

Add `--ollama-model YOUR_INSTALLED_MODEL_TAG` to decompose passages into atomic claims and
generate preliminary evidence assessments with an installed local Ollama model. Results appear
in `lea-output/audit.md` and `lea-output/audit.json`. [Auditor guide](lea/README.md)
