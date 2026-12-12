"""Run the Literature Evidence Auditor using Python's standard library."""

import argparse
import html
import json
from pathlib import Path
import tempfile

from .audit import Ollama, audit
from .sources import Snapshot


def md(value):
    """Render untrusted Markdown or model output as literal report text."""
    text = html.escape(str(value).replace("\n", " "), quote=False)
    for symbol in "\\`*_{}[]|":
        text = text.replace(symbol, "\\" + symbol)
    return text


def markdown_report(report):
    summary = report["summary"]
    lines = ["# Literature evidence audit", "",
             f"- Review · {md(report['review_file'])}",
             f"- Audit fingerprint · `{report['audit_sha256']}`",
             f"- Gate · **{report['gate']['status']}**",
             f"- Candidate passages · {summary['units']}",
             f"- Passages without citation candidates · {summary['units_without_citation_candidates']}",
             f"- Automated claims · {summary['automated_claims']}",
             f"- Human-reviewed passages · {summary['human_reviewed_units']}",
             f"- Semantic reviewer · {md(report['automated_reviewer'] or 'disabled')}",
             "", "## Gate findings", ""]
    lines.extend(f"- {md(issue)}" for issue in report["gate"]["issues"])
    if not report["gate"]["issues"]:
        lines.append("All passages have valid human dispositions for this audit.")
    lines.extend(["", "## Claims and candidate passages", ""])
    for unit in report["units"]:
        start, end = unit["lines"]
        lines.extend([f"### {unit['id']} · lines {start}–{end} · {md(unit['section'])}", "",
                      f"> {md(unit['text_with_identifiers'])}", "",
                      f"- Automated status · {md(unit['status'])}"])
        if unit["citations"]:
            lines.append(f"- Inline citations · {md(', '.join(unit['citations']))}")
        if unit["nearby_citations"]:
            lines.append(f"- Nearby candidate citations · {md(', '.join(unit['nearby_citations']))}")
        if not (unit["citations"] or unit["nearby_citations"]):
            lines.append("- No citation candidate found.")
        if unit.get("reviewer_error"):
            lines.append(f"- Reviewer error · {md(unit['reviewer_error'])}")
        for claim in unit["claims"]:
            lines.append(f"- Claim · {md(claim['claim'])}")
            for item in claim["assessments"]:
                lines.append(f"  - {md(item['source'])} · **{md(item['relation'])}**. {md(item['reason'])}")
                for evidence in item["evidence"]:
                    lines.append(f"    - “{md(evidence['quote'])}” ({md(evidence['tier'])}, "
                                 f"{md(evidence['location'])}, {evidence['passage']})")
            if not claim["assessments"]:
                lines.append("  - No retrieved source excerpts for assessment.")
        if not unit["claims"]:
            for item in unit["passage_candidates"]:
                lines.append(f"- Suggested passages in JSON · {md(item['source'])} "
                             f"({', '.join(item['passages'])})")
        if "human_review" in unit:
            decision = unit["human_review"]
            lines.append(f"- Human disposition · {md(decision['disposition'])}. {md(decision['reason'])}")
            for claim in decision["claims"]:
                refs = ", ".join(f"{e['source']} {e['passage']}" for e in claim["evidence"])
                lines.append(f"  - {md(claim['claim'])} ({md(refs)})")
        lines.append("")
    lines.extend(["## Sources", ""])
    for key, source in report["sources"].items():
        lines.append(f"- **{md(key)}** · {md(source['identity'])} "
                     f"· {md(source['metadata'].get('title') or 'title unavailable')}")
        if source["flags"]:
            lines.append(f"  - Publication notices · {md(', '.join(source['flags']))}")
        for note in source["notes"]:
            lines.append(f"  - {md(note)}")
        for request in source["requests"]:
            if "sha256" in request:
                lines.append(f"  - <{request['url']}> · HTTP {request['status']} "
                             f"· {request['retrieved_at']} · SHA-256 `{request['sha256']}`")
    return "\n".join(lines) + "\n"


def write_atomic(path, content):
    with tempfile.NamedTemporaryFile(mode="w", encoding="utf-8", dir=path.parent, delete=False) as handle:
        handle.write(content)
    Path(handle.name).replace(path)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("review", type=Path, help="UTF-8 Markdown review")
    parser.add_argument("--out", type=Path, default=Path("lea-output"), help="Report directory")
    parser.add_argument("--cache", type=Path, default=Path(".lea-cache"), help="Response snapshot")
    retrieval = parser.add_mutually_exclusive_group()
    retrieval.add_argument("--offline", action="store_true", help="Replay cached responses only")
    retrieval.add_argument("--refresh", action="store_true", help="Fetch fresh responses")
    parser.add_argument("--ollama-model", help="Optional installed local Ollama model tag")
    parser.add_argument("--human-review", type=Path, help="Independently authored human review JSON")
    parser.add_argument("--gate", action="store_true", help="Exit 1 when the audit is blocked")
    args = parser.parse_args(argv)
    try:
        # Read bytes so the report fingerprint preserves exact line endings and UTF-8 bytes.
        review = args.review.read_bytes().decode("utf-8")
        approvals = json.loads(args.human_review.read_text(encoding="utf-8")) if args.human_review else None
        snapshot = Snapshot(args.cache, offline=args.offline, refresh=args.refresh)
        reviewer = Ollama(args.ollama_model, snapshot) if args.ollama_model else None
        report = audit(review, snapshot, reviewer=reviewer, approvals=approvals)
        report["review_file"] = str(args.review)
        args.out.mkdir(parents=True, exist_ok=True)
        json_report = json.dumps(report, ensure_ascii=False, indent=2) + "\n"
        write_atomic(args.out / "audit.json", json_report)
        write_atomic(args.out / "audit.md", markdown_report(report))
    except (OSError, ValueError) as error:
        parser.exit(2, f"lea: {error}\n")
    print(f"{report['summary']['units']} candidate passages. Gate {report['gate']['status']}. "
          f"Reports in {args.out.resolve()}")
    return int(args.gate and report["gate"]["status"] != "passed")


if __name__ == "__main__":
    raise SystemExit(main())
