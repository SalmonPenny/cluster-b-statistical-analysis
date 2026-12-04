"""Regression checks for positive-only coding and shared-panel family summaries."""
from unittest import TestCase

from families import HERE, code_properties, read, win_share


class FamilyTests(TestCase):
    def test_multiple_affirmative_properties(self):
        tags = code_properties("Temporal knowledge graph and retrieval")
        self.assertEqual(tags, {"Graph or linked-note memory", "Explicit temporal organization"})
        self.assertEqual(code_properties(""), set())

    def test_tied_score(self):
        self.assertEqual(win_share(0.5, 0.5), 0.5)

    def test_all_rl_panel_is_uninformative_between_families(self):
        rows = read(HERE / "family_summaries.csv")
        for r in rows:
            if r["property"] == "RL-trained memory management":
                self.assertEqual(r["n_types"], "2")
                self.assertEqual(float(r["observed_type_mean"]), 0.5)
        self.assertTrue(any(r["property"] == "RL-trained memory management" for r in rows))
        comparisons = read(HERE / "family_within_panel.csv")
        self.assertFalse(any(r["type"] in {"E04", "E05"} for r in comparisons))
