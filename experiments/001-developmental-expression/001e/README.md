# Experiment 001E

[Findings](findings.md) · [Protocol](protocol.md) · [Provenance](provenance.md) · [Coverage](results/coverage.csv)

Stage A stopped for insufficient coverage. Run from this directory on Linux with CPython 3.12.14 and curl supporting --max-filesize on streaming responses. Use one process at a time with assertions enabled.

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python -m unittest
.venv/bin/python sources.py
.venv/bin/python inventory.py
sha256sum -c results/checksums.txt
```

The original ledger stays fixed. A new run writes only to ignored private/ for cached inputs and its local transfer ledger. Reuse that directory on interruption. A changed live index, version, block layout or hash may prevent fresh acquisition. Stop and review source drift in that case. Cached replay needs no network. Do not combine donors across studies.
