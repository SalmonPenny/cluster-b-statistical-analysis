# Benchmark selection for RQ3

**Recommended balanced set: LongMemEval, HaluMem, PRISM, LoCoMo and RealMem.** These five workloads cover all three original P/L/E failure modes, 12 of 15 subcategories with separate numerical results, and 31 of 40 named designs with audited subcategory results. They support strict head-to-head comparisons between named designs on eight subcategories. PRISM adds a model-level comparison for P01/P02. All RQ3 comparisons retain their source workload, metric and protocol. [Original taxonomy](original_failure_mode_taxonomy.md) · [Selection results](benchmark_selection_results.csv)

## Evidence and counting

The inventory covers the original-mode mapping, the complementary MemoryRewardBench entry, and auxiliary workload labels present in the validated results. P01–P04, L01–L06 and E01–E05 are the 15 fixed categories. The 40-design denominator comprises named architecture or mitigation lineages with at least one original-mode endpoint in the verified, synthesis-eligible data. Generic controls, individual retrieval components, backbone variants, and narrative-only methods sit outside that denominator. Matrix B keeps the excluded and narrative evidence visible. The 157 audited type–design cells across the inventory define the maximum joint coverage under this screen.

- **Matrix A** distinguishes separate direct numerical endpoints, separate proxy endpoints, theoretical coverage, no demonstrated coverage, and unknown. Direct refers to what the endpoint scores, including explicit retrieval and forced-choice diagnostics. It does not imply a hallucination rate or a direct architecture comparison. The `separated_numbers_reported` flag captures descriptive cells excluded from comparative use, such as LOCCO's selectively printed delay points. The report's *separate numerical* column counts audited eligible endpoints and explicit subtype results in the prior extracts. The narrower *audited* count requires joinable, synthesis-eligible observations. [Matrix A](benchmark_coverage_matrix.csv)
- **Matrix B** preserves paper, block, configuration, release, split, backbone, judge, metrics, and observation IDs where recorded. It uses registry design lineages. Mem0-Graph maps to Mem0 and HMRU to A-Mem in the breadth count. RootMem add-ons preserve base-system lineages with separate configuration labels. SIRIN also appears once as a named mitigation because its policies can be identified in the configurations. Its comparison against a no-gate control remains a policy contrast under the same underlying system. PRISM and other narrative-only backbones remain visible as model evidence. Blank protocol fields indicate unrecorded information. [Matrix B](benchmark_architecture_coverage.csv) · [Architecture registry](../data/architecture_registry.csv)
- **Matrix C** records audited subcategory–design cells and identifies benchmarks with direct or conditional edges for each design. An empty cell in this sparse matrix means the evidence screen did not establish the combination. An observed cell can still lack a comparator. [Matrix C](failure_mode_architecture_coverage.csv)
- A **strict pair** requires both source observations to be synthesis eligible, an existing direct comparability decision, distinct named lineages, and the same paper, protocol block, benchmark version, split, task, metric, unit, backbone and judge. A pair is counted once per subcategory across the selected set. Three-way coverage requires all three edges within one benchmark, task, metric and protocol stratum. Conditional counts are distinct type–pair candidates with no strict edge for that type–pair in the set. They can require review of a cross-source baseline, judge or backbone. The strict screen is more conservative than some same-source results discussed in the preceding taxonomy. [Audited decisions](../data/comparability.csv) · [Validated results](../data/validated_results.csv)

Mode-specific rules extend the exact anchors from the original mapping to named subtasks and metrics in the audited data. Generic QA totals stay unassigned. Narrative sources supplement subtype coverage and identify candidates for future protocol review. They do not create architecture edges. An aggregate graph component indicates overlap among names and outcomes. Transitive ranking would require compatible estimands and replication across its edges. [Original mapping](original_failure_mode_benchmark_mapping.csv) · [Statistical methodology](statistical_methodology.md)

## Individual benchmark assessment

The order prioritizes the number of types with strict pairs, then separate numerical breadth and audited design breadth. The respective column leaders vary. RealMem has the most strict comparison types, LoCoMo has the most strict pairs among the single benchmarks, and LongMemEval leads on separate numerical scope and audited design breadth. The named counts below apply to designs with usable audited subtype cells. Matrix B and the results ledger also identify designs evaluated only on excluded or aggregate endpoints.

