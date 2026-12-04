"""Audit same-type pairs appearing in multiple papers across all eligible alternative panels."""
import csv
from collections import defaultdict
from decimal import Decimal
from itertools import combinations
from pathlib import Path

HERE = Path(__file__).resolve().parent
DATA = HERE.parent.parent / "data"


def read(path):
    with path.open(newline="") as stream:
        return list(csv.DictReader(stream))


def write(rows, filename):
    with (HERE / filename).open("w", newline="") as stream:
        writer = csv.DictWriter(stream, list(rows[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def main():
    observations = {r["observation_id"]: r for r in read(DATA / "validated_results.csv")}
    registry = {(r["paper_id"], r["configuration_id"]): r for r in read(DATA / "architecture_registry.csv")}
    edges = {frozenset([r["left_observation"], r["right_observation"]])
             for r in read(DATA / "comparability.csv") if r["status"] == "Directly comparable"}
    comparisons = defaultdict(dict)
    for panel in read(HERE.parent / "benchmark_selection_candidates.csv"):
        if not int(panel["comparable_architecture_count"]):
            continue
        members = []
        for oid in panel["observation_ids"].split(" | "):
            obs = observations[oid]
            design = registry[obs["paper_id"], obs["configuration_id"]]["design_lineage_label"] or obs["architecture"]
            members.append((design, oid))
        assert sorted(name for name, _ in members) == sorted(panel["comparable_architectures"].split(" | "))
        for (a, ai), (b, bi) in combinations(sorted(members), 2):
            assert frozenset([ai, bi]) in edges
            left, right = observations[ai], observations[bi]
            delta = Decimal(left["score"]) - Decimal(right["score"])
            if panel["metric_direction"] == "lower":
                delta = -delta
            key = panel["hallucination_type_id"], a, b
            pair = ai, bi
            block = comparisons[key]
            if pair in block:
                block[pair]["eligible_panels"] += " | " + panel["panel_id"]
                continue
            block[pair] = dict(type=key[0], a=a, b=b, source=left["paper_id"], benchmark=panel["benchmark"],
                               subtask=panel["subtask"], metric=panel["evaluation_metric"], unit=panel["unit"],
                               direction=panel["metric_direction"], backbone=panel["backbone"], judge=panel["judge"],
                               config_a=left["configuration_id"], config_b=right["configuration_id"],
                               observation_a=ai, observation_b=bi, value_a=left["score"], value_b=right["score"],
                               advantage_a=str(delta), winner=a if delta > 0 else b if delta < 0 else "tie",
                               eligible_panels=panel["panel_id"])
    kept = [row for key, block in sorted(comparisons.items())
            if len({r["source"] for r in block.values()}) > 1 for row in block.values()]
    write(kept, "recurring_comparisons.csv")
    summaries = []
    for key in sorted({(r["type"], r["a"], r["b"]) for r in kept}):
        rows = [r for r in kept if (r["type"], r["a"], r["b"]) == key]
        by_source = defaultdict(set)
        for row in rows:
            by_source[row["source"]].add(row["winner"])
        outcomes = set.union(*by_source.values())
        summaries.append(dict(type=key[0], a=key[1], b=key[2], sources=len(by_source),
                              unique_observation_pairs=len(rows), unanimous_winner=next(iter(outcomes)) if len(outcomes)==1 else "",
                              outcomes_by_source=" | ".join(f"{p}: {', '.join(sorted(v))}" for p,v in sorted(by_source.items()))))
    write(summaries, "recurring_summary.csv")


if __name__ == "__main__":
    main()
