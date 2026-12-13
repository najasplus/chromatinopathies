import base64
from hashlib import sha256
from io import BytesIO
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch
from urllib.parse import parse_qs, urlsplit

from lea.__main__ import main
from lea.audit import Ollama, audit
from lea.markdown import candidates, identifier
from lea.sources import RetrievalError, Snapshot, resolve

ARTICLE = b"""<article article-type="research-article">
<front><article-meta><article-id pub-id-type="pmc">123</article-id></article-meta></front>
<body><sec><title>Results</title><p>In mice, treatment reduced marker levels in four animals.</p>
<p>The study did not measure survival.</p></sec></body>
<back><ref-list><ref><p>Unrelated citation text.</p></ref></ref-list></back>
</article>"""
ROW = {
    "source": "MED", "id": "91", "pmid": "91", "title": "Animal marker study",
    "pmcid": "PMC123", "doi": "10.4321/marker", "pubType": "Journal Article",
    "pubYear": "2023", "abstractText": "<p>Observed changes in mice.</p>",
}
URL = "https://pubmed.ncbi.nlm.nih.gov/91/"


class PublicFixture:
    """Synthetic provider records exercise exact-identifier and provenance handling."""

    def __init__(self, row=ROW):
        self.row = row

    def fetch(self, url, requests):
        path = urlsplit(url).path
        if path.endswith("/search"):
            query = parse_qs(urlsplit(url).query)["query"][0]
            match = any(key in query for key in ("EXT_ID:91 ", "PMCID:PMC123", "10.4321/marker"))
            data = {"resultList": {"result": [self.row] if match else []}}
            raw = json.dumps(data).encode()
        elif path.endswith("/PMC123/fullTextXML"):
            raw = ARTICLE
        elif "/works/" in path:
            raw = json.dumps({"message": {"DOI": "10.4321/marker", "title": ["Animal marker study"]}}).encode()
        elif path.endswith("/acc.cgi"):
            raw = b"^SERIES = GSE1\n!Series_geo_accession = GSE1\n!Series_title = Mouse samples"
        else:
            raise AssertionError(url)
        requests.append({"url": url, "status": 200, "sha256": sha256(raw).hexdigest(),
                         "retrieved_at": "2020-01-01T00:00:00+00:00"})
        return raw


class MarkdownTests(unittest.TestCase):
    def test_inventory_pmids(self):
        units, refs = candidates("| Study | PMID 91, PMID **92** |\n\nPMID 93abc is malformed.")
        self.assertEqual(set(refs), {"pmid:91", "pmid:92"})
        self.assertEqual(units[0]["citations"], ["pmid:91", "pmid:92"])

    def test_sentences_and_citation_scope(self):
        units, refs = candidates(
            f"An uncited opening. The study measured a marker. ([PMID:91]({URL})) "
            "An interpretation follows.\n\n"
            "| Group | Result |\n|---|---|\n| Mice | Signal from [1] |\n\n"
            "## References\n\n[1] PMID:91\n"
        )
        self.assertEqual(len(units), 5)
        self.assertEqual(units[0]["nearby_citations"], ["pmid:91"])
        self.assertEqual(units[1]["citations"], ["pmid:91"])
        self.assertEqual(units[2]["citations"], [])
        self.assertEqual(units[-1]["citations"], ["pmid:91"])
        self.assertEqual(units[-1]["table_header"], "| Group | Result |")
        self.assertEqual(set(refs), {"pmid:91"})

    def test_citation_conflicts_do_not_disappear(self):
        _, refs = candidates(f"Observation [PMID:92]({URL}).")
        self.assertIn("unresolved:label-pmid:92", refs)
        self.assertIn("pmid:91", refs)

    def test_link_text_and_doi_parentheses(self):
        units, refs = candidates("[The temperature fell](https://doi.org/10.4321/item(42)).")
        self.assertIn("The temperature fell", units[0]["text_with_identifiers"])
        self.assertIn("doi:10.4321/item(42)", refs)
        self.assertEqual(identifier("doi:10.4321/item(42))."), "doi:10.4321/item(42)")

    def test_fenced_example_is_ignored(self):
        units, refs = candidates("```\nFake assertion [9].\n```\nA claim remains.")
        self.assertEqual(len(units), 1)
        self.assertEqual(refs, {})

    def test_heading_claim_is_kept(self):
        units, _ = candidates("# The drug increased survival\n\nA claim remains.")
        self.assertEqual(units[0]["text"], "The drug increased survival")
        self.assertEqual(units[0]["lines"], [1, 1])


