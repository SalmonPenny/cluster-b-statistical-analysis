"""Reproduce the RQ3 panel inventory and five mappings using the citation snapshot.

Run with Python 3 from any directory. This script uses no performance scores
for selection and performs no network requests.
"""
import csv
import json
import re
from collections import Counter, defaultdict
from itertools import combinations, product
from math import comb, prod
from pathlib import Path
from statistics import mean, median

import benchmark_selection as previous

HERE = Path(__file__).resolve().parent
DATA = HERE.parent / "data"
STRATEGIES = ("Citation-based", "Maximum architectures", "MemOS inclusion",
              "Minimum benchmarks", "Maximum architecture overlap")
PARAMETRIC_EXTRACTS = (
    ("P01", "Adaptive Chameleon or Stubborn Sloth", "Closed-book PopQA calibration",
     "Closed-book PopQA accuracy", "higher", "proxy",
     ("ChatGPT", "GPT-4", "Llama2-70B", "Llama2-7B", "PaLM2"),
     "Knowledge Conflicts (Xie 2023) · Key results",
     "Closed-book calibration on PopQA. Count includes the five LLMs with explicit model-specific scores in the extract."),
    ("P02", "PRISM", "Knowledge Missing (KM)", "Hallucination rate (%) · KM", "lower", "proxy",
     ("Claude-Opus-4.5", "GPT-5.2"), "PRISM · Key results",
     "Same main-study KM slice. The extract gives two identifiable model-specific KM scores. The complete roster by dimension and table number remain unverified."),
)


def read(path):
    with path.open(newline="") as file:
        return list(csv.DictReader(file))


def write(name, rows):
    with (HERE / name).open("w", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=rows[0].keys(), lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def labels(values):
    return " | ".join(sorted(set(filter(None, values))))


def json_compact(value):
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":"))


def eligible_edges(observations):
    fields = ("paper_id", "block_id", "benchmark", "benchmark_version", "split", "task",
              "metric", "unit", "direction", "mode", "backbone", "judge")
    panels = defaultdict(dict)
    for edge in read(DATA / "comparability.csv"):
        if edge["status"] != "Directly comparable":
            continue
        left = observations.get(edge["left_observation"])
        right = observations.get(edge["right_observation"])
        if left is None or right is None or not left["mode"] or not left["backbone"]:
            continue
        key = tuple(left[k] for k in fields)
        if key != tuple(right[k] for k in fields):
            continue
        names = {left["lineage"], right["lineage"]}
        if len(names) != 2 or names & (previous.CONTROLS | {""}):
            continue
        if {left["role"], right["role"]} & {"oracle", "reference"}:
            continue
        # Keep edges at observation/configuration level until after finding cliques.
        pair = tuple(sorted((left["observation_id"], right["observation_id"])))
        panels[key][pair] = edge["evidence_type"]
    return panels


def maximal_cliques(edges):
    """Enumerate maximal mutually comparable observation groups."""
    neighbors = defaultdict(set)
    for a, b in edges:
        neighbors[a].add(b)
        neighbors[b].add(a)

    def visit(chosen, remaining, skipped):
        if not remaining and not skipped:
            yield tuple(sorted(chosen))
            return
        pivot = min(remaining | skipped, key=lambda n: (-len(remaining & neighbors[n]), n))
        for node in sorted(remaining - neighbors[pivot]):
            yield from visit(chosen | {node}, remaining & neighbors[node], skipped & neighbors[node])
            remaining.remove(node)
            skipped.add(node)

    yield from visit(set(), set(neighbors), set())


