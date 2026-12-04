import unittest
from decimal import Decimal
from fractions import Fraction

from sensitivity import block_resampling, components, point_diff, scenario, scenarios, score_panels, shared_support


def panel(t, values, names="ABC", unit="percent", direction="higher", cohort="shared"):
    return [dict(type=t, panel=t, architecture=n, value=str(v), unit=unit, direction=direction,
                 paper=t, cohort=cohort, configuration=n) for n,v in zip(names,values)]


class SensitivityTests(unittest.TestCase):
    def test_pairwise_indifference_and_orientation(self):
        rows = panel("E01", [0.07, 0.06, 0.05], unit="proportion", direction="lower")
        self.assertEqual(point_diff(rows[0], rows[2]), Decimal("-2"))
        self.assertEqual([r["credit"] for r in score_panels(rows, 1)],
                         [Fraction(1,4), Fraction(1,2), Fraction(3,4)])

    def test_domain_and_scope(self):
        rows = (panel("L01", [9, 0], "AB") + panel("L02", [7, 0], "AB")
                + panel("E04", [0, 1], "AB") + panel("E05", [2, 1], "XY"))
        result = scenario(rows, rows, "test", "domain", domains=True, min_types=2)
        a, b, x, y = result
        self.assertEqual((a["score"], b["score"]), (.5,.5))
        self.assertEqual(a["component_rank"], 1)
        self.assertFalse(x["eligible"])
        self.assertEqual(x["component_rank"], "")
        self.assertNotEqual(components(rows)["A"], components(rows)["X"])
        evidence = list(shared_support(rows,"test"))
        self.assertEqual(evidence[0]["relation"], "trade-off")
        self.assertEqual(evidence[0]["cohort_count"], 1)

    def test_rootmem_exclusion_recomputes_contest_and_drops_singletons(self):
        rows = panel("L01", [3, 2, 1]) + panel("L02", [4, 3], "AC")
        for r in rows:
            r.update(benchmark=r["type"], measurement="direct")
            if r["architecture"] == "A":
                r["configuration"] = "A + RootMem"
        result = {r["architecture"]: r for r in scenarios(rows, "test")
                  if r["scenario"] == "exclude RootMem additions"}
        self.assertEqual(result["A"]["score"], "")
        self.assertEqual(result["B"]["score"], 1)
        self.assertEqual(result["C"]["score"], 0)
        self.assertEqual(result["C"]["participating_types"], 1)

    def test_leave_out_and_cluster_bootstrap(self):
        left = panel("E01",[4,1],"AB",cohort="first")
        right = panel("E02",[4,2],"BC",cohort="second")
        rows = left + right
        b = list(block_resampling(rows, "test"))
        self.assertEqual(b[0]["fraction_evaluable"], .75)
        self.assertEqual((b[1]["conditional_p05"], b[1]["conditional_p95"]), (0,1))
        self.assertEqual(scenario(rows, right, "test", "omit first")[0]["score"], "")


if __name__ == "__main__":
    unittest.main()
