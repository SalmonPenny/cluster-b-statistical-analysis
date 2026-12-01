# RQ3 rankings across four benchmark-selection strategies

- [Maximum architectures](maximum_architectures_rankings.md)
- [MemOS inclusion](memos_inclusion_rankings.md)
- [Minimum benchmarks](minimum_benchmarks_rankings.md)
- [Maximum architecture overlap](maximum_architecture_overlap_rankings.md)

The four strategies reuse **14 unique panels** with 52 architecture observations and 7 underlying LLM observations. Maximum architectures and minimum benchmarks agree on every selected panel. Ranks and gaps use point estimates within each panel. Different panel metrics have their own scales and comparison rosters.

## Memory architecture winners

| Type | Maximum architectures | MemOS inclusion | Minimum benchmarks | Maximum architecture overlap |
| --- | --- | --- | --- | --- |
| L01 Loss of explicit episodic detail | LoCoMo · RQ3-046 · MRAgent 91.10% (LLM-Judge) | HaluMem · RQ3-040 · MemOS 17.59% (Omission rate) | LoCoMo · RQ3-046 · MRAgent 91.10% (LLM-Judge) | LoCoMo · RQ3-046 · MRAgent 91.10% (LLM-Judge) |
| L02 Cross-episode synthesis failure | LoCoMo · RQ3-059 · MRAgent 90.19% (LLM-Judge) | LoCoMo · RQ3-059 · MRAgent 90.19% (LLM-Judge) | LoCoMo · RQ3-059 · MRAgent 90.19% (LLM-Judge) | MemBench · RQ3-063 · MemoryBank 0.7 (Memory Accuracy) |
| L03 Temporal misbinding | LoCoMo · RQ3-075 · MRAgent 85.34% (LLM-Judge) | LoCoMo · RQ3-075 · MRAgent 85.34% (LLM-Judge) | LoCoMo · RQ3-075 · MRAgent 85.34% (LLM-Judge) | LoCoMo · RQ3-075 · MRAgent 85.34% (LLM-Judge) |
| L04 Stale episodic state after update | MemBench · RQ3-083 · MemGPT 0.625 (Memory Accuracy) | MemBench · RQ3-083 · MemGPT 0.625 (Memory Accuracy) | MemBench · RQ3-083 · MemGPT 0.625 (Memory Accuracy) | MemBench · RQ3-083 · MemGPT 0.625 (Memory Accuracy) |
| L05 Failure to apply prior preferences or constraints | IMLogic · RQ3-088 · LightMem + RootMem 50.23% (Accuracy) | IMLogic · RQ3-088 · LightMem + RootMem 50.23% (Accuracy) | IMLogic · RQ3-088 · LightMem + RootMem 50.23% (Accuracy) | IMLogic · RQ3-088 · LightMem + RootMem 50.23% (Accuracy) |
| L06 Unsupported commitment on unanswerable history | LoCoMo · RQ3-158 · MemGuard 75.11% (Accuracy) | LoCoMo · RQ3-158 · MemGuard 75.11% (Accuracy) | LoCoMo · RQ3-158 · MemGuard 75.11% (Accuracy) | LoCoMo · RQ3-158 · MemGuard 75.11% (Accuracy) |
| E02 Unsupported or contradictory output | IMLogic · RQ3-005 · T-Mem / TACITREE 0.05% (Fabrication trap rate) | IMLogic · RQ3-005 · T-Mem / TACITREE 0.05% (Fabrication trap rate) | IMLogic · RQ3-005 · T-Mem / TACITREE 0.05% (Fabrication trap rate) | IMLogic · RQ3-005 · T-Mem / TACITREE 0.05% (Fabrication trap rate) |
| E03 Required evidence not selected | LoCoMo · RQ3-021 · MemOS 79.9% (Evidence Recall) | LoCoMo · RQ3-021 · MemOS 79.9% (Evidence Recall) | LoCoMo · RQ3-021 · MemOS 79.9% (Evidence Recall) | LoCoMo · RQ3-021 · MemOS 79.9% (Evidence Recall) |
| E04 Unsupported or corrupted memory writes | Mem-α validation set · RQ3-032 · MemAgent 0.67% (Corruption rate) | Mem-α validation set · RQ3-032 · MemAgent 0.67% (Corruption rate) | Mem-α validation set · RQ3-032 · MemAgent 0.67% (Corruption rate) | Mem-α validation set · RQ3-032 · MemAgent 0.67% (Corruption rate) |
| E05 Required memory writes or edits omitted | Mem-α validation set · RQ3-036 · MemAgent 39.34% (Omission rate) | Mem-α validation set · RQ3-036 · MemAgent 39.34% (Omission rate) | Mem-α validation set · RQ3-036 · MemAgent 39.34% (Omission rate) | Mem-α validation set · RQ3-036 · MemAgent 39.34% (Omission rate) |

## Underlying LLM winners

| Type | Maximum architectures | MemOS inclusion | Minimum benchmarks | Maximum architecture overlap |
| --- | --- | --- | --- | --- |
| P01 Incorrect factual recall | Adaptive Chameleon or Stubborn Sloth · RQ3-162 · GPT-4 50.8% (Closed-book PopQA accuracy) | Adaptive Chameleon or Stubborn Sloth · RQ3-162 · GPT-4 50.8% (Closed-book PopQA accuracy) | Adaptive Chameleon or Stubborn Sloth · RQ3-162 · GPT-4 50.8% (Closed-book PopQA accuracy) | Adaptive Chameleon or Stubborn Sloth · RQ3-162 · GPT-4 50.8% (Closed-book PopQA accuracy) |
| P02 Knowledge-missing behavior | PRISM · RQ3-163 · GPT-5.2 5.57% (Hallucination rate (%) · KM) | PRISM · RQ3-163 · GPT-5.2 5.57% (Hallucination rate (%) · KM) | PRISM · RQ3-163 · GPT-5.2 5.57% (Hallucination rate (%) · KM) | PRISM · RQ3-163 · GPT-5.2 5.57% (Hallucination rate (%) · KM) |

## Unrankable types

| Type | Maximum architectures | MemOS inclusion | Minimum benchmarks | Maximum architecture overlap |
| --- | --- | --- | --- | --- |
| P03 Cue-dependent recall instability | Unrankable | Unrankable | Unrankable | Unrankable |
| P04 Stale parametric recall after correction | Unrankable | Unrankable | Unrankable | Unrankable |
| E01 Missed conflict or wrong-source reliance | Unrankable | Unrankable | Unrankable | Unrankable |

## Where the winners change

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
