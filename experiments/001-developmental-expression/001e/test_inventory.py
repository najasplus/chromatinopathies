import unittest

from inventory import Counter, age_bounds, lineage, np, pairs, summarize


class Screen(unittest.TestCase):
    def test_age(self):
        self.assertEqual(age_bounds("", days=161), (23, 23))
        self.assertEqual(age_bounds("", days=160), (22, 22))
        self.assertEqual(age_bounds("25th week post-fertilization stage"), (24, 25))
        self.assertEqual(age_bounds("23 gestational weeks"), (-1, -1))

    def test_labels(self):
        self.assertEqual(lineage("neural progenitor cell"), "other")
        self.assertEqual(lineage("committed oligodendrocyte precursor"), "committed")
        self.assertEqual(lineage("oligodendrocyte"), "unspecified_oligo")

    def test_pairing(self):
        counts = Counter({("a", "x", "opc"): 100, ("a", "y", "neuron"): 100})
        self.assertEqual(pairs(counts, 100), 0)
        counts["a", "y", "opc"] = 100
        counts["a", "x", "neuron"] = 100
        self.assertEqual(pairs(counts, 100), 1)

    def test_screen(self):
        c = {
            "development_stage": [""] * 400,
            "days": [161] * 400,
            "donor_id": ["a"] * 200 + ["b"] * 200,
            "disease": ["normal"] * 200 + ["excluded"] * 200,
            "tissue": ["x"] * 400,
            "is_primary_data": [True] * 400,
            "cell_type": ["oligodendrocyte precursor cell", "neuron"] * 200,
        }
        c = {k: np.array(v) for k, v in c.items()}
        self.assertEqual(summarize(c, [23, 23])[:3], [1, 1, 1])
        c["is_primary_data"][0] = False
        self.assertEqual(summarize(c, [23, 23])[:3], [1, 0, 1])
