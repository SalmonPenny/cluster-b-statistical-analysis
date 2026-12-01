"""Inventory and select RQ3 benchmark evidence using the original P/L/E taxonomy.

Run with Python 3 from any directory. The CSV outputs are written beside this script.
"""
import csv
from collections import Counter, defaultdict
from itertools import combinations
from pathlib import Path

HERE = Path(__file__).resolve().parent
DATA = HERE.parent / "data"

# Generic experimental controls, or individual retrieval components without a
# named memory design. Preserve their cells in Matrix B but exclude from breadth.
CONTROLS = set("""BM25|Conversation Summary|Draft only|Entity-Linked Graph|Flat History|
Full Memory|Graph Memory|Hierarchical Cluster-Tree|Human|Long Context|No External Memory|
No History|Oracle|Qwen3-Embedding-4B|Query Reconstruction + Reranker|RAG|Reranker|
Similarity-Linked Graph|Sliding Window|Summarization|all-MiniLM-L6-v2|text-embedding-3-small""".replace("\n", "").split("|"))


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


def eligible(row):
    return row["verification"] == "verified" and row["synthesis_exclude"] == "no"


def key(r):
    return tuple(r[field] for field in ("paper_id", "table_id", "block_id", "benchmark", "task", "metric"))


def classify(r):
    """Match only mode-specific outcomes. Generic QA totals stay unassigned."""
    b, t, m = r["benchmark"], r["task"].lower(), r["metric"].lower()
    ranking = m.startswith(("recall@", "ndcg@")) or m == "evidence recall"
    if b == "LongMemEval":
        by_task = {"single-session user": "L01", "single-session assistant": "L01",
                   "multi-session reasoning": "L02", "multi-session": "L02",
                   "temporal reasoning": "L03", "knowledge update": "L04",
                   "single-session preference": "L05"}
        if m == "strict unfaithfulness":
            return "E02", "direct"
        if ranking:
            return "E03", "direct"
        return by_task.get(t.replace("-", " "), by_task.get(t, "")), "proxy"
    if b == "LoCoMo":
        if ranking:
            return "E03", "direct"
        if m in {"accuracy", "answer f1", "llm-judge", "exact match"}:
            match = {"single-hop": "L01", "multi-hop": "L02", "temporal": "L03", "adversarial": "L06"}
            return match.get(t, ""), "direct" if t == "adversarial" and m != "answer f1" else "proxy"
    if b == "RealMem":
        if t == "ranked session retrieval" and ranking:
            return "E03", "direct"
        if m == "qa score":
            return {"single-session": "L01", "static retrieval": "L01", "multi-session": "L02",
                    "temporal reasoning": "L03", "dynamic updating": "L04",
                    "proactive alignment": "L05"}.get(t, ""), "proxy"
    if b == "MemBench":
        if t == "factual" and ranking:
            return "E03", "direct"
        if m == "memory accuracy":
            return {"single-hop": "L01", "single-session-assistant": "L01", "aggregative": "L02",
                    "comparative": "L02", "multi-hop": "L02", "multi-session-assistant": "L02",
                    "knowledge-update": "L04", "preference": "L05", "emotion": "L05"}.get(t, ""), "proxy"
    if b == "ES-MemEval":
        if t == "overall" and ranking:
            return "E03", "direct"
        if m in {"answer f1", "bertscore", "llm-judge"}:
            return {"information-extraction": "L01", "temporal-reasoning": "L03", "user-modeling": "L05",
                    "abstention": "L06", "conflict-detection": "E01"}.get(t, ""), "proxy"
    if b == "HaluMem":
        return {("memory extraction", "extraction accuracy"): ("E04", "direct"),
                ("memory extraction", "false memory resistance"): ("E04", "direct"),
                ("memory extraction", "weighted recall"): ("E05", "direct"),
                ("memory updating", "hallucination rate"): ("E04", "direct"),
                ("memory updating", "omission rate"): ("E05", "direct"),
                ("question answering", "hallucination rate"): ("E02", "proxy"),
                ("question answering", "omission rate"): ("L01", "proxy")}.get((t, m), ("", ""))
    if b == "IMLogic":
        if ranking:
            return "E03", "direct"
        if m == "fabrication trap rate":
            return "E02", "direct"
        if m in {"accuracy", "generic trap rate", "preference trap rate"}:
            return "L05", "proxy"
    if b == "TWIST" and t == "output-time draft alignment":
        return "E01", "direct"
    if b == "LoCoMo-Plus" and t == "cognitive-awareness" and m == "constraint-consistency judge score":
        return "L05", "proxy"
    if b == "MSC":
        if t == "deep memory retrieval" and m in {"accuracy", "rouge-l recall"}:
            return "L01", "proxy"
        if t == "conversation opener" and m.startswith("sim-"):
            return "L05", "proxy"
    if b == "Mem-α validation set" and t == "memory consolidation transition":
        return {"hallucination rate": "E04", "corruption rate": "E04",
                "omission rate": "E05"}.get(m, ""), "direct"
    return "", ""


