import runpy
import unittest
from pathlib import Path

summarize = runpy.run_path(str(Path(__file__).resolve().parents[1] /
    "experiments/001-developmental-expression/brain-pilot/summaries.py"))["summarize"]


class PilotTests(unittest.TestCase):
    rows = [dict(donor_id=i, n=n, positive=p, counts=p*2, library=n*1000)
            for i, (n, p) in enumerate([(100, 0), (100, 5), (5000, 500), (99, 99)])]

    def test_equal_donors_including_zeros(self):
        result = summarize(self.rows, 100)
        self.assertEqual(result["donors"], 3)
        self.assertEqual(result["percent_min"], 0)
        self.assertEqual(result["percent_median"], 5)
        self.assertEqual(result["cpm_median"], 100)

    def test_insufficient_or_repeated_donors(self):
        self.assertIsNone(summarize(self.rows, 500))
        with self.assertRaises(ValueError):
            summarize(self.rows + self.rows, 100)
