"""Offline checks on the published aggregate outputs."""
from itertools import groupby, combinations
import csv
import unittest

from figure import read
from normalized import RESULTS, SAMPLES


class Results(unittest.TestCase):
    def test_denominators(self):
        qc = {r["sample"]: int(r["retained"]) for r in read("qc_summary")}
        self.assertEqual(sum(qc.values()), 6562)
        for resolution in ("broad", "fine"):
            rows = [r for r in read("state_coverage") if r["resolution"] == resolution]
            for sample in SAMPLES:
                self.assertEqual(sum(int(r[sample]) for r in rows), qc[sample])
        for denom in ("all", "neurons"):
            for sample in SAMPLES:
                self.assertAlmostEqual(sum(float(r[sample]) for r in read("composition")
                                           if r["denominator"] == denom), 100)

    def test_signed_contrasts(self):
        genes = set()
        with (RESULTS / "effects.tsv").open() as f:
            for gene, rows in groupby(csv.DictReader(f, delimiter="\t"), key=lambda r: r["gene"]):
                self.assertNotIn(gene, genes)
                genes.add(gene)
                rows = list(rows)
                means = {r["state"]: r for r in rows if not r["subtract_state"]}
                self.assertEqual(set(means), {"progenitor", "excitatory", "inhibitory"})
                self.assertEqual(len(rows), 6)
                self.assertEqual({(r["state"], r["subtract_state"]) for r in rows if r["subtract_state"]},
                                 set(combinations(means, 2)))
                for r in rows:
                    w, v, h, k = (float(r[s]) for s in SAMPLES)
                    self.assertAlmostEqual(float(r["Het_minus_WT"]), ((h-w)+(k-v))/2)
                    a, b = r["state"], r["subtract_state"]
                    if b:
                        for col in (*SAMPLES, "Het_minus_WT"):
                            self.assertAlmostEqual(float(r[col]), float(means[a][col])-float(means[b][col]))
        self.assertEqual(len(genes), 16600)