# Named designs from the narrative extracts are visible in Matrix B. They have
# no observation-level audit keys and cannot enter the strict comparison graph.
EXTRACT_METHODS = {
    "Natural Questions": ("MHM", "SFT", "DoLa"),
    "TruthfulQA": ("MHM", "DoLa", "MEND"),
    "ConFiQA": ("ParamMute", "Vanilla-RAG", "CK-PLUG"),
    "ConflictTQA": ("TCR",),
    "RAGTruth": ("SIRIN", "SelfCheckGPT", "LMvLM"),
    "WISE lifelong editing evaluation": ("WISE",),
}
EXTRACT_MODELS = {
    "Natural Questions": "Llama-2-7B-chat | Pythia-6.9B | GPT-J",
    "TruthfulQA": "Llama-2-7B-chat | GPT-J",
    "ConFiQA": "LLaMA3-8B-Instruct (ParamMute comparison) | LLaMA3-8B (CK-PLUG extract)",
    "ConflictTQA": "Llama-3-8B",
    "PRISM": "24 LLMs across the study, including GPT-5.2, Claude-Opus-4.5, Gemini-3-Pro and DeepSeek-V3.2",
    "Adaptive Chameleon or Stubborn Sloth": "GPT-4 | ChatGPT | PaLM2 | Qwen-7B | Llama2 and Vicuna variants",
    "RAGTruth": "GPT-4-0613 | GPT-3.5-turbo-0613 | Mistral-7B-Instruct | Llama-2-7B/13B/70B-chat",
    "MCPHallu": "14 LLMs, including GPT-4o, Claude Opus 4.6 and Gemini 3 Flash",
}
CONTROLS.update({"Vanilla-RAG", "SFT"})


def load():
    mappings = defaultdict(list)
    clusters = {}
    raw_map = read(HERE / "original_failure_mode_benchmark_mapping.csv")
    for row in raw_map:
        b = row["benchmark"]
        mappings[b, row["failure_mode_subcategory_id"]].append(row)
        clusters[b] = row["benchmark_cluster"]
    clusters["MemoryRewardBench"] = "B"  # complementary evaluand in the preceding taxonomy
    modes = sorted({mode for _, mode in mappings})
    anchors = {
        tuple(r[k] for k in ("paper_id", "table_id", "block_id", "benchmark", "dataset_task", "dataset_metric")):
        (r["failure_mode_subcategory_id"], "direct" if r["measurement"].startswith("direct") else "proxy")
        for r in raw_map if r["block_id"]
    }
    registry = {r["system_label"]: r["design_lineage_label"] for r in read(DATA / "architecture_registry.csv")}
    obs = {}
    by_benchmark = defaultdict(list)
    for r in read(DATA / "validated_results.csv"):
        if r["benchmark"] not in clusters:
            # Show extracted auxiliary workloads as inventory, without assigning types.
            clusters[r["benchmark"]] = "unassigned"
        by_benchmark[r["benchmark"]].append(r)
        if not eligible(r):
            continue
        r["lineage"] = registry.get(r["architecture"]) or r["architecture"]
        mode, measurement = anchors.get(key(r), classify(r))
        r["mode"] = mode if (r["benchmark"], mode) in mappings else ""
        r["measurement"] = measurement
        obs[r["observation_id"]] = r
    return mappings, clusters, modes, obs, by_benchmark