| Benchmark or inventory entry | Mapped / separately numerical types | P/L/E families with numeric results | Audited designs | Type × design cells | Strict types / pairs | Main constraint or contribution |
|---|---:|---|---:|---:|---:|---|
| RealMem | 6 / 6 | E, L | 5 | 27 | 6 / 16 | Adds L04/L05 comparisons. Keep the BioMem medical subset and full project suite separate. |
| LoCoMo | 5 / 5 | E, L | 17 | 46 | 5 / 46 | Adds adversarial L06 and wide pair coverage. Releases, lexical F1 and judge-based scores differ. |
| MemBench | 5 / 5 | E, L | 4 | 16 | 4 / 24 | Adds SCMemory and architecture contrasts on factual/reflective subtasks. Keep operation and scenario slices separate. |
| LongMemEval | 8 / 7 | E, L | 22 | 68 | 3 / 23 | Broadest single benchmark. Abstention effectiveness is unverified. SIRIN scores are conditional on serving. |
| HaluMem | 4 / 4 | E, L | 13 | 38 | 2 / 20 | Rare scored write outcomes. The strict named-system ledger flags operation-specific comparisons as conditional. |
| IMLogic | 3 / 2 | E, L | 8 | 16 | 2 / 42 | Fabrication and preference traps plus RootMem-related designs. Uses HaluMem histories. Recall-only cells are excluded. |
| Mem-α validation set | 2 / 2 | E | 5 | 10 | 2 / 4 | Adds strict matched-backbone transition contrasts. Denominators and method trajectories differ. |
| LoCoMo-Plus | 1 / 1 | L | 3 | 3 | 1 / 3 | Latent constraint benchmark. Keep its cognitive-awareness endpoint separate from LoCoMo factual QA. |
| ES-MemEval | 6 / 6 | E, L | 0 | 0 | 0 / 0 | Fills numerical E01 and L06 coverage. Audited comparisons use generic controls or backbone variants. |
| Adaptive Chameleon or Stubborn Sloth | 2 / 2 | E, P | 0 | 0 | 0 / 0 | Conflict intervention outcomes and closed-book calibration. Named memory designs are absent from this extract. |
| PRISM | 2 / 2 | P | 0 | 0 | 0 / 0 | P01 and P02 model-level scores. No eligible named memory design panel. |
| MSC | 2 / 1 | L | 1 | 1 | 0 / 0 | Explicit recall supports one named design. Persona-opening measures remain descriptive. |
| TWIST | 2 / 1 | E | 1 | 1 | 0 / 0 | Draft-vetting detection and false-alarm controls. MindTwin versus generic baselines. Belief supersession lacks eligible results. |
| ConFiQA | 1 / 1 | E | 0 | 0 | 0 / 0 | ParamMute and CK-PLUG extracts. Align protocol before any cross-paper comparisons. |
| ConflictTQA | 1 / 1 | E | 0 | 0 | 0 / 0 | TCR source-arbitration contrast. Metric definitions and matched workload need review. |
| MCPHallu | 1 / 1 | L | 0 | 0 | 0 / 0 | Context Forgetting composite includes task execution. Fourteen backbones are not fourteen memory designs. |
| Natural Questions | 1 / 1 | P | 0 | 0 | 0 / 0 | MHM versus named mitigations in the RQ2 extract. Requires a protocol-level cross-check. |
| RAGTruth | 1 / 1 | E | 0 | 0 | 0 / 0 | Generator hallucination density and detector F1 answer different questions. Major independent grounding corpus. |
| TruthfulQA | 1 / 1 | P | 0 | 0 | 0 / 0 | MHM mitigation extract. Verify common item selection, effectiveness and specificity definitions. |
| BEAM | 0 / 0 | — | 0 | 0 | 0 / 0 | Auxiliary extracted workload. No original-mode assignment verified in the source mapping. |
| ChromAtlas-ND | 0 / 0 | — | 0 | 0 | 0 / 0 | Auxiliary extracted workload. No original-mode assignment verified in the source mapping. |
| ConflictBank | 1 / 0 | — | 0 | 0 | 0 / 0 | Three conflict strata. No separately usable result verified in the taxonomy evidence. |
| HalluLens | 2 / 0 | — | 0 | 0 | 0 / 0 | Extrinsic and intrinsic evaluation. No separately usable result verified here. |
| LOCCO | 1 / 0 | — | 0 | 0 | 0 / 0 | Seventeen verified descriptive observations excluded from synthesis. Delay remains a distinctive diagnostic. |
| LoCoMo and LoCoMo-Plus | 0 / 0 | — | 0 | 0 | 0 / 0 | Auxiliary extracted workload. No original-mode assignment verified in the source mapping. |
| Med-HALT | 1 / 0 | — | 0 | 0 | 0 / 0 | Medical closed-book memory tests documented. Scoring and comparison cells unverified. |
| MemoryAgentBench | 0 / 0 | — | 0 | 0 | 0 / 0 | Auxiliary extracted workload. No original-mode assignment verified in the source mapping. |
| MemoryBench | 1 / 0 | — | 0 | 0 | 0 / 0 | Feedback delta uses LoCoMo. No eligible endpoint for durable revision. |
| MemoryRewardBench | 0 / 0 | — | 0 | 0 | 0 / 0 | Reward-model evaluation. Assistant architecture effectiveness is outside this outcome. |
| MyriadLAMA (BELIEF) | 2 / 0 | — | 0 | 0 | 0 / 0 | Unique P03 cue-robustness task. Matched paraphrase results are unverified. |
| Oracle Agent Memory threshold demo | 0 / 0 | — | 0 | 0 | 0 / 0 | Auxiliary extracted workload. No original-mode assignment verified in the source mapping. |
| PerLTQA | 0 / 0 | — | 0 | 0 | 0 / 0 | Auxiliary extracted workload. No original-mode assignment verified in the source mapping. |
| RECALL | 1 / 0 | — | 0 | 0 | 0 / 0 | Counterfactual robustness task. Usable protocol-level figures are unverified here. |
| WISE lifelong editing evaluation | 1 / 0 | — | 0 | 0 | 0 / 0 | P04 target documented. Named evaluation workload and numerical results unverified. |
| ZH-4O | 0 / 0 | — | 0 | 0 | 0 / 0 | Auxiliary extracted workload. No original-mode assignment verified in the source mapping. |

