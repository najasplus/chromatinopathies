import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import numpy as np
import pandas as pd

import access
from analyze import aggregate, comparisons, effects, supported, tau
from design import D, eligible, keys, sample


class FollowupTests(unittest.TestCase):
    def setUp(self):
        self.rows = pd.DataFrame(
            [("heart", 17, "type", d, n, 30) for d in "abc" for n in [100, 300] * 15],
            columns=keys + ["library", "available"],
        )
        self.x = pd.DataFrame({"SETD5": [2, 0] * 45})

    def test_stratified(self):
        groups = {"a": np.arange(1000), "b": np.arange(1000, 1030)}
        a = sample(groups, 12)
        self.assertEqual(len(set(a)), 230)
        self.assertEqual(sum(a >= 1000), 30)
        np.testing.assert_array_equal(
            a, sample(dict(reversed(list(groups.items()))), 12)
        )
        self.assertFalse(np.array_equal(a, sample(groups, 13)))
        with patch.dict(D, total=59), self.assertRaises(ValueError):
            sample(groups, 12)

    def test_denominators_missing_zero(self):
        self.x.loc[60:, "SETD5"] = 0
        a = aggregate(self.rows, self.x)
        self.assertEqual(set(a.gene), {"SETD5"})
        self.assertEqual(a.detection.tolist(), [0.5, 0.5, 0])
        self.assertEqual(a.cpm.tolist(), [5000, 5000, 0])
        self.assertAlmostEqual(a.cp10k.iloc[0], 100)
        self.assertEqual(a.library.tolist(), [6000] * 3)
        self.assertTrue(aggregate(self.rows, self.x, True).empty)

    def test_invalid(self):
        for v in [-1, 101, 0.5, np.nan]:
            with self.assertRaises(ValueError):
                aggregate(self.rows, self.x.astype(float).assign(SETD5=v))
        with self.assertRaises(ValueError):
            aggregate(self.rows, self.x.iloc[1:])

    def test_exact_gate(self):
        a = self.rows.copy()
        self.assertEqual(len(eligible(a.groupby(keys).size(), 30)), 3)
        a.loc[0, "week"] = 16
        self.assertTrue(eligible(a.groupby(keys).size(), 30).empty)
        a["donor_id"] = "a"
        self.assertTrue(supported(aggregate(a, self.x)).empty)

    def test_pairs(self):
        a = aggregate(self.rows, self.x)
        b = a.assign(tissue="lung", cpm=0)
        (pair,) = comparisons(pd.concat([a, b]))
        self.assertEqual(pair["pairs"], 3)
        self.assertEqual(pair["mode"], "paired")
        self.assertEqual(pair["delta_cpm"], -5000)
        self.assertEqual(pair["loo_min"], -5000)
        self.assertFalse(list(comparisons(pd.concat([a, b.assign(week=16)]))))
        self.assertTrue(
            np.isnan(
                effects(a.set_index("donor_id"), b.set_index("donor_id"), True)["ratio"]
            )
        )

    def test_tau(self):
        self.assertTrue(np.isnan(tau([0, 0])))
        self.assertEqual(tau([1, 1]), 0)
        self.assertEqual(tau([0, 1]), 1)

    def test_cumulative_budget(self):
        with (
            tempfile.TemporaryDirectory() as tmp,
            patch.object(access, "cache", Path(tmp)),
        ):
            access.reserve(1680000000)
            with self.assertRaises(OSError):
                access.reserve(1)
            with self.assertRaises(OSError):
                access.reserve(-1)
            self.assertEqual(access.used(), 1690000000)
