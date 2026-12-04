"""Audit graph identification for potential BT/PL models without fitting them.

Inputs are the fixed selected panels and original validated scores. Each strategy
is a separate design. A directed edge points from a better score toward a worse
one. Exact ties contribute both directions for an optimistic connectivity screen.
"""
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


def reachable(graph, start):
    visited = {start}
    pending = [start]
    while pending:
        for name in graph[pending.pop()] - visited:
            pending.append(name)
            visited.add(name)
    return visited


def components(graph, directed=False):
    reach = {node: reachable(graph, node) for node in graph}
    groups = set()
    for node, others in reach.items():
        group = [n for n in others if not directed or node in reach[n]]
        groups.add(tuple(sorted(group)))
    return sorted(groups, key=lambda group: (-len(group), group))


def diagnose():
    mapping = read(HERE.parent / "multi_strategy_benchmark_mapping.csv")
    observations = {r["observation_id"]: r for r in read(DATA / "validated_results.csv")}
    registry = {r["configuration_id"]: r for r in read(DATA / "architecture_registry.csv")}
    results = []
    for strategy in dict.fromkeys(r["strategy"] for r in mapping):
        graph, undirected = defaultdict(set), defaultdict(set)
        evidence = []
        for panel in mapping:
            if panel["strategy"] != strategy or not int(panel["comparable_architecture_count"] or 0):
                continue
            sign = 1 if panel["metric_direction"] == "higher" else -1
            members = {}
            for oid in panel["observation_ids"].split(" | "):
                obs = observations[oid]
                entry = registry[obs["configuration_id"]]
                name = entry["design_lineage_label"] or obs["architecture"]
                members[name] = sign * Decimal(obs["score"])
            assert set(members) == set(panel["comparable_architectures"].split(" | "))
            for a, b in combinations(members, 2):
                graph[a]
                graph[b]
                undirected[a].add(b)
                undirected[b].add(a)
                if members[a] >= members[b]:
                    graph[a].add(b)
                if members[b] >= members[a]:
                    graph[b].add(a)
                evidence.append((tuple(sorted((a, b))), panel))
        directed_components = components(graph, directed=True)
        for group in components(undirected):
            entries = [(pair,p) for pair,p in evidence if pair[0] in group]
            recurrences = defaultdict(set)
            for pair, panel in entries:
                recurrences[pair, panel["hallucination_type_id"]].add(panel["source_paper_id"])
            scc = [g for g in directed_components if g[0] in group]
            results.append(dict(strategy=strategy, members=" | ".join(group), n_architectures=len(group),
                                n_panels=len({p["panel_id"] for _,p in entries}),
                                n_source_papers=len({p["source_paper_id"] for _,p in entries}),
                                n_protocol_blocks=len({p["block_id"] for _,p in entries}),
                                n_pairs=len({pair for pair,_ in entries}),
                                n_pair_types_in_multiple_papers=sum(len(papers)>1 for papers in recurrences.values()),
                                strongly_connected_groups=len(scc),
                                largest_strongly_connected_group=max(map(len,scc)),
                                connected_even_directionally=len(scc)==1))
    return results


if __name__ == "__main__":
    rows = diagnose()
    with (HERE / "model_diagnostics.csv").open("w", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=rows[0].keys(), lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
