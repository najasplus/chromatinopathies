import math
import unittest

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