def comparison_edges(obs):
    direct = defaultdict(set)
    conditional = defaultdict(set)
    for edge in read(DATA / "comparability.csv"):
        left = obs.get(edge["left_observation"])
        right = obs.get(edge["right_observation"])
        if not left or not right or not left["mode"] or left["mode"] != right["mode"]:
            continue
        fields = ("benchmark", "task", "metric", "unit")
        if any(left[k] != right[k] for k in fields):
            continue
        a, b = sorted((left["lineage"], right["lineage"]))
        if a == b or a in CONTROLS or b in CONTROLS or not a:
            continue
        if left["role"] in {"oracle", "reference"} or right["role"] in {"oracle", "reference"}:
            continue
        tag = (left["mode"], a, b)
        benchmark = left["benchmark"]
        if edge["status"] == "Conditionally comparable":
            conditional[benchmark].add(tag)
        if edge["status"] == "Directly comparable":
            stratum = tuple(left[k] for k in ("paper_id", "block_id", "benchmark_version", "split", "backbone", "judge"))
            if stratum != tuple(right[k] for k in ("paper_id", "block_id", "benchmark_version", "split", "backbone", "judge")):
                conditional[benchmark].add(tag)
                continue
            direct[benchmark].add((tag, stratum, left["task"], left["metric"]))
    return direct, conditional