Examples of backbone and protocol variation are inspectable by configuration in Matrix B. MemBook's LongMemEval panel uses GPT-4o-mini and a separate Qwen3 panel. The original HaluMem operation runs use GPT-4o. LoCoMo includes rerun MemGuard/A-Mem comparisons on GPT-4o-mini and GPT-4.1-mini. The narrative RQ2 extracts identify the underlying models where known, including Llama-2-7B-chat for the MHM factual QA contrasts. Numerical evidence can support a within-backbone comparison or model survey even when its design count is zero. [Matrix B](benchmark_architecture_coverage.csv) · [RQ2 extracts](../../results_rq2.md)

## Exhaustive combination search

The script tests all **43,795** subsets of sizes 1–6 from 19 entries with separate numerical evidence. For each size it retains every tied nondominated group. The maximized counts are unique numeric types, numeric families, audited designs, type–design cells, types with strict pairs, strict type–pair counts, and strict pairs supported by a direct measurement. All are set unions, so repeating the same type, design, or pair contributes only once. The fixed-size fronts expose size and redundancy trade-offs. Conditional pairs are tracked outside the optimization objectives. Designs without separate numerical coverage remain inventory entries. No weights or performance scores enter the search.

The table shows a coverage-first and comparison-first representative at each size. Each cell gives separate numerical types, strict comparison types, and strict pairs. The CSV also records the design-first front winners, all tied groups, the metrics shared within the audited panels, and architecture overlap by type. The CSV contains a separate record series for the recommended nested progression.

| Size | Coverage-first representative | Comparison-first representative |
|---:|---|---|
| 1 | LongMemEval · 7 / 3 / 23 | RealMem · 6 / 6 / 16 |
| 2 | LongMemEval + PRISM · 9 / 3 / 23 | RealMem + Mem-α · 8 / 8 / 20 |
| 3 | LongMemEval + HaluMem + PRISM · 11 / 5 / 43 | IMLogic + LoCoMo + Mem-α · 9 / 9 / 92 |
| 4 | LongMemEval + HaluMem + PRISM + ES-MemEval · 13 / 5 / 43 | IMLogic + LoCoMo + Mem-α + MemBench · 10 / 10 / 116 |
| 5 | LongMemEval + HaluMem + PRISM + ES-MemEval + IMLogic · 13 / 6 / 84 | HaluMem + IMLogic + LoCoMo + Mem-α + MemBench · 10 / 10 / 134 |
| 6 | LongMemEval + LoCoMo + IMLogic + Mem-α + PRISM + TWIST · 13 / 9 / 95 | HaluMem + IMLogic + LoCoMo + Mem-α + MemBench + RealMem · 10 / 10 / 149 |

Coverage-first prioritizes the number of numeric types and families before design and comparison counts. Comparison-first prioritizes strict comparison types, pairs and pairs on direct outcomes. Maximizing pair volume favors IMLogic's dense forced-choice panels. That is a real advantage for IMLogic's diagnostic question, while fewer matched comparisons on open-ended memory QA may be more informative about user-facing behavior. The three-way counts and protocol labels make that trade-off inspectable. [All fronts and priority orders](benchmark_selection_results.csv) · [Reproduction script](benchmark_selection.py)

## Recommended progression

| Addition | Mapped types | Separate numeric | Audited numeric | Named designs | Type × design cells | Strict types | Strict pairs |
|---|---:|---:|---:|---:|---:|---:|---:|
| LongMemEval | 8 | 7 | 7 | 22 | 68 | 3 | 23 |
| + HaluMem **Minimal** | 10 | 9 | 9 | 28 | 100 | 5 | 43 |
| + PRISM | 12 | 11 | 9 | 28 | 100 | 5 | 43 |
| + LoCoMo | 12 | 12 | 10 | 30 | 123 | 6 | 68 |
| + RealMem **Balanced** | 12 | 12 | 10 | 31 | 132 | 8 | 84 |
| + Mem-α validation set | 12 | 12 | 10 | 32 | 134 | 10 | 88 |
| + ES-MemEval **Comprehensive** | 13 | 13 | 11 | 32 | 134 | 10 | 88 |

