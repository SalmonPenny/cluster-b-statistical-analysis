"""Descriptive rank synthesis on the five fixed architecture selections.

Run with Python 3; only standard-library dependencies. Each strategy is a
separate analysis. Only the architecture panels go into the performance scores.
"""
import csv
import sys
from collections import Counter, defaultdict
from decimal import Decimal
from fractions import Fraction
from itertools import combinations
from pathlib import Path
from statistics import mean

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "strategy_rankings"))
import generate_strategy_rankings as previous


def save(name, rows):
    with (HERE / name).open("w", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=rows[0], lineterminator="\n")
        writer.writeheader()
        for row in rows:
            writer.writerow({k: float(v) if isinstance(v, Fraction) else v for k, v in row.items()})


def grouped(rows, key):
    groups = defaultdict(list)
    for row in rows:
        groups[row[key]].append(row)
    return groups


def rank_candidates():
    """Rank each eligible architecture clique once, including unselected alternatives."""
    candidates = previous.read(previous.REPORTS / "benchmark_selection_candidates.csv")
    observations = {r["observation_id"]: r for r in previous.read(previous.DATA / "validated_results.csv")}
    registry = {r["system_label"]: r["design_lineage_label"]
                for r in previous.read(previous.DATA / "architecture_registry.csv")}
    edges = {frozenset((r["left_observation"], r["right_observation"]))
             for r in previous.read(previous.DATA / "comparability.csv")
             if r["status"] == "Directly comparable"}
    ranked = {}
    metadata = {}
    for panel in candidates:
        if int(panel["comparable_architecture_count"] or 0) < 2:
            continue
        key = panel["panel_id"]
        assert key not in ranked
        metadata[key] = panel
        members = list(previous.architecture_observations(panel, observations, registry, edges))
        ranked[key] = panel_rows(previous.rank_panel(panel, members))
    return metadata, ranked


def load_panels(inventory=None):
    metadata, ranked = inventory if inventory is not None else rank_candidates()
    mapping = previous.read(previous.REPORTS / "multi_strategy_benchmark_mapping.csv")
    plans = defaultdict(list)
    for entry in mapping:
        if int(entry["comparable_architecture_count"] or 0) < 2:
            continue
        key = entry["panel_id"]
        assert previous.panel_metadata(entry) == metadata[key], key
        plans[entry["strategy"]].extend(ranked[key])
    assert len(plans) == 5
    for rows in plans.values():
        sizes = grouped(rows, "type")
        assert set(sizes) == {"L01", "L02", "L03", "L04", "L05", "L06", "E02", "E03", "E04", "E05"}
        assert all(len({r["panel"] for r in members}) == 1 for members in sizes.values())
        assert len({r["observation_id"] for r in rows}) == len(rows)
    return plans


def panel_rows(ranked):
    counts = Counter(r["rank"] for r in ranked)
    result = []
    for r in ranked:
        size = r["panel_size"]
        midrank = r["rank"] + Fraction(counts[r["rank"]] - 1, 2)
        score = (size - midrank) / (size - 1)
        # Shared benchmark lineage counts as one dependence cluster. IMLogic
        # reuses HaluMem-Medium histories (see final_scientific_audit.md).
        cohort = "HaluMem / IMLogic" if r["benchmark"] in {"HaluMem", "IMLogic"} else r["benchmark"]
        result.append(dict(
            type=r["hallucination_type_id"], panel=r["panel_id"], architecture=r["entity"],
            score=score, benchmark=r["benchmark"], paper=r["source_paper_id"], measurement=r["measurement"],
            value=r["score"], unit=r["unit"], direction=r["metric_direction"],
            configuration=r["evaluated_configuration"], configuration_id=r["configuration_id"],
            observation_id=r["observation_id"], metric=r["evaluation_metric"], backbone=r["backbone"],
            judge=r["judge"], cohort=cohort, panel_size=size, rank=r["rank"], midrank=midrank,
            source_table=r["source_table_or_figure"], subtask=r["subtask"]))
    return result


def direct_edges(rows):
    pairs = defaultdict(list)
    neighbors = defaultdict(set)
    for panel in grouped(rows, "panel").values():
        ordered = sorted(panel, key=lambda row: row["architecture"])
        for left, right in combinations(ordered, 2):
            a, b = left["architecture"], right["architecture"]
            neighbors[a].add(b)
            neighbors[b].add(a)
            gap = Decimal(left["value"]) - Decimal(right["value"])
            if left["direction"] == "lower":
                gap = -gap
            outcome = (gap > 0) - (gap < 0)
            pairs[a, b].append({k: left[k] for k in ("panel", "type", "benchmark", "paper", "cohort")} |
                               {"outcome": outcome})
    return neighbors, pairs


def components(neighbors):
    """Use the first lexical lineage to label each undirected component."""
    remaining = set(neighbors)
    labels = {}
    while remaining:
        label = min(remaining)
        stack = [label]
        remaining.remove(label)
        while stack:
            a = stack.pop()
            labels[a] = label
            new = neighbors[a] & remaining
            remaining -= new
            stack.extend(new)
    return labels


def distinct_counts(rows):
    return {col: len({r[key] for r in rows}) for col, key in
            (("types", "type"), ("benchmarks", "benchmark"), ("papers", "paper"), ("cohorts", "cohort"))}


def summarize(strategy, rows):
    neighbors, pairs = direct_edges(rows)
    labels = components(neighbors)
    observations = [dict(strategy=strategy, component=labels[r["architecture"]]) | r for r in rows]
    rankings = []
    for arch, points in sorted(grouped(rows, "architecture").items()):
        # Exactly one selected endpoint per type; absent types receive no weight.
        assert len(points) == len({p["type"] for p in points})
        rankings.append(dict(strategy=strategy, component=labels[arch], architecture=arch,
                             score=mean(p["score"] for p in points), **distinct_counts(points),
                             competitors=len(neighbors[arch]), first_places=sum(p["rank"] == 1 for p in points),
                             type_ids=" | ".join(sorted(p["type"] for p in points))))
    for group in grouped(rankings, "component").values():
        for r in group:
            r["component_rank"] = 1 + sum(other["score"] > r["score"] for other in group)
    rankings.sort(key=lambda r: (r["component"], r["component_rank"], r["architecture"]))
    edges = []
    for (a, b), matches in sorted(pairs.items()):
        counts = Counter(r["outcome"] for r in matches)
        # Count each selected type once. Average within shared data lineage
        # before comparing lineages. This share describes the observed schedule.
        shares = [mean(Fraction(1 + r["outcome"], 2) for r in group)
                  for group in grouped(matches, "cohort").values()]
        edges.append(dict(strategy=strategy, component=labels[a], a=a, b=b,
                          wins=counts[1], losses=counts[-1], ties=counts[0],
                          **distinct_counts(matches), cohort_balanced_share=mean(shares)))
    return observations, rankings, edges


def main():
    observations, rankings, pairs = [], [], []
    inventory = rank_candidates()
    # Alternative maximal cliques often reuse observations. Keep within-panel
    # ranks visible, but never average these memberships as independent results.
    save("eligible_panel_scores.csv", [row for members in inventory[1].values() for row in members])
    for strategy, points in load_panels(inventory).items():
        rows, summary, edges = summarize(strategy, points)
        observations.extend(rows)
        rankings.extend(summary)
        pairs.extend(edges)
    save("observations.csv", observations)
    save("rankings.csv", rankings)
    save("pairs.csv", pairs)


if __name__ == "__main__":
    main()
