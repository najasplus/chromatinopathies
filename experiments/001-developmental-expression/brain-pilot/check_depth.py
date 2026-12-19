"""Offline cross-check of expected detection against the hypergeometric law."""
import unittest

import numpy as np
from scipy.stats import hypergeom

from depth import detection


class DepthTests(unittest.TestCase):
    def test_exact_expectation(self):
        n = np.array([200, 200, 300, 400, 900, 2000, 100000])
        k = np.array([0, 1, 150, 2, 1, 4, 17])
        np.testing.assert_allclose(detection(n, k), hypergeom.sf(0, n, k, 200),
                                   rtol=1e-10, atol=1e-12)

    def test_shallow_library(self):
        with self.assertRaises(ValueError):
            detection(np.array([199]), np.array([2]))


if __name__ == "__main__":
    unittest.main()