def matrices(mappings, clusters, modes, obs, by_benchmark, direct, conditional):
    coverage, designs, joints = [], [], []
    mode_rows = defaultdict(list)
    method_rows = defaultdict(list)
    stats = defaultdict(lambda: defaultdict(set))
    joint_evidence = defaultdict(list)
    numeric = {"direct_numeric", "proxy_numeric"}
    registry = {r["system_label"]: r["design_lineage_label"] for r in read(DATA / "architecture_registry.csv")}
    for r in obs.values():
        if r["mode"]:
            mode_rows[r["benchmark"], r["mode"]].append(r)
        method_rows[r["benchmark"], r["lineage"]].append(r)
        if r["paper_id"] == "sirin" and r["mode"] == "E02" and "SIRIN" in r["configuration_id"]:
            method_rows[r["benchmark"], "SIRIN"].append(r)
    for benchmark, entries in by_benchmark.items():
        for r in entries:
            if r["verification"] == "verified" and not eligible(r):
                lineage = registry.get(r["architecture"]) or r["architecture"]
                if lineage:
                    method_rows[benchmark, lineage].append(r | {"mode": "", "measurement": ""})
    for benchmark in sorted(clusters):
        s = stats[benchmark]
        has_mapping = any(b == benchmark for b, _ in mappings)
        excluded = [r for r in by_benchmark[benchmark] if r["verification"] == "verified" and not eligible(r)]
        for mode in modes:
            mapped = mappings[benchmark, mode]
            audited = mode_rows[benchmark, mode]
            extracted = [r for r in mapped if r["available_numerical_evidence"] == "extracted numbers"]
            if any(r["measurement"] == "direct" for r in audited) or any(
                r["measurement"].startswith("direct") for r in extracted
            ):
                state = "direct_numeric"
            elif audited or extracted:
                state = "proxy_numeric"
            elif mapped:
                state = "theoretical"
            elif has_mapping:
                state = "no_demonstrated_coverage"
            else:
                state = "unknown"
            excluded_mode = [r for r in excluded
                if classify(r)[0] == mode or (benchmark == "LOCCO" and mode == "L01")]
            if mapped:
                s["theory"].add(mode)
            if state in numeric or excluded_mode or (benchmark == "MemoryBench" and mode == "L04"):
                s["reported"].add(mode)
            if state in numeric:
                s["numeric"].add(mode)
            if audited:
                s["audited"].add(mode)
            if state == "direct_numeric":
                s["direct_numeric"].add(mode)
            coverage.append(dict(
                benchmark=benchmark, benchmark_cluster=clusters[benchmark], failure_mode_subcategory_id=mode,
                original_failure_mode_id=mode[0], coverage_status=state,
                audited_endpoint_count=len(audited), separated_numbers_reported=mode in s["reported"],
                excluded_descriptive_endpoints=labels(f"{r['task']}: {r['metric']}" for r in excluded_mode)
                    or ("Answer F1 feedback delta on reused LoCoMo" if benchmark == "MemoryBench" and mode == "L04" else ""),

                named_design_count=len({
                    r["lineage"] for r in audited if r["lineage"] not in CONTROLS and r["role"] not in {"oracle", "reference"}
                }),
                metrics=labels([r["metric"] for r in audited] + [r["evaluation_metric"] for r in mapped]),
                subtasks=labels([r["task"] for r in audited] + [r["benchmark_subtask"] for r in mapped]),
                source_reference=labels([r["source_reference"] for r in mapped] +
                    [f"validated_results.csv, {r['paper_id']} {r['table_id']}" for r in audited]),
            ))
        pairs = {tag for tag, *_ in direct[benchmark]}
        s["pairs"].update(pairs)
        s["direct_measure_pairs"].update(tag for tag, _, task, metric in direct[benchmark]
            if any(r["task"] == task and r["metric"] == metric and r["measurement"] == "direct"
                   for r in mode_rows[benchmark, tag[0]]))
        s["conditional"].update(conditional[benchmark] - pairs)
        scientific_designs = {a for b, a in method_rows if b == benchmark}
        for architecture in sorted(scientific_designs | set(EXTRACT_METHODS.get(benchmark, ()))):
            all_rows = method_rows[benchmark, architecture]
            nonmemory_evaluand = benchmark in {"LOCCO", "MemoryRewardBench"}
            named = bool(architecture and architecture not in CONTROLS and not nonmemory_evaluand)
            architecture_rows = [r for r in all_rows if r["role"] not in {"oracle", "reference"}]
            audited_modes = {r["mode"] for r in architecture_rows if r["mode"]}
            if named and architecture_rows:
                s["evaluated"].add(architecture)
            if named and audited_modes:
                s["designs"].add(architecture)
                for mode in audited_modes:
                    s["joints"].add((mode, architecture))
                    joint_evidence[mode, architecture].append((benchmark, [
                        r for r in architecture_rows if r["mode"] == mode
                    ]))
            for variant in sorted({(r["paper_id"], r["block_id"], r["configuration_id"],
                                    r["benchmark_version"], r["split"], r["backbone"], r["judge"],
                                    r["judging_protocol"]) for r in all_rows} or {("",)*8}):
                paper, block, config, version, split, backbone, judge, protocol = variant
                members = [r for r in all_rows if (r["paper_id"], r["block_id"], r["configuration_id"],
                            r["benchmark_version"], r["split"], r["backbone"], r["judge"],
                            r["judging_protocol"]) == variant]
                design_modes = {r["mode"] for r in members if r["mode"]}
                if members:
                    status = ("audited_mode_endpoint" if design_modes else "audited_other_endpoint"
                              if any(eligible(r) for r in members) else "verified_excluded")
                else:
                    status = "unverified_workload" if architecture == "WISE" else "narrative_extract_only"
                designs.append(dict(
                    benchmark=benchmark, benchmark_cluster=clusters[benchmark], architecture=architecture,
                    architecture_kind=("named_design" if named else "nonmemory_evaluand"
                                       if nonmemory_evaluand else "control_or_component"), status=status,
                    source_system_labels=labels(r["architecture"] for r in members), paper_id=paper,
                    block_id=block, configuration_id=config, benchmark_version=version, split=split,
                    backbone=backbone or (EXTRACT_MODELS.get(benchmark, "") if not members else ""), judge=judge,
                    judging_protocol=protocol, metrics=labels(r["metric"] for r in members),
                    failure_mode_subcategory_ids=labels(design_modes),
                    observation_ids=labels(r["observation_id"] for r in members),
                    source_reference=labels(f"validated_results.csv, {paper} {r['table_id']}" for r in members)
                        or ("MAPPING_RQ2_TO_RQ1.md, WISE" if architecture == "WISE" else "results_rq2.md"),
                ))
        # Explicit rows preserve backbone-only evidence without counting it as architecture breadth.
        if benchmark in EXTRACT_MODELS:
            designs.append(dict.fromkeys("benchmark benchmark_cluster architecture architecture_kind status source_system_labels paper_id block_id configuration_id benchmark_version split backbone judge judging_protocol metrics failure_mode_subcategory_ids observation_ids source_reference".split(), "") | dict(
                benchmark=benchmark, benchmark_cluster=clusters[benchmark], architecture_kind="backbone_evidence",
                status="narrative_extract_only", backbone=EXTRACT_MODELS[benchmark], source_reference="results_rq2.md",
            ))
    for (mode, architecture), evidence in sorted(joint_evidence.items()):
        direct_benchmarks = {b for b, _ in evidence if any(
            t == mode and architecture in (a, c) for t, a, c in stats[b]["pairs"])}
        conditional_benchmarks = {b for b, _ in evidence if any(
            t == mode and architecture in (a, c) for t, a, c in stats[b]["conditional"])}
        joints.append(dict(
            failure_mode_subcategory_id=mode, original_failure_mode_id=mode[0], architecture=architecture,
            benchmarks=labels(b for b, _ in evidence), direct_pair_benchmarks=labels(direct_benchmarks),
            conditional_pair_benchmarks=labels(conditional_benchmarks),
            measurement=labels(r["measurement"] for _, rs in evidence for r in rs),
            metrics=labels(r["metric"] for _, rs in evidence for r in rs),
            observation_ids=labels(r["observation_id"] for _, rs in evidence for r in rs),
        ))
    write("benchmark_coverage_matrix.csv", coverage)
    write("benchmark_architecture_coverage.csv", designs)
    write("failure_mode_architecture_coverage.csv", joints)
    return stats