def candidates(names, bibliography):
    mappings, _, _, obs, _ = previous.load()
    rows = []
    for key, edges in sorted(eligible_edges(obs).items()):
        paper, block, benchmark, version, split, task, metric, unit, direction, mode, backbone, judge = key
        for ids in maximal_cliques(edges):
            members = [obs[i] for i in ids]
            designs = sorted({r["lineage"] for r in members})
            assert len(ids) == len(designs) >= 2
            decision_types = labels(edges[pair] for pair in combinations(ids, 2))
            rows.append(dict(
                hallucination_type_id=mode, hallucination_type_name=names[mode],
                benchmark=benchmark, benchmark_version=version, split=split, subtask=task,
                evaluation_metric=metric, paper_metric_label=labels(r["source_column"] for r in members),
                metric_direction=direction, unit=unit,
                measurement="direct" if {r["measurement"] for r in members} == {"direct"} else "proxy",
                comparability="direct · audited observation pairs",
                comparable_architecture_count=len(designs), comparable_architectures=labels(designs),
                comparable_llm_count=0, comparable_llms="", memos_included="MemOS" in designs,
                backbone=backbone, judge=judge, block_id=block,
                protocol=labels(r["judging_protocol"] for r in members),
                source_paper_id=paper, source_table_or_figure=labels(r["table_id"] for r in members),
                source_reference=f"../data/validated_results.csv · {paper} · {block}",
                limitations=labels(r["limitations"] for r in members),
                observation_ids=labels(ids), configuration_ids=labels(r["configuration_id"] for r in members),
                documentation_fields=sum(bool(v) for v in (version, split, judge,
                    labels(r["judging_protocol"] for r in members))), ledger_evidence_types=decision_types,
            ))
    for mode, benchmark, task, metric, direction, measurement, models, reference, limitations in PARAMETRIC_EXTRACTS:
        assert (benchmark, mode) in mappings
        rows.append(dict(
            hallucination_type_id=mode, hallucination_type_name=names[mode],
            benchmark=benchmark, benchmark_version="v2" if benchmark == "PRISM" else "",
            split="", subtask=task, evaluation_metric=metric, paper_metric_label="KM" if mode == "P02" else "",
            metric_direction=direction, unit="percent", measurement=measurement,
            comparability="direct · shared study endpoint in extract",
            comparable_architecture_count=0, comparable_architectures="",
            comparable_llm_count=len(models), comparable_llms=labels(models),
            memos_included=False, backbone="", judge="", block_id=f"extract-{mode.lower()}",
            protocol="Main study, same reported subtask",
            source_paper_id="prism" if mode == "P02" else "xie-knowledge-conflicts",
            source_table_or_figure="Unverified in extract",
            source_reference=f"../../results_rq2.md · {reference}", limitations=limitations,
            observation_ids="", configuration_ids="", documentation_fields=int(benchmark == "PRISM"),
            ledger_evidence_types="",
        ))

    rows.sort(key=lambda r: (r["hallucination_type_id"], r["benchmark"], r["block_id"],
                             r["evaluation_metric"], r["comparable_architectures"], r["observation_ids"]))
    maxima = {}
    for r in rows:
        key = (r["benchmark"], r["hallucination_type_id"])
        maxima[key] = max(maxima.get(key, 0), breadth(r))
    for i, r in enumerate(rows, 1):
        bibliographic = bibliography[r["benchmark"]]
        r.update(
            panel_id=f"RQ3-{i:03d}",
            is_largest_benchmark_type_panel=breadth(r) == maxima[r["benchmark"], r["hallucination_type_id"]],
            citation_count=bibliographic["citation_count"],
            citation_source=bibliographic["citation_database"],
            citation_status=bibliographic["citation_status"],
            citation_source_url=bibliographic["source_url"],
        )
    return rows


def breadth(row):
    return row["comparable_architecture_count"] or row["comparable_llm_count"]


def arches(row):
    return tuple(filter(None, row["comparable_architectures"].split(" | ")))


def cited(row):
    value = row["citation_count"]
    return int(value) if value != "" else -1  # missing sorts after verified zero


def local_order(row):
    return (-breadth(row), row["measurement"] != "direct", -cited(row),
            -row["documentation_fields"], row["panel_id"])


