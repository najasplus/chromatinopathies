import math
import unittest
from copy import deepcopy
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch
import json

import audit
from fetch import digest

from audit import design_summary, header_counts, scan


class StageA(unittest.TestCase):
    def setUp(self):
        self.header = ["", "WTa_1", "WTb_1", "Hetc_1", "Hetd_1"]

    def test_namespace_and_duplicates(self):
        self.assertEqual(len(header_counts(self.header, 4)), 4)
        for header in [self.header[:-1], self.header + ["WTa_1"], self.header + ["WTa_"]]:
            with self.assertRaises(ValueError):
                header_counts(header, 4)

    def test_no_pairing_by_position(self):
        records = [dict(genotype=g, animal_or_pool="unknown", runs=12)
                   for g in ("WT", "Het", "WT", "Het")]
        result = design_summary(header_counts(self.header, 4), records)
        self.assertEqual(result["candidate_bijections"], 4)
        self.assertEqual(result["documented_animal_links"], 0)
        self.assertTrue(result["decision"].startswith("STOP"))

    def test_reviewed_bijection_required(self):
        counts = header_counts(self.header, 4)
        records = [dict(gsm=f"GSM{i}", genotype=g, animal_or_pool="unknown",
                        prefix="unresolved", runs=12)
                   for i, g in enumerate(("WT", "WT", "Het", "Het"))]
        review = dict(human_approved=True, approved_by="synthetic reviewer",
                      approved_on="2026-12-30", independence_verified=True,
                      independence_verified_by="synthetic verifier",
                      independence_verified_on="2026-12-30",
                      mapping=[dict(prefix=p, gsm=r["gsm"], genotype=r["genotype"],
                                    fetus_id=f"synthetic-{i}", unit_type="individual_fetus")
                               for i, (p, r) in enumerate(zip(counts, records))])
        self.assertEqual(design_summary(counts, records)["decision"], "STOP_unverified_biological_units")
        result = design_summary(counts, records, review)
        self.assertEqual(result["decision"], "PASS_verified_biological_units")
        self.assertEqual(result["candidate_bijections"], 1)
        self.assertEqual(result["documented_animal_links"], 4)
        for field, value in (("prefix", "WTb"), ("gsm", "GSM1"),
                             ("fetus_id", "synthetic-1"), ("unit_type", "pool"),
                             ("genotype", "Het"), ("fetus_id", "unknown")):
            invalid = deepcopy(review)
            invalid["mapping"][0][field] = value
            with self.subTest(field=field, value=value), self.assertRaises(ValueError):
                design_summary(counts, records, invalid)
        for field in ("human_approved", "independence_verified"):
            with self.subTest(field=field), self.assertRaises(ValueError):
                design_summary(counts, records, dict(review, **{field: False}))

    def test_review_evidence_binding(self):
        with TemporaryDirectory() as tmp, patch.object(audit, "CACHE", Path(tmp)):
            cache = Path(tmp)
            self.assertIsNone(audit.load_review())
            (cache / "matrix").write_text("synthetic matrix")
            (cache / "mapping-source").write_text("synthetic mapping evidence")
            (cache / "independence-source").write_text("synthetic independence evidence")
            review = dict(matrix_sha256=digest(cache / "matrix"))
            for key, name in (("mapping_evidence", "mapping-source"),
                              ("independence_evidence", "independence-source")):
                review[key] = dict(path=name, reference="synthetic", sha256=digest(cache / name))
            path = cache / "unit_review.json"
            path.write_text(json.dumps(review))
            self.assertEqual(audit.load_review(), review)
            (cache / "independence-source").write_text("changed")
            with self.assertRaises(ValueError):
                audit.load_review()

    def test_common_scale(self):
        row = ["gene"] + [str(math.log1p(10000))] * 4
        _, stats = scan(iter([self.header, row]), 100, 4)
        self.assertTrue(stats["lognormalize_compatible"])
        self.assertEqual(stats["fractional"], 4)
        self.assertFalse(stats["setd5_present"])
        row[-1] = "1"
        self.assertFalse(scan(iter([self.header, row]), 100, 4)[1]["lognormalize_compatible"])

    def test_invalid_matrix(self):
        row = ["gene"] + ["1"] * 4
        for rows in [[], [row, row], [row[:-1]], [row[:-1] + ["nan"]], [row[:-1] + [""]]]:
            with self.assertRaises(ValueError):
                scan(iter([self.header, *rows]), 100, 4)