def union_stats(group, stats):
    names = ("theory", "reported", "numeric", "audited", "direct_numeric", "designs", "evaluated", "joints",
             "pairs", "direct_measure_pairs", "conditional")
    return {name: set().union(*(stats[b][name] for b in group)) for name in names}


def profile(group, stats, direct):
    merged = union_stats(group, stats)
    pairs = merged["pairs"]
    by_mode = defaultdict(set)
    neighbors = defaultdict(set)
    modes_by_arch = defaultdict(set)
    for mode, a, b in pairs:
        by_mode[mode].update((a, b))
        neighbors[a].add(b)
        neighbors[b].add(a)
        modes_by_arch[a].add(mode)
        modes_by_arch[b].add(mode)
    # A size-three connected component is weaker than a common panel. Require
    # a confirmed three-way clique in one benchmark, task, metric and stratum.
    panels = defaultdict(set)
    for benchmark in group:
        for (mode, a, b), stratum, task, metric in direct[benchmark]:
            panels[benchmark, mode, stratum, task, metric].add((a, b))
    three = set()
    for (_, mode, _, _, _), edges in panels.items():
        vertices = sorted(set().union(*map(set, edges)))
        if any(all(pair in edges for pair in combinations(triple, 2)) for triple in combinations(vertices, 3)):
            three.add(mode)
    components = []
    remaining = set(neighbors)
    while remaining:
        component, pending = set(), {min(remaining)}
        while pending:
            a = pending.pop()
            component.add(a)
            pending.update(neighbors[a] - component)
        remaining -= component
        components.append(len(component))
    return dict(
        theory_modes=labels(merged["theory"]), reported_modes=labels(merged["reported"]),
        numeric_modes=labels(merged["numeric"]),
        audited_modes=labels(merged["audited"]), direct_numeric_modes=labels(merged["direct_numeric"]),
        broad_modes=labels(m[0] for m in merged["numeric"]), architectures=labels(merged["designs"]),
        evaluated_named_architectures=labels(merged["evaluated"]),
        type_architecture_cells=len(merged["joints"]), direct_pairs=len(pairs),
        conditional_only_pairs=len(merged["conditional"] - pairs),
        direct_measure_pairs=len(merged["direct_measure_pairs"]),
        modes_with_direct_pairs=labels(by_mode), modes_with_three_way_panel=labels(three),
        shared_benchmark_metrics=labels(f"{benchmark} {mode}: {task}, {metric}"
            for benchmark in group for (mode, _, _), stratum, task, metric in direct[benchmark]),
        direct_pairs_by_mode=labels(f"{mode}={sum(p[0] == mode for p in pairs)}" for mode in by_mode),
        cross_mode_architectures=labels(f"{a}: {', '.join(sorted(ms))}" for a, ms in modes_by_arch.items() if len(ms) > 1),
        component_sizes=" | ".join(map(str, sorted(components, reverse=True))),
        graph_components=len(components), largest_component=max(components, default=0),
    )


