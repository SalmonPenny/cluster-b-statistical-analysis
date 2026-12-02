# RQ3 benchmark selection across five strategies

**Recommendation.** Maximum architectures and minimum benchmarks now select the same panels. They retain 43 architecture–type entries across six benchmarks and eight source papers. Use the overlap assignment to prioritize recurring designs across types. [Detailed mapping](multi_strategy_benchmark_mapping.csv) · [Strategy summary](benchmark_selection_strategy_summary.csv)

## Common eligible panels

All five strategies use the same **163 panels for 12 of 15 types**. Ten types have named architecture comparisons. P01 and P02 have underlying LLM comparisons. P03, P04 and E01 remain unrankable under the common screen. E01 has separate numerical results, but the reviewed material supplies no eligible head-to-head panel for a directional failure metric. In particular, evidence preference alone does not establish a correct arbitration decision. P03 and P04 lack verified equivalent-cue and post-correction comparison panels, respectively. [Original taxonomy](original_failure_mode_taxonomy.md) · [Earlier selection](benchmark_selection_analysis.md)

For each audited endpoint, eligibility requires separately reported verified observations and a direct comparability decision for **every pair** in the panel. The observations share the source paper, block, benchmark version, split, subtask, metric, scale, direction, backbone and judge as recorded. The code finds maximal mutually comparable groups at observation level before counting distinct design lineages. This prevents a different configuration of one architecture from connecting two otherwise incompatible groups. Generic controls, oracle conditions, and alternate versions of the same architecture cannot inflate the count. The candidate CSV preserves protocol and observation identifiers, paper column labels and alternative panels, with the largest panel(s) flagged for each benchmark and type. [Candidates](benchmark_selection_candidates.csv) · [Validated results](../data/validated_results.csv) · [Comparability ledger](../data/comparability.csv) · [Architecture registry](../data/architecture_registry.csv)

A directly comparable result can still be a **proxy** for the failure type. For example, judged QA on temporal questions can produce a ranking within L03 while pooling error causes. IMLogic’s E02 fabrication trap is a direct forced-choice diagnostic. Its result has a different scope from open-ended hallucination rates. The code uses panel membership, endpoint labels, comparability metadata and citation metadata. Performance values and winning systems play no role. [Rankable metrics](rankable_hallucination_type_metrics.md) · [Reproduction script](multi_strategy_benchmark_selection.py)

**Parametric comparisons.** The Xie closed-book PopQA extract names five LLMs with explicit P01 scores on the same endpoint. The PRISM extract names two LLMs with explicit main-study P02 KM scores. The earlier metrics reference listed PRISM KE as a P01 source. Here its exact directly comparable KE roster remains unverified because the extract gives one identifiable main-study KE result and describes another KE result in an intervention ablation. The 24-model PRISM study roster is broader than the subtype-specific scores recoverable from the extract. Both selected empirical LLM panels remain outside architecture counts and recurrence. [RQ2 result extracts](../../results_rq2.md) · [Original benchmark mapping](original_failure_mode_benchmark_mapping.csv)

**Citation source.** All ten counts were manually retrieved from Google Scholar on 1 December 2026 and matched to the original publications by arXiv ID or DOI. Google Scholar is the sole bibliometric source. Mem-α supplies the publication identity for its validation set, and TRUSTMEM Figure 2 supplies the eligible evaluation results. All 12 citation-based choices are resolved. Five types have only one eligible benchmark. [Citation metadata](benchmark_citation_metadata.csv)

## Selected benchmark by type

Parentheses give the architecture count, or the LLM count where indicated. Panel IDs tie each cell to its exact subtask, metric, source and system names.