def recurring(choice):
    use = Counter(a for row in choice for a in arches(row))
    same_pair = Counter(pair for row in choice for pair in combinations(arches(row), 2))
    return dict(
        architecture_type_cells=sum(use.values()),
        distinct_architectures=len(use),
        architectures_once=sum(n == 1 for n in use.values()),
        architectures_at_least_2=sum(n >= 2 for n in use.values()),
        architectures_at_least_3=sum(n >= 3 for n in use.values()),
        architectures_at_least_4=sum(n >= 4 for n in use.values()),
        architectures_at_least_5=sum(n >= 5 for n in use.values()),
        repeated_appearances=sum(n-1 for n in use.values()),
        cross_type_overlap=sum(comb(n, 2) for n in use.values()),
        recurring_competitor_pairs=sum(n >= 2 for n in same_pair.values()),
        competitor_pair_cross_type_overlap=sum(comb(n, 2) for n in same_pair.values()),
        types_by_architecture={a: [r["hallucination_type_id"] for r in choice if a in arches(r)]
                               for a in sorted(use)},
        types_by_recurring_competitor={" + ".join(pair): [r["hallucination_type_id"] for r in choice
                                       if set(pair) <= set(arches(r))]
                                      for pair, n in sorted(same_pair.items()) if n >= 2},
    )


def reduce_options(groups, signature):
    """Equivalent choices share all global objectives after retaining the best local options."""
    result = []
    for _, options in sorted(groups.items()):
        best = {}
        for row in sorted(options, key=local_order):
            best.setdefault(signature(row), row)
        result.append(list(best.values()))
    return result


def global_ties(choice):
    return (sum(r["measurement"] == "direct" for r in choice),
            sum(cited(r) >= 0 for r in choice),
            sum(max(cited(r), 0) for r in choice),
            sum(r["documentation_fields"] for r in choice))


def minimum_cover(groups):
    benchmarks = sorted({r["benchmark"] for options in groups.values() for r in options})
    strict_types = set(groups)
    covered = {b: {t for t, opts in groups.items() if any(r["benchmark"] == b for r in opts)}
               for b in benchmarks}
    for size in range(1, len(benchmarks)+1):
        covers = [set(subset) for subset in combinations(benchmarks, size)
                  if set().union(*(covered[b] for b in subset)) == strict_types]
        if covers:
            break

    def objective(choice):
        s = recurring(choice)
        return (s["architecture_type_cells"], s["cross_type_overlap"], *global_ties(choice))

    alternatives = []
    for cover in covers:
        available = {t: [r for r in opts if r["benchmark"] in cover] for t, opts in groups.items()}
        # The primary within-cover tie objective is additive. Smaller panels
        # cannot attain the maximum architecture-type count for this cover.
        finalists = {t: [r for r in opts if r["comparable_architecture_count"] ==
                         max(x["comparable_architecture_count"] for x in opts)]
                     for t, opts in available.items()}
        pools = reduce_options(finalists, lambda r: (r["benchmark"], arches(r)))
        best = max(product(*pools), key=objective)
        alternatives.append((sorted(cover), objective(best), best))
    selected = max(alternatives, key=lambda x: x[1])[2]
    return selected, alternatives


def maximum_overlap(groups, maxima, *, guard=True):
    # Guard against substantial shrinkage of any ranking. A two-design panel
    # already at the maximum keeps both designs. Wider panels may lose one.
    guarded = {t: [r for r in opts if breadth(r) >= max(2, breadth(maxima[t])-1)]
               for t, opts in groups.items()}
    pools = reduce_options(guarded if guard else groups, arches)
    main_best = cross_best = None
    main_score = cross_score = None
    for choice in product(*pools):
        design_sets = [arches(row) for row in choice]
        counts = Counter(a for panel in design_sets for a in panel)
        pairs = Counter(pair for panel in design_sets for pair in combinations(panel, 2))
        recurring_designs = sum(n >= 2 for n in counts.values())
        repeated = sum(counts.values()) - len(counts)
        cross = sum(comb(n, 2) for n in counts.values())
        recurring_pairs = sum(n >= 2 for n in pairs.values())
        score = (recurring_designs, repeated, recurring_pairs, len(counts),
                 sum(counts.values()), cross, *global_ties(choice))
        alt_score = (cross, *score)
        if main_score is None or score > main_score:
            main_best, main_score = choice, score
        if cross_score is None or alt_score > cross_score:
            cross_best, cross_score = choice, alt_score
    return main_best, cross_best, prod(map(len, pools))