**Minimal (2).** LongMemEval and HaluMem map 10/15 types (67%) and offer separate and audited results for 9/15 (60%). They cover 28/40 designs (70%) and 100/157 type–design cells. The set covers L and E. Strict comparisons exist for E02, E03, L01, L02 and L03, each with a three-way panel. HaluMem contributes the only core write-focused benchmark and expands QA comparisons, although E04/E05 named-system operation comparisons are conditional in the strict ledger. E01 and P01–P04 are unmapped. L06 is mapped but lacks eligible numbers here.

**Balanced (5).** Add PRISM for P01/P02 model comparison, LoCoMo for audited L06 and overlapping reader-matched QA panels, and RealMem for strict L04/L05 comparisons and project-state evidence. The set covers P, L and E, maps 12/15 types (80%), has separate numerical results for 12/15 (80%) and audited results for 10/15 (67%). It gives 31/40 designs (78%) and 132/157 type–design cells. Strict pairs exist for E02, E03 and L01–L06. Three-way panels exist for E02, E03 and L01–L05. E01, P03 and P04 remain unmapped in this set. E04/E05 have numerical evidence and require protocol qualification for named-system comparisons. Keep PRISM results as complete-model comparisons and HaluMem Question Answering Hallucination Rate under its source rubric. [Audited seminar findings](seminar_findings.md)

**Comprehensive (7).** Add the Mem-α validation set for two additional strict comparison types (E04/E05) under its matched-backbone transition panels, and ES-MemEval for E01's episodic conflict-detection slice. This covers P, L and E and maps 13/15 types (87%), all with separate figures. Eleven of 15 (73%) have audited numerical results. The set covers 32/40 designs (80%) and 134/157 type–design cells. Ten types have strict pairs, with the same seven three-way types as the balanced set. E01 here supports proxy comparisons across model or generic control conditions. It leaves source arbitration across named architectures unresolved. P03 and P04 require evidence beyond the current comparative corpus. Report Mem-α transition rates separately from HaluMem record-level rates.

| Selection | Uncovered audited designs |
|---|---|
| Minimal | EverMemOS, Generative Agents, MEM1, MemZero, MindTwin, RootMem, SCMemory, SeCom, Synthius-Mem, T-Mem, TACITREE, TeleMem |
| Balanced | EverMemOS, Generative Agents, MEM1, MindTwin, RootMem, SCMemory, SeCom, T-Mem, TACITREE |
| Comprehensive | EverMemOS, Generative Agents, MindTwin, RootMem, SCMemory, SeCom, T-Mem, TACITREE |

### Comparative power and diminishing returns

For the balanced set the strict architecture graph has components of 13 and 3 designs, aggregated across types. The other covered designs have eligible subcategory scores but no strict edge in this selection. The comprehensive graph adds two isolated pairs of designs in the strict graph, giving component sizes 13, 3, 2 and 2. Aggregating over endpoints masks additional separation within individual types. Architecture labels that share multiple types and their exact types are enumerated in `cross_mode_architectures` for every candidate in the results CSV. Its `shared_benchmark_metrics` field identifies benchmark, subtask and metric for strict edges. Matrix B identifies the source block and reader, and Matrix C identifies the eligible designs and edge availability. For example, RealMem Table 4 matches systems such as A-Mem and MemoryOS on project-state QA slices. The selected LoCoMo MemGuard panel compares the rerun A-Mem baseline on adversarial accuracy under the same reader. HaluMem and SIRIN use different grounding definitions and denominators even when their architecture labels overlap. [Selection results](benchmark_selection_results.csv) · [Audited comparisons](../data/comparability.csv)

Five workloads are the practical stopping point for the main analysis. The sixth changes the strict answer for two rare modes and adds one design. The seventh fills the last numerical taxonomy gap the current evidence can fill, while adding zero strict pairs. IMLogic is a valuable alternate extension if forced-choice fabrication and implicit relevance matter more than conflict coverage. MemBench could extend comparative evidence on preference and updating, including SCMemory. TWIST offers vetted conflict detection and false-alarm metrics. ConflictBank, RECALL and the counterfactual RQ2 suites remain the most relevant leads for source arbitration. Excluding RAGTruth leaves no independent document-grounding annotation corpus in the balanced set. The unselected designs and diagnostics explain where the resulting RQ3 claims will have limited transfer. [Individual and subset profiles](benchmark_selection_results.csv)