def optimize(stats, direct):
    # All benchmarks with separated numerical evidence are eligible. Theory-only
    # workloads remain in the individual ledger but cannot improve RQ3 evidence.
    pool = sorted(b for b in stats if stats[b]["numeric"])
    rows = []
    for size in range(1, min(6, len(pool)) + 1):
        vectors = defaultdict(list)
        for group in combinations(pool, size):
            s = union_stats(group, stats)
            score = (len(s["numeric"]), len({m[0] for m in s["numeric"]}), len(s["designs"]),
                     len(s["joints"]), len({p[0] for p in s["pairs"]}), len(s["pairs"]),
                     len(s["direct_measure_pairs"]))
            vectors[score].append(group)
        front = []
        # Descending lexicographic order ensures any dominator precedes its target.
        for score in sorted(vectors, reverse=True):
            if not any(all(a >= b for a, b in zip(other, score)) for other in front):
                front.append(score)
        coverage_first = front[0]
        comparison_first = max(front, key=lambda x: (x[4], x[5], x[6], x[0], x[1], x[3], x[2]))
        design_first = max(front, key=lambda x: (x[2], x[3], x[0], x[1], x[4], x[5], x[6]))
        for score in front:
            for group in vectors[score]:
                rows.append(dict(
                    record_type="frontier", size=size, benchmarks=labels(group),
                    priorities=labels(name for name, winner in (
                        ("coverage_first", coverage_first), ("comparison_first", comparison_first),
                        ("design_first", design_first)) if score == winner),
                    theory_count=len(union_stats(group, stats)["theory"]),
                    numeric_count=score[0], numeric_broad_count=score[1], architecture_count=score[2],
                    comparison_mode_count=score[4], **profile(group, stats, direct),
                ))
    for b in sorted(stats, key=lambda b: (-len({p[0] for p in stats[b]["pairs"]}),
                                          -len(stats[b]["numeric"]), -len(stats[b]["designs"]), b)):
        s = stats[b]
        rows.append(dict(record_type="individual", size=1, benchmarks=b, priorities="",
                         theory_count=len(s["theory"]), numeric_count=len(s["numeric"]),
                         numeric_broad_count=len({m[0] for m in s["numeric"]}),
                         architecture_count=len(s["designs"]),
                         comparison_mode_count=len({p[0] for p in s["pairs"]}), **profile((b,), stats, direct)))
    progression = (
        "LongMemEval", "HaluMem", "PRISM", "LoCoMo", "RealMem", "Mem-α validation set", "ES-MemEval",
    )
    for size in range(1, len(progression) + 1):
        group = progression[:size]
        s = union_stats(group, stats)
        designation = {2: "minimal", 5: "balanced", 7: "comprehensive"}.get(size, "")
        rows.append(dict(record_type="recommended_progression", size=size, benchmarks=labels(group),
                         priorities=designation, theory_count=len(s["theory"]), numeric_count=len(s["numeric"]),
                         numeric_broad_count=len({m[0] for m in s["numeric"]}), architecture_count=len(s["designs"]),
                         comparison_mode_count=len({p[0] for p in s["pairs"]}), **profile(group, stats, direct)))
    write("benchmark_selection_results.csv", rows)
    print(f"Evaluated {len(pool)} numerical candidates, {len(stats)} inventory entries and {len(rows)} reported rows.")


def main():
    mappings, clusters, modes, obs, all_rows = load()
    direct, conditional = comparison_edges(obs)
    stats = matrices(mappings, clusters, modes, obs, all_rows, direct, conditional)
    optimize(stats, direct)


if __name__ == "__main__":
    main()
