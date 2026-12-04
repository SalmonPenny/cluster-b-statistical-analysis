import csv
import unittest
from collections import defaultdict
from decimal import Decimal
from math import exp

from prior_sensitivity import HERE, penalized_contrast


class AlternativesTests(unittest.TestCase):
    def test_recurring_pairs_unique_and_directional(self):
        with (HERE / "recurring_comparisons.csv").open() as stream:
            rows = list(csv.DictReader(stream))
        keys = {(r["type"], r["observation_a"], r["observation_b"]) for r in rows}
        self.assertEqual(len(keys), len(rows))
        sources = defaultdict(set)
        for r in rows:
            sources[r["type"], r["a"], r["b"]].add(r["source"])
            delta = Decimal(r["value_a"]) - Decimal(r["value_b"])
            if r["direction"] == "lower":
                delta = -delta
            self.assertEqual(Decimal(r["advantage_a"]), delta)
            self.assertEqual(r["winner"], r["a"] if delta > 0 else r["b"] if delta < 0 else "tie")
        self.assertEqual(len(sources), 7)
        self.assertTrue(all(len(papers) == 2 for papers in sources.values()))

    def test_penalized_one_block(self):
        for scale in (.5, 1.5, 4):
            delta = penalized_contrast(scale)
            self.assertGreater(delta, 0)
            self.assertAlmostEqual(delta / scale**2, 1/(1 + exp(delta)))
