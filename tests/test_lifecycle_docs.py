"""Portable document checks only. These tests never adjudicate an investigation."""

import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / ".agents/skills"
REFERENCES = {
    "scientific-investigation": ("protocol-template", "amendment-template",
                                 "execution-record-template"),
    "scientific-review": ("protocol-review", "results-review", "review-template",
                          "maintainer-decision"),
}


def template_fields(name):
    body = (SKILLS / "scientific-review/references" / name).read_text()
    block = body.split("```yaml\n")[1].split("```")[0]
    return dict(line.split(": ", 1) for line in block.splitlines())


class LifecycleDocuments(unittest.TestCase):
    def test_skill_discovery_and_references(self):
        instructions = (ROOT / "AGENTS.md").read_text()
        for name, references in REFERENCES.items():
            entry = SKILLS / name / "SKILL.md"
            self.assertIn(f"]({entry.relative_to(ROOT)})", instructions)
            body = entry.read_text()
            self.assertRegex(body, rf"\A---\nname: {name}\ndescription: [^\n]+\n---\n")
            for ref in references:
                path = f"references/{ref}.md"
                self.assertIn(f"]({path})", body)
                self.assertTrue((entry.parent / path).read_text().strip())

    def test_review_prompt(self):
        fields = template_fields("review-template.md")
        self.assertEqual(fields["verdict"], "APPROVE | REQUEST_CHANGES | BLOCKED")
        self.assertEqual(fields["review_type"], "protocol | amendment | results")
        self.assertEqual(fields["reviewer_type"], "human | agent")
        for key in ("reviewed_revision", "reviewer_identity", "model",
                    "prior_exposure", "scope", "base_revision", "posting_account",
                    "provenance", "separation"):
            self.assertTrue(fields[key])

    def test_separate_maintainer_comment(self):
        decision = template_fields("maintainer-decision.md")
        review = template_fields("review-template.md")
        self.assertEqual(decision["decision"], "MERGE | HOLD")
        self.assertNotIn("decision", review)
        self.assertNotIn("verdict", decision)
        for key in ("reviewed_revision", "scope", "date_utc"):
            self.assertTrue(review[key] and decision[key])
        for key in ("maintainer", "pr", "review", "reviewer_separation",
                    "blocker_dispositions", "remaining_limits", "reason"):
            self.assertRegex(decision[key], r"^<.+>$")

    def test_single_maintainer_handoff(self):
        for name in REFERENCES:
            self.assertIn("CONTRIBUTING.md#single-maintainer-review",
                          (SKILLS / name / "SKILL.md").read_text())
        record = SKILLS / "scientific-investigation/references/execution-record-template.md"
        self.assertIn("separate human execution authorization", record.read_text())
        self.assertIn("reviewer-separation attestation", record.read_text())

    def test_local_destinations(self):
        docs = [ROOT / path for path in (
            "AGENTS.md", "CONTRIBUTING.md", "README.md", "RESEARCH_STANDARDS.md",
            ".github/rulesets/README.md", "research/lifecycle-cases.md",
            ".github/pull_request_template.md",
            "experiments/001-developmental-expression/001d/README.md",
        )]
        for name in REFERENCES:
            docs.extend((SKILLS / name).rglob("*.md"))
        for doc in docs:
            for link in re.findall(r"\]\(([^)]+)\)", doc.read_text()):
                if "://" in link:
                    continue
                with self.subTest(document=doc, link=link):
                    path, _, fragment = link.partition("#")
                    target = doc.parent / path if path else doc
                    self.assertTrue(target.exists())
                    if fragment:
                        headings = re.findall(r"^#+ (.+)$", target.read_text(), re.M)
                        self.assertIn(fragment, [
                            re.sub(r"[^\w -]", "", h.lower()).replace(" ", "-")
                            for h in headings
                        ])
