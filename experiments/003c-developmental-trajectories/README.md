# 003C · Developmental trajectories

[Findings](findings.md) · [Protocol](protocol.md) · [Source audit](provenance.md) · [Literature](literature-evidence.md) · [Results](results/) · [Run log](run.log)

[Comparative analysis](comparative/README.md) · Sample-level composition across all eleven Mouseome models.

[Sample-level follow-up](followup/README.md) · E14.5 sensitivity to sample weighting and batch, plus P4 count reconciliation.

Stage A and the descriptive Mouseome component of Stage B ran on 27 December 2026. Sessa S4C was inaccessible. Cortical P4 failed total reconciliation. The shared-multiplex rule blocked C–F. No animal-level genotype inference was attempted.

## Reproduce the numerical results

Use Linux with CPython 3.12.14 and the pinned dependencies. From the repository root, copy the study outside Git. Keep the parent cache private.

```bash
work=$(mktemp -d)
cp -R experiments/003c-developmental-trajectories "$work/study"
cd "$work/study"
python -m venv .venv
source .venv/bin/activate
python -m pip install -r environment.lock
timeout 1800 python src/acquire.py samples features soft xml aws awsFig awsInfo
python src/run.py
sha256sum -c checksums.sha256
```

The acquisition script records replay attempts in reacquisition.tsv, leaving the original snapshot unchanged. Run one writer at a time. An interrupted or failed request requires checking its cache and accounting for its full cap before a retry with a new key. The analysis checks the original input hashes and stops on drift. Updated network responses, including XML, may require the original cached version. To replay from cache, preserve ../cache/KEY/body for each configured source and skip acquisition. The recorded replay used the cached inputs.

Table numbers in results refer to the author's Supplementary Data Tables. E14.5 and e14 denote the same stage. CB_P4 denotes cerebellum. Read the [gate log](results/gate_log.tsv) before using any group summaries. The tests cover executed stages only. They check the design failure, published positive controls, selected row, quarantine, shared feature count, fractions and ledger. They cannot establish biological validity.
