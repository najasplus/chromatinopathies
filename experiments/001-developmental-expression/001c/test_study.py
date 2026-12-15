import unittest
import numpy as np
import pandas as pd
from analyze import tau, summarize


class Audit(unittest.TestCase):
    def test_tau(self):
        self.assertAlmostEqual(tau([1, 1]), 0)
        self.assertAlmostEqual(tau([0, 5, 0]), 1)
        self.assertTrue(np.isnan(tau([0, 0])))
        self.assertTrue(np.isnan(tau([5])))

    def test_equal_weight(self):
        x = pd.DataFrame(
            dict(
                n=[30, 30, 200], depth=[300] * 3, detection=[0, 0.1, 1], cpm=[0, 5, 90]
            )
        )
        s = summarize(x)
        self.assertAlmostEqual(s.detection, 0.1)
        self.assertEqual(s.cpm, 5)
        self.assertEqual(s.cpm_loo_high, 47.5)

    def test_gate(self):
        for ref in [1, 2]:
            for res in ["week", "band"]:
                x = pd.read_csv(f"results/ref{ref}_{res}.csv")
                self.assertTrue(x["pass"].eq(x.supported >= 3).all())
                self.assertTrue((x.labels >= x.supported).all())
                self.assertTrue((x.observations >= 30 * x.supported).all())

    def test_expression(self):
        d = pd.read_csv("results/donors.csv")
        s = pd.read_csv("results/expression.csv")
        self.assertTrue(d.n.between(30, 200).all())
        self.assertTrue(d.detection.between(0, 1).all())
        self.assertTrue(d.cpm.between(0, 1e6).all())
        self.assertTrue(s.donors.ge(3).all())
        self.assertEqual(len(s[s["mode"] == "main"]), 96)
        self.assertTrue((d.loc[d["mode"] == "thin", "depth"] == 250).all())
        self.assertTrue((d.detection.eq(0) == d.cpm.eq(0)).all())