class SourceTests(unittest.TestCase):
    def test_clingen_requires_exact_assertion(self):
        url = ("https://search.clinicalgenome.org/kb/gene-validity/"
               "CGGV%3Aassertion_d487e6c4-9727-4315-90a2-11338128a8e5")
        with patch.object(PublicFixture, "fetch") as fetch:
            fetch.return_value = (f'<input type="hidden" name="link" value="{url}">'
                                  '<h3 class="modal">Other</h3><h3>GENE - condition</h3>').encode()
            source = resolve("url:" + url, [url], PublicFixture())
            self.assertEqual(source["identity"], "verified")
            self.assertEqual(source["metadata"]["title"], "GENE - condition")
            other = url[:-1] + "6"
            self.assertEqual(resolve("url:" + other, [other], PublicFixture())["identity"],
                             "unresolved")
            version = url + "-2023-07-27T180000.000Z"
            fetch.return_value = fetch.return_value.replace(url.encode(), version.encode())
            self.assertEqual(resolve("url:" + version, [], PublicFixture())["identity"], "verified")
            self.assertEqual(resolve("url:" + url, [], PublicFixture())["identity"], "unresolved")
            fetch.reset_mock()
            resolve("url:" + url + "?redirect", [], PublicFixture())
            fetch.assert_not_called()

    def test_crossref_and_europe_pmc_exact_identity_and_provenance(self):
        for key in ("pmid:91", "pmc:PMC123", "doi:10.4321/marker"):
            with self.subTest(key=key):
                source = resolve(key, [], PublicFixture())
                self.assertEqual(source["identity"], "verified")
                self.assertTrue(all(len(item["sha256"]) == 64 for item in source["requests"]))
                full = [passage for passage in source["passages"] if passage["tier"] == "full_text"]
                self.assertEqual(len(full), 2)
                self.assertIn("Results", full[0]["location"])
                self.assertFalse(any("Unrelated citation" in passage["text"] for passage in full))

    def test_missing_and_wrong_identity(self):
        absent = resolve("pmid:999", [], PublicFixture())
        self.assertEqual(absent["identity"], "not_found_in_selected_services")
        self.assertIn("zero records", " ".join(absent["notes"]))
        source = resolve("pmid:91", [], PublicFixture({**ROW, "id": "92"}))
        self.assertEqual(source["identity"], "identifier_mismatch")
        self.assertFalse(source["passages"])

    def test_geo_does_not_inherit_publication_identity(self):
        source = resolve("geo:GSE1", [], PublicFixture())
        self.assertEqual(source["identity"], "verified")
        self.assertTrue(all(p["tier"] == "dataset_record" for p in source["passages"]))
        self.assertEqual(resolve("geo:GSE2", [], PublicFixture())["identity"], "unresolved")

    def test_snapshot_replay_and_tamper_detection(self):
        url = "https://example.test/public"
        raw = b"snapshot"
        record = {"url": url, "status": 200, "sha256": sha256(raw).hexdigest(),
                  "body": base64.b64encode(raw).decode(), "retrieved_at": "2020-01-01T00:00:00+00:00"}
        with tempfile.TemporaryDirectory() as path:
            cache = Snapshot(path)
            with patch.object(cache, "download", return_value=record) as download:
                self.assertEqual(cache.fetch(url, []), raw)
                self.assertEqual(cache.fetch(url, []), raw)
                download.assert_called_once_with(url)
            self.assertEqual(Snapshot(path, offline=True).fetch(url, []), raw)
            altered = dict(record, body=base64.b64encode(b"altered").decode())
            next(Path(path).glob("*.json")).write_text(json.dumps(altered), encoding="utf-8")
            with self.assertRaisesRegex(RetrievalError, "integrity"):
                Snapshot(path, offline=True).fetch(url, [])


