"""Portable document checks only. These tests never adjudicate an investigation."""

import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / ".agents/skills"
REFERENCES = {
    "scientific-investigation": ("protocol-template", "amendment-template",
                                 "execution-record-template"),
    "scientific-review": ("protocol-review", "results-review", "review-template"),
}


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
        template = SKILLS / "scientific-review/references/review-template.md"
        example = template.read_text().split("```yaml\n")[1].split("```")[0]
        fields = dict(line.split(": ", 1) for line in example.splitlines())
        self.assertEqual(fields["verdict"], "APPROVE | REQUEST_CHANGES | BLOCKED")
        self.assertEqual(fields["review_type"], "protocol | amendment | results")
        self.assertEqual(fields["reviewer_type"], "human | agent")
        for key in ("reviewed_revision", "reviewer_identity", "model",
                    "prior_exposure", "scope"):
            self.assertTrue(fields[key])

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