| Type | Citation-based | Maximum architectures | MemOS inclusion | Minimum benchmarks | Maximum architecture overlap |
|---|---|---|---|---|---|
| P01 Incorrect factual recall | Xie closed-book PopQA (5 LLMs, RQ3-162) | Xie closed-book PopQA (5 LLMs, RQ3-162) | Xie closed-book PopQA (5 LLMs, RQ3-162) | Xie closed-book PopQA (5 LLMs, RQ3-162) | Xie closed-book PopQA (5 LLMs, RQ3-162) |
| P02 Knowledge-missing behavior | PRISM (2 LLMs, RQ3-163) | PRISM (2 LLMs, RQ3-163) | PRISM (2 LLMs, RQ3-163) | PRISM (2 LLMs, RQ3-163) | PRISM (2 LLMs, RQ3-163) |
| P03 Cue-dependent recall instability | Unrankable | Unrankable | Unrankable | Unrankable | Unrankable |
| P04 Stale parametric recall after correction | Unrankable | Unrankable | Unrankable | Unrankable | Unrankable |
| L01 Loss of explicit episodic detail | LoCoMo (5, RQ3-046) | LoCoMo (5, RQ3-046) | HaluMem (5, RQ3-040) | LoCoMo (5, RQ3-046) | LoCoMo (5, RQ3-046) |
| L02 Cross-episode synthesis failure | LoCoMo (5, RQ3-059) | LoCoMo (5, RQ3-059) | LoCoMo (5, RQ3-059) | LoCoMo (5, RQ3-059) | MemBench (4, RQ3-063) |
| L03 Temporal misbinding | LoCoMo (5, RQ3-075) | LoCoMo (5, RQ3-075) | LoCoMo (5, RQ3-075) | LoCoMo (5, RQ3-075) | LoCoMo (5, RQ3-075) |
| L04 Stale episodic state after update | MemBench (4, RQ3-083) | MemBench (4, RQ3-083) | MemBench (4, RQ3-083) | MemBench (4, RQ3-083) | MemBench (4, RQ3-083) |
| L05 Failure to apply prior preferences or constraints | MemBench (4, RQ3-153) | IMLogic (7, RQ3-088) | IMLogic (7, RQ3-088) | IMLogic (7, RQ3-088) | IMLogic (7, RQ3-088) |
| L06 Unsupported commitment on unanswerable history | LoCoMo (2, RQ3-158) | LoCoMo (2, RQ3-158) | LoCoMo (2, RQ3-158) | LoCoMo (2, RQ3-158) | LoCoMo (2, RQ3-158) |
| E01 Missed conflict or wrong-source reliance | Unrankable | Unrankable | Unrankable | Unrankable | Unrankable |
| E02 Unsupported or contradictory output | HaluMem (5, RQ3-003) | IMLogic (7, RQ3-005) | IMLogic (7, RQ3-005) | IMLogic (7, RQ3-005) | IMLogic (7, RQ3-005) |
| E03 Required evidence not selected | LoCoMo (4, RQ3-021) | LoCoMo (4, RQ3-021) | LoCoMo (4, RQ3-021) | LoCoMo (4, RQ3-021) | LoCoMo (4, RQ3-021) |
| E04 Unsupported or corrupted memory writes | Mem-α validation set (2, RQ3-032) | Mem-α validation set (2, RQ3-032) | Mem-α validation set (2, RQ3-032) | Mem-α validation set (2, RQ3-032) | Mem-α validation set (2, RQ3-032) |
| E05 Required memory writes or edits omitted | Mem-α validation set (2, RQ3-036) | Mem-α validation set (2, RQ3-036) | Mem-α validation set (2, RQ3-036) | Mem-α validation set (2, RQ3-036) | Mem-α validation set (2, RQ3-036) |

### Comparison of the five strategies

Mean and median refer to the ten architecture rankings. All strategies cover the same seven named LLMs across the two parametric types.

| Strategy | Types | Benchmarks / source papers | Designs / LLMs | Architecture–type entries | Mean / median panel | Direct / proxy types | MemOS types | Designs in ≥2 / ≥3 / ≥4 / ≥5 | Designs once | Repeat appearances | Cross-type overlap | Recurring competitor pairs / pair overlap |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Citation-based | 12 | 6 / 8 | 18 / 7 | 38 | 3.8 / 4.0 | 4 / 8 | 2 | 12 / 5 / 2 / 1 | 6 | 20 | 32 | 17 / 37 |
| Maximum architectures | 12 | 6 / 8 | 18 / 7 | 43 | 4.3 / 4.5 | 5 / 7 | 3 | 12 / 7 / 2 / 2 | 6 | 25 | 51 | 31 / 64 |
| MemOS inclusion | 12 | 7 / 9 | 21 / 7 | 43 | 4.3 / 4.5 | 5 / 7 | 4 | 12 / 4 / 3 / 2 | 9 | 22 | 42 | 31 / 44 |
| Minimum benchmarks | 12 | 6 / 8 | 18 / 7 | 43 | 4.3 / 4.5 | 5 / 7 | 3 | 12 / 7 / 2 / 2 | 6 | 25 | 51 | 31 / 64 |
| Maximum architecture overlap | 12 | 6 / 8 | 18 / 7 | 42 | 4.2 / 4.0 | 5 / 7 | 3 | 16 / 4 / 2 / 1 | 2 | 24 | 39 | 37 / 48 |

Repeat appearances count each design’s appearances beyond its first. Cross-type overlap counts the pairs of types linked by each design. The competitor columns count unique design pairs recurring in at least two types and the total pairs of types linked by those competitors. The summary CSV lists exact type IDs for each architecture and recurring competitor pair.

## Strategy trade-offs

**Changes after adding citations.** All entries below are benchmark changes. Other selected panels stayed the same.

| Strategy | Benchmark changes by type |
|---|---|
| Citation-based | L01 HaluMem → LoCoMo. L02 and L03 LongMemEval → LoCoMo. L05 IMLogic → MemBench. E02 IMLogic → HaluMem. |
| Maximum architectures | L01 HaluMem → LoCoMo. L02 and L03 LongMemEval → LoCoMo. |
| MemOS inclusion | L02 and L03 LongMemEval → LoCoMo. |
| Minimum benchmarks | No changes. |
| Maximum architecture overlap | L01 MemBench → LoCoMo. L02 LongMemEval → MemBench. L03 LongMemEval → LoCoMo. |