def group_choice(choice):
    return {r["hallucination_type_id"]: r for r in choice}


def citation_choice(options):
    known = [r for r in options if cited(r) >= 0]
    if known:
        row = min(known, key=lambda r: (-cited(r), -breadth(r), r["measurement"] != "direct",
                                        -r["documentation_fields"], r["panel_id"]))
        status = "provisional" if any(cited(r) < 0 and r["benchmark"] != row["benchmark"] for r in options) else "resolved"
        return row, status
    benchmarks = {r["benchmark"] for r in options}
    status = "citation unavailable · only eligible benchmark" if len(benchmarks) == 1 else "provisional · breadth fallback"
    return min(options, key=local_order), status


def summary(strategy, choice, statuses, cover_details, alt_overlap, overlap_examined, unguarded):
    architectures = [r["comparable_architecture_count"] for r in choice if arches(r)]
    llms = {name for r in choice for name in r["comparable_llms"].split(" | ") if name}
    stats = recurring(choice)
    return dict(strategy=strategy, rankable_types_covered=len(choice),
                architecture_rankable_types=len(architectures), llm_rankable_types=len(choice)-len(architectures),
                distinct_benchmarks=len({r["benchmark"] for r in choice}),
                distinct_panel_source_papers=len({r["source_paper_id"] for r in choice}),
                distinct_llms=len(llms), mean_architectures_per_architecture_type=round(mean(architectures), 2),
                median_architectures_per_architecture_type=median(architectures),
                direct_measurement_types=sum(r["measurement"] == "direct" for r in choice),
                proxy_measurement_types=sum(r["measurement"] == "proxy" for r in choice),
                memos_types=sum(r["memos_included"] for r in choice),
                memos_type_ids=labels(r["hallucination_type_id"] for r in choice if r["memos_included"]),
                provisional_citation_types=sum(s.startswith("provisional") for s in statuses.values()),
                **{k: json_compact(v) if isinstance(v, dict) else v for k,v in stats.items()},
                equally_minimal_benchmark_sets=json_compact(cover_details) if cover_details else "",
                overlap_assignments_examined=overlap_examined,
                cross_overlap_alternative=json_compact(alt_overlap) if alt_overlap else "",
                unguarded_recurrence_sensitivity=json_compact(unguarded) if unguarded else "")


