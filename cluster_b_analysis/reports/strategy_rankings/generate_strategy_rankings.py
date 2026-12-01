"""Generate within-panel RQ3 rankings from the saved selection and source extracts."""
import csv
import re
from collections import defaultdict
from decimal import Decimal
from itertools import combinations
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPORTS = HERE.parent
DATA = REPORTS.parent / "data"
ROOT = REPORTS.parent.parent
STRATEGIES = {
    "Maximum architectures": "maximum_architectures",
    "MemOS inclusion": "memos_inclusion",
    "Minimum benchmarks": "minimum_benchmarks",
    "Maximum architecture overlap": "maximum_architecture_overlap",
}
# Targeted checks of local PDF pages, keyed to panel ID.
SOURCE_CHECKS = {
    "RQ3-046": "MRAgent Table 1, Claude winner 91.10% confirmed.",
    "RQ3-059": "MRAgent Table 1, Claude winner 90.19% confirmed.",
    "RQ3-075": "MRAgent Table 1, Claude winner 85.34% confirmed.",
    "RQ3-083": "MemBench Table 11, ku winner 0.625 confirmed.",
    "RQ3-063": "MemBench Table 11, mh winner 0.7 confirmed.",
    "RQ3-088": "Towards Root Memory Table 5, LightMem + RootMem winner 50.23% confirmed.",
    "RQ3-005": "Towards Root Memory Table 5 confirms all reported-score ties at 0.05%, 0.09% and 0.18%.",
    "RQ3-158": "MemGuard Table 2, both scores confirmed.",
    "RQ3-021": "Agent-Native Memory Figure 9(b) visually confirms the selected winner. Exact values use the validated extract.",
    "RQ3-032": "TRUSTMEM Figure 2(b), both scores confirmed.",
    "RQ3-036": "TRUSTMEM Figure 2(a), both scores confirmed.",
    "RQ3-040": "HaluMem Table 3 confirms the winner. It gives Mem0 54.60%, versus 27.81% in the validated extract. Mem0 stays fifth. Its source-based gap is 37.01 percentage points.",
}
DISCREPANCY_ID = "halumem-322a2a0289694b4"


def read(path):
    with path.open(newline="") as file:
        return list(csv.DictReader(file))