The citation-based strategy selects the most cited eligible benchmark per type. Its selections cover 38 architecture–type entries and two MemOS types. L04 and E03 retain their previous benchmarks after applying citations. Maximum architectures sorts by comparable panel size, then measurement directness, citations and experimental documentation.

**MemOS inclusion.** This strategy maximizes confirmed MemOS coverage at **four types** and retains 43 architecture–type entries. It selects HaluMem for L01, where maximum architectures selects a five-design LoCoMo panel.

| Type | Benchmark | Other architectures in MemOS’s panel |
|---|---|---|
| L01 | LoCoMo (5, RQ3-046) | LoCoMo (5, RQ3-046) | HaluMem (5, RQ3-040) | LoCoMo (5, RQ3-046) | LoCoMo (5, RQ3-046) |
| L05 | MemBench (4, RQ3-153) | IMLogic (7, RQ3-088) | IMLogic (7, RQ3-088) | IMLogic (7, RQ3-088) | IMLogic (7, RQ3-088) |
| E02 | HaluMem (5, RQ3-003) | IMLogic (7, RQ3-005) | IMLogic (7, RQ3-005) | IMLogic (7, RQ3-005) | IMLogic (7, RQ3-005) |
| E03 | LoCoMo (4, RQ3-021) | LoCoMo (4, RQ3-021) | LoCoMo (4, RQ3-021) | LoCoMo (4, RQ3-021) | LoCoMo (4, RQ3-021) |

Existing E04/E05 HaluMem write scores and L03/L04 figures for MemOS have no strict eligible MemOS panel. L02/L06 lack audited subtype scores for MemOS in the selection matrices. E01 lacks an eligible panel. The two P rankings concern underlying LLMs, with P03/P04 unresolved at the corpus level. These evidence gaps leave applicability open. [Architecture coverage](failure_mode_architecture_coverage.csv)

**Minimum benchmarks.** Exhaustive set-cover search finds a minimum of **six**. Xie, PRISM, LoCoMo and the Mem-α validation set occur in every minimum cover. LoCoMo supplies L06 and covers L01–L03 and E03 in the winning assignment. IMLogic supplies E02 and L05, MemBench supplies L04, the Mem-α validation set supplies E04/E05, and the two parametric workloads supply P01/P02. The source workload is **eight papers**, because LoCoMo’s endpoints come from multiple studies. All four minimum covers are below. The tie order is total architecture–type entries, cross-type architecture overlap, direct measurement count, known citations, then documentation and stable panel order.

| Additional benchmarks beyond the four required | Architecture–type entries | Cross-type overlap |
|---|---:|---:|
| HaluMem + MemBench | 38 | 32 |
| HaluMem + RealMem | 36 | 43 |
| IMLogic + MemBench | 43 | 51 |
| IMLogic + RealMem | 42 | 61 |

**Maximum architecture overlap.** The exact search considers 128 assignments after compressing equivalent architecture sets and requiring every panel to retain all but at most one design from the type’s largest eligible panel. The objective first maximizes architectures appearing in at least two rankings. Ties favor repeat appearances, recurring competitor pairs, architecture diversity, total panel breadth and cross-type overlap. Directness, citations and documentation break remaining ties. The unguarded exhaustive search across 155,520 assignments yields the same selection. The two parametric panels remain fixed.

Relative to maximum architectures, the overlap strategy trades LoCoMo’s five-design L02 panel for a four-design MemBench panel. It yields 16 recurring designs and 37 distinct recurring competitor pairs. A-Mem and Mem0 co-occur on four types.

| Ranked types | Architectures in the maximum-overlap assignment |
|---:|---|
| 6 | A-Mem (L01, L03, L05, L06, E02, E03) |
| 4 | Mem0 (L01, L03, L05, E02) |
| 3 | LightMem (L05, E02, E03), MemOS (L05, E02, E03) |
| 2 | EverMemOS (L05, E02), Generative Agents (L02, L04), LangMem (L01, L03), MEM1 (E04, E05), MRAgent (L01, L03), MemAgent (E04, E05), MemGPT (L02, L04), MemoryBank (L02, L04), MemoryOS (L01, L03), SCMemory (L02, L04), T-Mem (L05, E02), TACITREE (L05, E02) |
| 1 | MemGuard (L06), MemTree (E03) |

Optimizing cross-type overlap first gives **61** shared-design type pairs instead of **39**, with **12** recurring designs instead of **16**. It uses LoCoMo for L01–L03 and the medical RealMem panel for L04. The breadth cost remains one architecture–type entry, now at L04. This alternative favors a smaller group appearing on more types. [Both overlap assignments](benchmark_selection_strategy_summary.csv)

Use maximum architectures for the primary per-type rankings, minimum benchmarks to reduce the number of workloads, and maximum overlap to examine the same designs across types. The MemOS strategy is suitable for the targeted MemOS question. Across all strategies, compare scores only within the selected panel. A numeric rank reflects the chosen endpoint and set of comparators. Shared architecture names alone provide no common cross-benchmark performance scale.
