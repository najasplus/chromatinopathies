import json
from pathlib import Path
import unittest

from normalized import annotate, contrasts, delta, gate, prefixes, profiles, tier

CONFIG = json.loads(Path("config.yaml").read_text())


class Normalized(unittest.TestCase):
    def test_blind_calls(self):
        def call(*genes):
            return annotate({g: int(g in genes) for panel in CONFIG["markers"].values()
                             for g in panel}, CONFIG)
        self.assertEqual(call("Eomes"), ("intermediate", "progenitor"))
        self.assertEqual(call("Olig2")[0], "unknown")
        self.assertEqual(call("Olig2", "Sox10")[0], "glial_candidate")
        self.assertEqual(call("Pax6", "Sox2", "Eomes")[0], "ambiguous")

    def test_gates(self):
        for n, label in [(0, "insufficient"), (29, "insufficient"), (30, "relaxed"),
                         (99, "relaxed"), (100, "primary")]:
            self.assertEqual(tier([110, 110, 110, n], CONFIG), label)
        with self.assertRaises(ValueError):
            gate(CONFIG["conditional_normalized"], {"lognormalize_compatible": False}, {})
        with self.assertRaises(ValueError):
            prefixes(["", "WTa_X", "WTb_X", "WTc_X", "Hetd_X"])

    def test_equal_weight_and_same_sample_differences(self):
        groups = {"a": ("primary", [[0, 1], [2], [3], [4]]),
                  "b": ("relaxed", [[5], [6], [7], [8]])}
        values = [0, 2, 5, 6, 8, 1, 2, 3, 4]
        a, b, pair = profiles(values, groups)
        self.assertEqual(delta(a[3]), 4)
        self.assertEqual(pair, ("relaxed", "a", "b", [0, 3, 3, 4]))
        self.assertEqual(delta(pair[3]), delta(a[3]) - delta(b[3]))
        self.assertEqual(contrasts(a[3])["H2_minus_W1"], 7)
        self.assertEqual(delta(a[3][2:] + a[3][:2]), -4)
        self.assertEqual(delta([5, 1, 8, 6]), 4)
