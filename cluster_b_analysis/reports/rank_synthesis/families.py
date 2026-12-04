"""Descriptive family summaries on exactly the configurations in observations.csv.

Run after core.py. A tag records an affirmative description in the source-specific
registry. A missing tag is unknown. Do not treat these overlapping tags as arms
in an experiment, or compare their totals as if the task mix were identical.
"""
import csv
import json
from collections import defaultdict
from decimal import Decimal
from itertools import combinations
from pathlib import Path
from statistics import mean

HERE = Path(__file__).resolve().parent
REGISTRY = HERE.parents[1] / "data" / "architecture_registry.csv"

# Auditable phrases from registry.mechanisms, ignoring case. No performance
# values, architecture-name heuristics, or cross-source imputation enter coding.
PHRASES = {
    "Graph or linked-note memory": ("graph", "linked memory notes", "linked agentic memory notes"),
    "Hierarchical or tiered organization": ("hierarchical", "multi-tier"),
    "Staged processing or retrieval": ("staged processing", "update and retrieval layers",
                                       "extraction, consolidation and retrieval",
                                       "embedding retrieval from a vector store plus llm summarization"),
    "Explicit temporal organization": ("temporal knowledge graph", "future-oriented memory triggers"),
    "RL-trained memory management": ("rl-trained",),
    "Memory consolidation": ("consolidation",),
    "Verification": ("self-verified extraction",),
    "Agent-directed memory access": ("llm-guided tool traversal", "agent-controlled read/write"),
    "Rule-augmented retrieval": ("query-routed structured decision rules",),
}


def code_properties(description):
    description = description.casefold()
    return {tag for tag, fragments in PHRASES.items() if any(f in description for f in fragments)}


def read(path):
    with path.open(newline="") as stream:
        return list(csv.DictReader(stream))


def write(name, rows):
    with (HERE / name).open("w", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=rows[0], lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def win_share(x, y):
    """Use normalized panel scores for order and half credit for exact ties."""
    return (int(x > y) + 0.5 * int(x == y))


def main():
    registry = {(r["paper_id"], r["configuration_id"]): r for r in read(REGISTRY)}
    groups = defaultdict(list)
    coding = {}
    for row in read(HERE / "observations.csv"):
        key = row["paper"], row["configuration_id"]
        entry = registry[key]
        assert row["observation_id"] in json.loads(entry["source_observation_ids"])
        description = " | ".join(json.loads(entry["mechanisms"]))
        tags = code_properties(description)
        coding[key] = dict(paper=key[0], configuration_id=key[1], system=entry["system_label"],
                           lineage=entry["design_lineage_label"], source_rq2_categories=entry["rq2_categories"],
                           source_mechanisms=description, properties=" | ".join(sorted(tags)))
        groups[row["strategy"], row["type"], row["panel"]].append(
            (row, tags, Decimal(row["score"])))
    write("family_coding.csv", [coding[k] for k in sorted(coding)])
    summaries = defaultdict(list)
    comparisons = []
    for (strategy, type_id, panel), entries in sorted(groups.items()):
        panel_tags = sorted(set.union(*(tags for _, tags, _ in entries)))
        for tag in panel_tags:
            members = [(r, s) for r, tags, s in entries if tag in tags]
            summaries[strategy, tag].append((type_id, members))
        for a, b in combinations(panel_tags, 2):
            left = [(r, s) for r, tags, s in entries if a in tags and b not in tags]
            right = [(r, s) for r, tags, s in entries if b in tags and a not in tags]
            if not left or not right:
                continue
            values = [win_share(x, y) for _, x in left for _, y in right]
            comparisons.append(dict(strategy=strategy, type=type_id, panel=panel, paper=entries[0][0]["paper"],
                                    property_a=a, property_b=b, systems_a=" | ".join(r["configuration"] for r, _ in left),
                                    systems_b=" | ".join(r["configuration"] for r, _ in right), pairs=len(values),
                                    wins_a=values.count(1), exact_ties=values.count(0.5), losses_a=values.count(0),
                                    descriptive_share_a=round(mean(values), 6)))
    write("family_within_panel.csv", comparisons)
    results = []
    for (strategy, prop), panels in sorted(summaries.items()):
        rows = [r for _, members in panels for r, _ in members]
        assert len({t for t, _ in panels}) == len(panels)
        avgs = [mean(s for _, s in members) for _, members in panels]
        results.append(dict(strategy=strategy, property=prop, types=" | ".join(t for t, _ in panels),
                            n_types=len(panels),
                            n_direct_types=sum(m[0][0]["measurement"] == "direct" for _, m in panels),
                            n_components=len({r["component"] for r in rows}),
                            n_papers=len({r["paper"] for r in rows}),
                            n_cohorts=len({r["cohort"] for r in rows}),
                            n_systems=len({r["architecture"] for r in rows}),
                            n_configurations=len({r["configuration_id"] for r in rows}),
                            n_ranked_cells=len(rows), observed_type_mean=f"{mean(avgs):.6f}",
                            lowest_panel_mean=f"{min(avgs):.6f}", highest_panel_mean=f"{max(avgs):.6f}"))
    write("family_summaries.csv", results)


if __name__ == "__main__":
    main()