class MockReviewer:
    model = "synthetic-reviewer"

    def __init__(self, relation="overinterpretation", quote=None, tier="full_text"):
        self.relation = relation
        self.quote = quote
        self.tier = tier

    def __call__(self, task):
        claim = task["target"].split(" PMID:")[0].strip()
        source = task["sources"][0]
        passage = next(p for p in source["passages"] if p["tier"] == self.tier)
        return {"claims": [{
            "claim": claim, "anchor": claim, "assessments": [{
                "source": source["id"], "relation": self.relation,
                "reason": "The excerpt concerns an animal marker, not a human survival outcome.",
                "evidence": [{"passage": passage["id"], "quote": self.quote or passage["text"]}],
            }],
        }]}, "mock-request"


class AuditTests(unittest.TestCase):
    def test_semantic_issue_and_quote_grounding(self):
        review = f"Treatment improved human survival. [PMID:91]({URL})"
        report = audit(review, PublicFixture(), MockReviewer())
        item = report["units"][0]["claims"][0]["assessments"][0]
        self.assertEqual(item["relation"], "overinterpretation")
        self.assertEqual(item["evidence"][0]["tier"], "full_text")
        self.assertEqual(report["gate"]["status"], "blocked")

        fake = audit(review, PublicFixture(), MockReviewer(quote="Invented evidence"))
        self.assertEqual(fake["units"][0]["status"], "reviewer_error")
        self.assertEqual(fake["units"][0]["claims"], [])

    def test_abstract_and_retraction_cannot_give_verified_support(self):
        review = f"Treatment reduced a marker in mice. [PMID:91]({URL})"
        for source, tier, expected in (
            (ROW, "abstract", "abstract_only_support_candidate"),
            ({**ROW, "pubType": "Retracted Publication"}, "full_text", "publication_status_review"),
        ):
            with self.subTest(expected=expected):
                report = audit(review, PublicFixture(source), MockReviewer("direct_support", tier=tier))
                self.assertEqual(report["units"][0]["claims"][0]["assessments"][0]["relation"], expected)
                self.assertEqual(report["gate"]["status"], "blocked")

    def test_human_gate_and_stale_review(self):
        review = f"Treatment reduced a marker in mice. [PMID:91]({URL})"
        report = audit(review, PublicFixture())
        source = report["sources"]["pmid:91"]
        passage = next(p for p in source["passages"] if p["tier"] == "full_text")
        quote = {"source": "pmid:91", "passage": passage["id"], "quote": passage["text"]}
        approvals = {"audit_sha256": report["audit_sha256"], "reviewer": "Test Scientist",
                     "units": {"U0001": {"coverage_checked": True, "disposition": "verified",
                                        "reason": "The study directly measured the marker in mice.",
                                        "claims": [{"claim": "Treatment reduced a marker in mice.",
                                                    "evidence": [quote]}]}}}
        self.assertEqual(audit(review, PublicFixture(), approvals=approvals)["gate"]["status"], "passed")
        stale = audit(review + "\n", PublicFixture(), approvals=approvals)
        self.assertEqual(stale["gate"]["status"], "blocked")
        quote["quote"] = "Fabricated"
        self.assertEqual(audit(review, PublicFixture(), approvals=approvals)["gate"]["status"], "blocked")

    def test_ollama_cache_replays_identical_prompt_without_network(self):
        task = {"target": "Example", "sources": []}
        wire = {"done": True, "done_reason": "stop", "message": {"content": '{"claims":[]}'}}
        with tempfile.TemporaryDirectory() as path:
            reviewer = Ollama("local-tag", Snapshot(path))
            with patch.object(reviewer.opener, "open", return_value=BytesIO(json.dumps(wire).encode())) as opened:
                response = reviewer(task)
                data = json.loads(opened.call_args.args[0].data)
                self.assertFalse(data["stream"])
                self.assertIn("format", data)
            offline = Ollama("local-tag", Snapshot(path, offline=True))
            self.assertEqual(offline(task), response)

    def test_cli_writes_both_reports_when_gate_blocks(self):
        with tempfile.TemporaryDirectory() as path:
            root = Path(path)
            review = root / "review.md"
            review.write_text("An uncited assertion.\n", encoding="utf-8")
            args = [str(review), "--offline", "--cache", str(root / "cache"),
                    "--out", str(root / "out"), "--gate"]
            self.assertEqual(main(args), 1)
            report = json.loads((root / "out/audit.json").read_text())
            self.assertEqual(report["summary"]["units_without_citation_candidates"], 1)
            self.assertIn("No citation candidate", (root / "out/audit.md").read_text())


if __name__ == "__main__":
    unittest.main()
