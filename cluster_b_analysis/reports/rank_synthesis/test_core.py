"""Independent checks of locked assignments, source scores, and synthesis exports."""
import csv
import unittest
from collections import defaultdict
from decimal import Decimal
from fractions import Fraction
from itertools import combinations
from pathlib import Path
from statistics import mean

HERE = Path(__file__).resolve().parent
DATA = HERE.parent.parent / "data"


def read(path):
    with path.open(newline="") as stream:
        return list(csv.DictReader(stream))


class SynthesisAudit(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.rows = read(HERE / "observations.csv")
        cls.ranks = read(HERE / "rankings.csv")
        cls.pairs = read(HERE / "pairs.csv")
        cls.source = {r["observation_id"]: r for r in read(DATA / "validated_results.csv")}
        cls.registry = {r["configuration_id"]: r for r in read(DATA / "architecture_registry.csv")}
        cls.mapping = {
            (r["strategy"], r["panel_id"]): r
            for r in read(HERE.parent / "multi_strategy_benchmark_mapping.csv")
            if int(r["comparable_architecture_count"] or 0) > 0
        }
        cls.panels = defaultdict(list)
        for row in cls.rows:
            cls.panels[row["strategy"], row["panel"]].append(row)

    def test_locked_panels_and_direct_edges(self):
        edges = {frozenset((r["left_observation"], r["right_observation"]))
                 for r in read(DATA / "comparability.csv") if r["status"] == "Directly comparable"}
        self.assertEqual(self.mapping.keys(), self.panels.keys())
        self.assertEqual(len(self.panels), 50)
        for key, rows in self.panels.items():
            m = self.mapping[key]
            ids = m["observation_ids"].split(" | ")
            self.assertCountEqual([r["observation_id"] for r in rows], ids)
            self.assertTrue(all(frozenset(pair) in edges for pair in combinations(ids, 2)))
            self.assertCountEqual([r["architecture"] for r in rows], m["comparable_architectures"].split(" | "))
            self.assertEqual(len(rows), int(m["comparable_architecture_count"]))
            for r in rows:
                s = self.source[r["observation_id"]]
                self.assertEqual(Decimal(r["value"]), Decimal(s["score"]))
                self.assertEqual((r["direction"], r["configuration_id"], r["paper"], r["configuration"]),
                                 (s["direction"], s["configuration_id"], s["paper_id"], s["architecture"]))
                reg = self.registry[s["configuration_id"]]
                self.assertEqual(r["architecture"], reg["design_lineage_label"] or s["architecture"])
                self.assertEqual(int(r["panel_size"]), len(rows))
                self.assertEqual((r["measurement"], r["type"]), (m["measurement"], m["hallucination_type_id"]))

    def test_rank_and_gap_free_synthesis(self):
        summary = defaultdict(list)
        for (strategy, _), rows in self.panels.items():
            for r in rows:
                a = Decimal(r["value"])
                sign = 1 if r["direction"] == "higher" else -1
                diffs = [(a - Decimal(b["value"])) * sign for b in rows if b != r]
                beaten = sum(v > 0 for v in diffs)
                ties = sum(v == 0 for v in diffs)
                expected = Fraction(2 * beaten + ties, 2 * len(diffs))
                rank = 1 + sum(v < 0 for v in diffs)
                self.assertEqual(int(r["rank"]), rank)
                self.assertEqual(float(r["midrank"]), rank + ties / 2)
                self.assertAlmostEqual(float(r["score"]), float(expected))
                summary[strategy, r["architecture"]].append((r, expected))
        self.assertCountEqual(summary.keys(), [(r["strategy"], r["architecture"]) for r in self.ranks])
        for r in self.ranks:
            name = r["architecture"]
            evidence = summary[r["strategy"], name]
            self.assertAlmostEqual(float(r["score"]), float(mean(v for _, v in evidence)))
            for key, count in (("type", "types"), ("paper", "papers"), ("benchmark", "benchmarks"), ("cohort", "cohorts")):
                self.assertEqual(int(r[count]), len({e[key] for e, _ in evidence}))
            self.assertEqual(int(r["types"]), len(evidence))
            self.assertEqual(int(r["first_places"]), sum(e["rank"] == "1" for e,_ in evidence))
            neighbors = {e["architecture"] for a,_ in evidence for e in self.panels[r["strategy"],a["panel"]]} - {name}
            self.assertEqual(int(r["competitors"]), len(neighbors))
            same = [v for v in self.ranks if (r["strategy"],r["component"])==(v["strategy"],v["component"])]
            self.assertEqual(int(r["component_rank"]), 1+sum(float(v["score"]) > float(r["score"]) for v in same))

    def test_pair_counts_and_cluster_weighting(self):
        schedule = defaultdict(list)
        for (strategy, _), rows in self.panels.items():
            for a,b in combinations(sorted(rows, key=lambda x:x["architecture"]), 2):
                outcome = (int(b["rank"]) > int(a["rank"])) - (int(b["rank"]) < int(a["rank"]))
                schedule[strategy,a["architecture"],b["architecture"]].append((a["cohort"], outcome))
        self.assertCountEqual(schedule.keys(), [(r["strategy"],r["a"],r["b"]) for r in self.pairs])
        for r in self.pairs:
            matches = schedule[r["strategy"],r["a"],r["b"]]
            self.assertEqual([int(r[k]) for k in ("wins","losses","ties")],
                             [sum(v==k for _,v in matches) for k in (1,-1,0)])
            groups = defaultdict(list)
            for cohort, sign in matches:
                groups[cohort].append((sign+1)/2)
            self.assertAlmostEqual(float(r["cohort_balanced_share"]), mean(mean(v) for v in groups.values()))

    def test_citation_only_source_tables(self):
        # Direct transcription checked against MemBench Table 10 PDF p17 and
        # HaluMem Table 3 PDF p11. The former panel is the emotion column.
        expected = {
            "RQ3-153": {"MemGPT": ".471", "Generative Agents": ".412", "MemoryBank": ".296", "SCMemory": ".294"},
            "RQ3-003": {"MemOS": "15.17", "Mem0": "19.17", "Zep": "21.92", "Supermemory":"22.24", "Memobase":"29.97"},
        }
        for panel, scores in expected.items():
            rows = self.panels["Citation-based", panel]
            self.assertEqual({r["architecture"]: Decimal(r["value"]) for r in rows},
                             {k: Decimal(v) for k,v in scores.items()})

    def test_graph_diagnostics(self):
        rows = read(HERE / "model_diagnostics.csv")
        counts = defaultdict(dict)
        for r in self.ranks:
            counts[r["strategy"]].setdefault(r["component"],set()).add(r["architecture"])
        self.assertEqual(len(rows), sum(map(len,counts.values())))
        for r in rows:
            members = r["members"].split(" | ")
            self.assertIn(set(members), list(counts[r["strategy"]].values()))
            self.assertGreater(int(r["strongly_connected_groups"]),1)
            self.assertEqual(int(r["n_pair_types_in_multiple_papers"]),0)


if __name__ == "__main__":
    unittest.main()