def main():
    names = dict(re.findall(r"^\| \*\*([PLE]\d\d) (.*?)\*\*", (HERE/"original_failure_mode_taxonomy.md").read_text(), re.M))
    citations = {r["benchmark"]: r for r in read(HERE/"benchmark_citation_metadata.csv")}
    inventory = candidates(names, citations)
    groups = defaultdict(list)
    for row in inventory:
        groups[row["hallucination_type_id"]].append(row)
    architecture_groups = {t: opts for t, opts in groups.items() if any(arches(r) for r in opts)}
    llm_groups = {t: opts for t, opts in groups.items() if t not in architecture_groups}
    assert all(arches(r) for opts in architecture_groups.values() for r in opts)

    citation = {t: citation_choice(opts) for t, opts in groups.items()}
    statuses = {t: result[1] for t, result in citation.items()}
    largest = {t: min(opts, key=local_order) for t, opts in groups.items()}
    memos = {t: min(opts, key=lambda r: (not r["memos_included"], *local_order(r))) for t, opts in groups.items()}
    minimal, covers = minimum_cover(groups)
    overlap, cross, examined = maximum_overlap(architecture_groups, largest)
    unguarded_choice, _, unguarded_examined = maximum_overlap(architecture_groups, largest, guard=False)
    llm_choices = tuple(largest[t] for t in sorted(llm_groups))
    plans = ({t: result[0] for t, result in citation.items()}, largest, memos,
             group_choice(minimal), group_choice(overlap+llm_choices))
    cover_details = [
        {"benchmarks": b, "architecture_type_cells": score[0], "cross_type_overlap": score[1],
         "panels": {r["hallucination_type_id"]: r["panel_id"] for r in choice}}
        for b, score, choice in covers
    ]
    cross_details = {"panels": {r["hallucination_type_id"]: r["panel_id"] for r in cross+llm_choices},
                     "statistics": recurring(cross)}
    unguarded_details = {"assignments_examined": unguarded_examined,
        "panels": {r["hallucination_type_id"]: r["panel_id"] for r in unguarded_choice+llm_choices},
        "statistics": recurring(unguarded_choice)}
    reasons = ("Select by citations where available. Use a labeled breadth fallback when all competing counts are unavailable.",
               "Largest mutually comparable panel. Prefer direct measurement, citations and documentation in that order.",
               "Prefer a strict MemOS-inclusive panel. Then maximize comparable panel size.",
               "Exact minimum benchmark cover. Maximize architecture–type cells, then cross-type overlap.",
               "Exact maximum recurrence subject to losing at most one design per ranking relative to the maximum.")
    excluded = {"E01": "Separate scores exist, but no eligible directional panel of distinct named designs or LLMs was confirmed on the mapped task.",
                "P03": "No verified equivalent-cue comparison panel.",
                "P04": "No verified sequential correction comparison panel."}
    summaries, mapping = [], []
    template = inventory[0]
    for strategy, plan, reason in zip(STRATEGIES, plans, reasons):
        assert plan.keys() == groups.keys()
        chosen = [plan[t] for t in names if t in plan]
        summaries.append(summary(strategy, chosen, statuses if strategy == STRATEGIES[0] else {},
                                 cover_details if strategy == STRATEGIES[3] else [],
                                 cross_details if strategy == STRATEGIES[4] else {},
                                 examined if strategy == STRATEGIES[4] else "",
                                 unguarded_details if strategy == STRATEGIES[4] else {}))
        for t, name in names.items():
            row = plan.get(t)
            assert row or t in excluded
            data = row or (dict.fromkeys(template, "") | dict(
                hallucination_type_id=t, hallucination_type_name=name, memos_included=False))
            selection_status = statuses.get(t, "") if strategy == STRATEGIES[0] else "selected"
            justification = reason
            if row is not None and strategy == STRATEGIES[0] and cited(row) < 0:
                justification = ("Only one eligible benchmark in the common candidate set. Largest panel selected."
                                 if "only eligible" in selection_status else
                                 "All competing citation counts unavailable. Provisional breadth fallback, then measurement directness.")
            if row is not None and strategy == STRATEGIES[2] and not row["memos_included"]:
                justification = "No eligible panel includes MemOS. Largest comparable panel selected."
            if row is not None and strategy == STRATEGIES[4] and t in llm_groups:
                justification = "Largest comparable underlying LLM panel. Excluded from architecture overlap."
            mapping.append(dict(strategy=strategy, selection_status=selection_status if row else "unrankable",
                                selection_justification=justification if row else excluded[t], **data))
    write("benchmark_selection_candidates.csv", inventory)
    write("multi_strategy_benchmark_mapping.csv", mapping)
    write("benchmark_selection_strategy_summary.csv", summaries)
    print(f"{len(inventory)} panels, {len(groups)} rankable types, {len(covers)} minimum covers, {examined} overlap assignments")


if __name__ == "__main__":
    main()