def write_csv(name, rows):
    with (HERE / name).open("w", newline="") as file:
        writer = csv.DictWriter(file, rows[0].keys(), lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def labels(text):
    return text.split(" | ") if text else []


def panel_metadata(row):
    return {key: value for key, value in row.items()
            if key not in {"strategy", "selection_status", "selection_justification"}}


def extract_llms(panel):
    path = ROOT / "results_rq2.md"
    lines = path.read_text().splitlines()
    prism = panel["hallucination_type_id"] == "P02"
    if prism:
        patterns = {
            "Claude-Opus-4.5": r"Claude-Opus-4\.5.*? / KM (\d+\.\d+)",
            "GPT-5.2": r"Lowest KM: GPT-5\.2 at (\d+\.\d+)%",
        }
    else:
        patterns = {name: rf"Closed-book PopQA correct:[^;]*?{re.escape(name)} (\d+\.\d+)%"
                    for name in labels(panel["comparable_llms"])}
    for name in labels(panel["comparable_llms"]):
        (line, value), = [(i, match[1]) for i, text in enumerate(lines, 1)
                          if (match := re.search(patterns[name], text))]
        yield dict(entity=name, entity_kind="LLM", evaluated_configuration=name, source_row=name,
                   source_column=panel["paper_metric_label"], architecture_version="", configuration_id="",
                   observation_id="", extract_locator=f"results_rq2.md#L{line}", pdf_page="",
                   paper_title=("PRISM: Probing Reasoning, Instruction, and Source Memory in LLM Hallucinations"
                                if prism else "Adaptive Chameleon or Stubborn Sloth: Revealing the Behavior of Large Language Models in Knowledge Conflicts"),
                   original_source_url="", score=value, score_as_printed=value + "%",
                   source_checked_score="", observation_note="Extract only. No validated observation ID or paper table identified.")


def architecture_observations(panel, observations, registry, edges):
    ids = labels(panel["observation_ids"])
    assert all(frozenset(pair) in edges for pair in combinations(ids, 2)), panel["panel_id"]
    fields = dict(paper_id="source_paper_id", block_id="block_id", benchmark="benchmark",
                  benchmark_version="benchmark_version", split="split", task="subtask", metric="evaluation_metric",
                  direction="metric_direction", unit="unit", backbone="backbone", judge="judge")
    members = [observations[i] for i in ids]
    assert {r["configuration_id"] for r in members} == set(labels(panel["configuration_ids"]))
    assert len({r["configuration_id"] for r in members}) == len(members)
    for r in members:
        assert r["verification"] == "verified" and all(r[k] == panel[v] for k, v in fields.items()), r
        printed = re.fullmatch(r"([+-]?\d+(?:\.\d+)?)(?:%|±\d+(?:\.\d+)?)?", r["score_as_printed"])
        value = printed[1] if printed and Decimal(printed[1]) == Decimal(r["score"]) else r["score"]
        if panel["panel_id"] == "RQ3-088":
            value = format(Decimal(value), ".2f")
        discrepancy = r["observation_id"] == DISCREPANCY_ID
        yield dict(entity=registry.get(r["architecture"]) or r["architecture"], entity_kind="architecture",
                   evaluated_configuration=r["architecture"], source_row=r["source_row"], source_column=r["source_column"],
                   architecture_version=r["architecture_version"], configuration_id=r["configuration_id"],
                   observation_id=r["observation_id"], extract_locator="", pdf_page=r["pdf_page"], paper_title=r["paper_title"],
                   original_source_url=r["source_url"], score=value, score_as_printed=r["score_as_printed"],
                   source_checked_score="54.60" if discrepancy else "",
                   observation_note="Source discrepancy. See panel note." if discrepancy else "")


def rank_panel(panel, members):
    is_llm = bool(int(panel["comparable_llm_count"]))
    expected = labels(panel["comparable_llms" if is_llm else "comparable_architectures"])
    count = int(panel["comparable_llm_count" if is_llm else "comparable_architecture_count"])
    assert sorted(r["entity"] for r in members) == sorted(expected) and len(members) == count
    assert panel["metric_direction"] in {"higher", "lower"}
    sign = -1 if panel["metric_direction"] == "higher" else 1
    ordered = sorted(members, key=lambda r: (sign * Decimal(r["score"]), r["entity"]))
    best = Decimal(ordered[0]["score"])
    prior = None
    rank = 0
    results = []
    for position, row in enumerate(ordered, 1):
        value = Decimal(row["score"])
        assert value.is_finite()
        if value != prior:
            rank = position
        prior = value
        results.append(panel | row | dict(
            rank=rank, panel_size=count, performance_gap=format(abs(value - best), "f"),
            source_checked_gap=(format(sign * (Decimal(row["source_checked_score"]) - best), "f")
                                if row["source_checked_score"] else ""),
            gap_unit="percentage points" if panel["unit"] == "percent" else panel["unit"],
            panel_source_check=SOURCE_CHECKS.get(panel["panel_id"], "Verified against repository extract only.")))
    return results


def table(head, rows):
    def escape(value):
        return str(value).replace("|", r"\|").replace("\n", " ")
    return "\n".join("| " + " | ".join(map(escape, row)) + " |"
                     for row in [head, ["---"] * len(head), *rows]) + "\n"


def score(row):
    return row["score"] + ("%" if row["unit"] == "percent" else "")


def config(row):
    return " · ".join(dict.fromkeys(filter(None, [row["evaluated_configuration"],
                                                  row["architecture_version"], row["source_row"]])))


def panel_report(panel, results):
    title = f'{panel["hallucination_type_id"]} {panel["hallucination_type_name"]}'
    if not results:
        return f'### {title}\n\n**Unrankable.** {panel["selection_justification"]}\n\n'
    first = results[0]
    conditions = " · ".join(f"{label} {panel[key]}" for label, key in
                            [("Version", "benchmark_version"), ("Split", "split"), ("Backbone", "backbone"),
                             ("Judge", "judge"), ("Protocol", "protocol")] if panel[key])
    return (f'### {title}\n\n'
            f'**{panel["benchmark"]}** · {panel["citation_count"]} Google Scholar citations · {panel["panel_id"]} · '
            f'{first["panel_size"]} {"LLMs" if first["entity_kind"] == "LLM" else "architectures"}.\n\n'
            f'{first["paper_title"]}, {panel["source_table_or_figure"]}. '
            f'{panel["subtask"]}. **{panel["evaluation_metric"]}** '
            f'({panel["metric_direction"]} is better, {panel["measurement"]} measurement). '
            f'Paper label {panel["paper_metric_label"] or "unverified in extract"}.\n\n'
            f'{conditions}.\n\n{first["panel_source_check"]}\n\n'
            + table(["Rank", "Architecture / LLM", "Evaluated configuration", "Metric value",
                     f'Gap ({first["gap_unit"]})'],
                    [[r["rank"], r["entity"], config(r), score(r), r["performance_gap"]] for r in results])
            + "\n")


def profile_rows(strategy, panels, ranked, kind):
    types = [t for t, p in panels.items() if p["panel_id"]
             and ranked[p["panel_id"]][0]["entity_kind"] == kind]
    participants = defaultdict(dict)
    for t in types:
        for row in ranked[panels[t]["panel_id"]]:
            participants[row["entity"]][t] = row
    for name, entries in sorted(participants.items()):
        row = dict(strategy=strategy, entity_kind=kind, entity=name, participation_count=len(entries),
                   participating_types=" | ".join(entries), first_places=sum(r["rank"] == 1 for r in entries.values()),
                   top_three=sum(r["rank"] <= 3 for r in entries.values()))
        row.update({t: f'{entries[t]["rank"]}/{entries[t]["panel_size"]}' if t in entries else "—" for t in types})
        yield row


def strategy_report(strategy, panels, ranked, profiles):
    text = f"# {strategy} rankings\n\n[Four-strategy comparison](strategy_ranking_comparison.md)\n\n"
    if strategy in {"Maximum architectures", "Minimum benchmarks"}:
        text += "Maximum architectures and minimum benchmarks select identical panels and reuse the same calculated rankings.\n\n"
    text += ("Ranks use reported point estimates and competition ranking for exact ties. "
             "Percentage gaps are percentage points. Rankings describe each selected endpoint. "
             "They provide no statistical test of score differences.\n\n")
    for section, condition in [
        ("Memory architecture rankings", lambda p: int(p["comparable_architecture_count"] or 0) > 0),
        ("Underlying LLM rankings", lambda p: int(p["comparable_llm_count"] or 0) > 0),
        ("Unrankable types", lambda p: not p["panel_id"]),
    ]:
        text += f"## {section}\n\n"
        for panel in panels.values():
            if condition(panel):
                text += panel_report(panel, ranked.get(panel["panel_id"], []))
    text += "## Performance profiles\n\nCells show rank/panel size. An em dash marks absence from the selected panel. Top three counts include ties and can include every participant in a small panel.\n\n"
    for kind, title in [("architecture", "Memory architectures"), ("LLM", "Underlying LLMs")]:
        group = [r for r in profiles if r["entity_kind"] == kind]
        types = [k for k in group[0] if re.fullmatch("[PLE]\\d{2}", k)]
        text += f"### {title}\n\n" + table(
            ["Entity", *types, "Types entered", "First places", "Top three"],
            [[r["entity"], *(r[t] for t in types), r["participation_count"], r["first_places"], r["top_three"]] for r in group]) + "\n"
    return text.rstrip() + "\n"


def comparison_report(plans, ranked):
    base = plans["Maximum architectures"]
    text = "# RQ3 rankings across four benchmark-selection strategies\n\n"
    text += "\n".join(f"- [{strategy}]({slug}_rankings.md)" for strategy, slug in STRATEGIES.items())
    arch_count = sum(r["entity_kind"] == "architecture" for rows in ranked.values() for r in rows)
    llm_count = sum(r["entity_kind"] == "LLM" for rows in ranked.values() for r in rows)
    text += (f"\n\nThe four strategies reuse **{len(ranked)} unique panels** with {arch_count} architecture observations "
             f"and {llm_count} underlying LLM observations. Maximum architectures and minimum benchmarks "
             "agree on every selected panel. Ranks and gaps use point estimates within each panel. "
             "Different panel metrics have their own scales and comparison rosters.\n\n")
    for title, types in [
        ("Memory architecture winners", [t for t, p in base.items() if int(p["comparable_architecture_count"] or 0)]),
        ("Underlying LLM winners", [t for t, p in base.items() if int(p["comparable_llm_count"] or 0)]),
        ("Unrankable types", [t for t, p in base.items() if not p["panel_id"]]),
    ]:
        text += f"## {title}\n\n"
        grid = []
        for t in types:
            cells = []
            for plan in plans.values():
                panel = plan[t]
                winners = [r for r in ranked.get(panel["panel_id"], []) if r["rank"] == 1]
                names = " / ".join(r["evaluated_configuration"] for r in winners)
                cells.append(f'{panel["benchmark"]} · {panel["panel_id"]} · {names} {score(winners[0])} '
                             f'({panel["evaluation_metric"]})' if winners else "Unrankable")
            grid.append([f'{t} {base[t]["hallucination_type_name"]}', *cells])
        text += table(["Type", *plans], grid) + "\n"
    text += """## Where the winners change

- **L01.** MemOS inclusion selects the HaluMem-Medium omission-rate panel, where MemOS leads with 17.59% among five designs. The other strategies use Claude-based LoCoMo single-hop judged accuracy, where MRAgent leads with 91.10% among five designs. Mem0 is the only shared lineage. The endpoints and protocols differ.
- **L02.** Maximum overlap selects MemBench multi-hop participation accuracy, where MemoryBank leads with 0.7 among four Qwen2.5-based designs. The other strategies select Claude-based LoCoMo multi-hop judged accuracy, where MRAgent leads with 90.19% among five designs. The rosters are disjoint and the protocols differ.
- **E02.** TACITREE and T-Mem tie at the reported fabrication-trap rate of 0.05%. Exact reported-score ties use competition ranking. The scores alone establish no statistical equivalence.
- **P03, P04 and E01.** The current evidence supplies no eligible panel under the common screen.

## Numerical verification

Targeted local PDF checks covered the tabular winners, the TRUSTMEM figure values and all three IMLogic E02 tie groups. Agent-Native Memory Figure 9(b) visibly supports MemOS as the E03 winner. The bar figure leaves exact values to the validated extract. P01 and P02 use the existing RQ2 extracts. Their original table locations remain unverified and the CSV gives the extract lines in place of observation IDs.

**HaluMem discrepancy.** HaluMem Table 3 on PDF page 11 gives Mem0 a Medium QA omission rate of 54.60%. Validated observation `halumem-322a2a0289694b4` records 27.81%, which produces a 10.22 percentage-point gap from MemOS. The table value produces a 37.01 percentage-point gap. Mem0 is fifth in either case. The rankings retain the validated score for reproducibility and record the paper value separately. Use the paper value when citing Mem0’s source result.

## Data and reproduction

- [Unique panel rankings](unique_panel_rankings.csv)
- [Rankings by strategy](strategy_architecture_rankings.csv)
- [Architecture and LLM profiles](architecture_ranking_profiles.csv)
- [Python generator](generate_strategy_rankings.py)

Run `python -B cluster_b_analysis/reports/strategy_rankings/generate_strategy_rankings.py` from the repository root. Profile cells use rank/panel size. An em dash means the entity is absent from that selected panel. Blank type columns belong to the other entity class. Participation, first places and top-three counts describe these selected panels only.
"""
    (HERE / "strategy_ranking_comparison.md").write_text(text)


def main():
    plans = {name: {} for name in STRATEGIES}
    panels = {}
    for row in read(REPORTS / "multi_strategy_benchmark_mapping.csv"):
        if row["strategy"] not in plans:
            continue
        plans[row["strategy"]][row["hallucination_type_id"]] = row
        if row["panel_id"]:
            panel = panel_metadata(row)
            assert panels.setdefault(row["panel_id"], panel) == panel

    base = plans["Maximum architectures"]
    expected_changes = [set(), {"L01"}, set(), {"L02"}]
    for plan, changes in zip(plans.values(), expected_changes):
        assert len(plan) == 15 and set(plan) == set(base)
        assert {t for t, p in plan.items() if not p["panel_id"]} == {"P03", "P04", "E01"}
        assert {t for t, p in plan.items() if int(p["comparable_llm_count"] or 0)} == {"P01", "P02"}
        assert {t for t, p in plan.items() if p["panel_id"] != base[t]["panel_id"]} == changes
    assert len(panels) == 14

    observations = {r["observation_id"]: r for r in read(DATA / "validated_results.csv")}
    registry = {r["system_label"]: r["design_lineage_label"] for r in read(DATA / "architecture_registry.csv")}
    edges = {frozenset((r["left_observation"], r["right_observation"]))
             for r in read(DATA / "comparability.csv") if r["status"] == "Directly comparable"}
    ranked = {}
    for key, panel in panels.items():
        members = (extract_llms(panel) if int(panel["comparable_llm_count"]) else
                   architecture_observations(panel, observations, registry, edges))
        ranked[key] = rank_panel(panel, list(members))
    write_csv("unique_panel_rankings.csv", [row for rows in ranked.values() for row in rows])
    write_csv("strategy_architecture_rankings.csv", [
        {"strategy": strategy} | row for strategy, plan in plans.items()
        for panel in plan.values() for row in ranked.get(panel["panel_id"], [])
    ])
    profiles = []
    for strategy, plan in plans.items():
        group = [r for kind in ("architecture", "LLM") for r in profile_rows(strategy, plan, ranked, kind)]
        profiles.extend(group)
        (HERE / f"{STRATEGIES[strategy]}_rankings.md").write_text(strategy_report(strategy, plan, ranked, group))
    types = [t for t, p in base.items() if p["panel_id"]]
    write_csv("architecture_ranking_profiles.csv", [
        {k: v for k, v in r.items() if k not in types} | {t: r.get(t, "") for t in types} for r in profiles
    ])
    comparison_report(plans, ranked)


if __name__ == "__main__":
    main()
