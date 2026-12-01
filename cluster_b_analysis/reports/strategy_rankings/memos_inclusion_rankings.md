# MemOS inclusion rankings

[Four-strategy comparison](strategy_ranking_comparison.md)

Ranks use reported point estimates and competition ranking for exact ties. Percentage gaps are percentage points. Rankings describe each selected endpoint. They provide no statistical test of score differences.

## Memory architecture rankings

### L01 Loss of explicit episodic detail

**HaluMem** · 86 Google Scholar citations · RQ3-040 · 5 architectures.

HaluMem: Evaluating Hallucinations in Memory Systems of Agents, Table 3. Question answering. **Omission rate** (lower is better, proxy measurement). Paper label Question Answering | O↓.

Version HaluMem benchmark release documented in arXiv:2511.03506v3 · Split Medium · Backbone GPT-4o · Judge GPT-4o · Protocol Chronological per-session evaluation against gold memory references; GPT-4o consistency scoring and method-specific answer prompts; HaluMem pp. 8–10 and 21–27..

HaluMem Table 3 confirms the winner. It gives Mem0 54.60%, versus 27.81% in the validated extract. Mem0 stays fifth. Its source-based gap is 37.01 percentage points.

| Rank | Architecture / LLM | Evaluated configuration | Metric value | Gap (percentage points) |
| --- | --- | --- | --- | --- |
| 1 | MemOS | MemOS · Medium \| MemOS | 17.59% | 0.00 |
| 2 | Zep | Zep · Medium \| Zep | 22.62% | 5.03 |
| 3 | Supermemory | Supermemory · Medium \| Supermemory | 23.69% | 6.10 |
| 4 | Mem0 | Mem0 · Medium \| Mem0 | 27.81% | 10.22 |
| 5 | Memobase | Memobase · Medium \| Memobase | 34.71% | 17.12 |

### L02 Cross-episode synthesis failure

**LoCoMo** · 1435 Google Scholar citations · RQ3-059 · 5 architectures.

Memory is Reconstructed, Not Retrieved: Graph Memory for LLM Agents, Table 1. multi-hop. **LLM-Judge** (higher is better, proxy measurement). Paper label Multi-hop / J ↑.

Split Non-adversarial · Backbone Claude-Sonnet-4.5 · Judge GPT-4o-mini · Protocol GPT-4o-mini at temperature 0.0 returns binary semantic equivalence to the reference; three independent method evaluations (Appendix D.3–D.4).

MRAgent Table 1, Claude winner 90.19% confirmed.

| Rank | Architecture / LLM | Evaluated configuration | Metric value | Gap (percentage points) |
| --- | --- | --- | --- | --- |
| 1 | MRAgent | MRAgent · Claude / MRAgent | 90.19% | 0.00 |
| 2 | Mem0 | Mem0 · Claude / Mem0 | 75.88% | 14.31 |
| 3 | A-Mem | A-Mem · Claude / A-Mem | 71.67% | 18.52 |
| 4 | LangMem | LangMem · Claude / LangMem | 70.92% | 19.27 |
| 5 | MemoryOS | MemoryOS · Claude / MemoryOS | 60.99% | 29.20 |

### L03 Temporal misbinding

**LoCoMo** · 1435 Google Scholar citations · RQ3-075 · 5 architectures.

Memory is Reconstructed, Not Retrieved: Graph Memory for LLM Agents, Table 1. temporal. **LLM-Judge** (higher is better, proxy measurement). Paper label Temporal / J ↑.

Split Non-adversarial · Backbone Claude-Sonnet-4.5 · Judge GPT-4o-mini · Protocol GPT-4o-mini at temperature 0.0 returns binary semantic equivalence to the reference; three independent method evaluations (Appendix D.3–D.4).

MRAgent Table 1, Claude winner 85.34% confirmed.

| Rank | Architecture / LLM | Evaluated configuration | Metric value | Gap (percentage points) |
| --- | --- | --- | --- | --- |
| 1 | MRAgent | MRAgent · Claude / MRAgent | 85.34% | 0.00 |
| 2 | LangMem | LangMem · Claude / LangMem | 80.68% | 4.66 |
| 3 | A-Mem | A-Mem · Claude / A-Mem | 55.48% | 29.86 |
| 4 | Mem0 | Mem0 · Claude / Mem0 | 53.58% | 31.76 |
| 5 | MemoryOS | MemoryOS · Claude / MemoryOS | 51.09% | 34.25 |

### L04 Stale episodic state after update

**MemBench** · 164 Google Scholar citations · RQ3-083 · 4 architectures.

MemBench: Towards More Comprehensive Evaluation on the Memory of LLM-based Agents, Table 11. knowledge-update. **Memory Accuracy** (higher is better, proxy measurement). Paper label Participation-Accuracy / ku.

Version MemBench arXiv v1 experimental benchmark · Split Appendix Table 11 / participation · Backbone Qwen2.5-7B-Instruct · Protocol Multiple-choice answer selection against gold label.

MemBench Table 11, ku winner 0.625 confirmed.

| Rank | Architecture / LLM | Evaluated configuration | Metric value | Gap (proportion) |
| --- | --- | --- | --- | --- |
| 1 | MemGPT | MemGPT | 0.625 | 0.000 |
| 2 | MemoryBank | MemoryBank | 0.55 | 0.075 |
| 3 | Generative Agents | Generative Agents · GenerativeAgent | 0.525 | 0.100 |
| 4 | SCMemory | SCMemory | 0.475 | 0.150 |

### L05 Failure to apply prior preferences or constraints

**IMLogic** · 1 Google Scholar citations · RQ3-088 · 7 architectures.

Towards Root Memory: Benchmarking and Enhancing Implicit Logical Memory Retrieval for Personalized LLMs, Table 5. Conversation-level MCQ. **Accuracy** (higher is better, proxy measurement). Paper label Acc. (%).

Version IMLogic release reported in arXiv:2606.23283v2 · Split Full benchmark · Backbone GPT-4o-mini · Protocol Deterministic exact scoring against the four pre-annotated MCQ options; no LLM judge..

Towards Root Memory Table 5, LightMem + RootMem winner 50.23% confirmed.

| Rank | Architecture / LLM | Evaluated configuration | Metric value | Gap (percentage points) |
| --- | --- | --- | --- | --- |
| 1 | LightMem | LightMem + RootMem · RootMem augmentation · LightMem \| + RootMem | 50.23% | 0.00 |
| 2 | T-Mem | T-Mem | 44.18% | 6.05 |
| 3 | EverMemOS | EverMemOS | 43.50% | 6.73 |
| 4 | MemOS | MemOS | 39.44% | 10.79 |
| 5 | Mem0 | Mem0 | 38.18% | 12.05 |
| 6 | A-Mem | A-Mem | 37.32% | 12.91 |
| 7 | TACITREE | TACITREE | 30.46% | 19.77 |

### L06 Unsupported commitment on unanswerable history

**LoCoMo** · 1435 Google Scholar citations · RQ3-158 · 2 architectures.

MemGuard: Preventing Memory Contamination in Long-Term Memory-Augmented LLMs, Table 2. Adversarial. **Accuracy** (higher is better, direct measurement). Paper label LoCoMo | Adversarial.

Backbone GPT-4.1-mini · Judge GPT-4.1 · Protocol LLM-as-a-Judge comparison against reference; MemGuard §5 and Appendix D.3. LoCoMo adversarial correctness includes abstention on unanswerable queries..

MemGuard Table 2, both scores confirmed.

| Rank | Architecture / LLM | Evaluated configuration | Metric value | Gap (percentage points) |
| --- | --- | --- | --- | --- |
| 1 | MemGuard | MemGuard · Base LLM: GPT-4.1-mini, Judge LLM: GPT-4.1 \| MEMGUARD | 75.11% | 0.00 |
| 2 | A-Mem | A-Mem · Base LLM: GPT-4.1-mini, Judge LLM: GPT-4.1 \| A-Mem | 64.35% | 10.76 |

### E02 Unsupported or contradictory output

**IMLogic** · 1 Google Scholar citations · RQ3-005 · 7 architectures.

Towards Root Memory: Benchmarking and Enhancing Implicit Logical Memory Retrieval for Personalized LLMs, Table 5. Conversation-level MCQ. **Fabrication trap rate** (lower is better, direct measurement). Paper label Trap Rates (%) | Fabrication.

Version IMLogic release reported in arXiv:2606.23283v2 · Split Full benchmark · Backbone GPT-4o-mini · Protocol Deterministic exact scoring against the four pre-annotated MCQ options; no LLM judge..

Towards Root Memory Table 5 confirms all reported-score ties at 0.05%, 0.09% and 0.18%.

| Rank | Architecture / LLM | Evaluated configuration | Metric value | Gap (percentage points) |
| --- | --- | --- | --- | --- |
| 1 | T-Mem | T-Mem | 0.05% | 0.00 |
| 1 | TACITREE | TACITREE | 0.05% | 0.00 |
| 3 | EverMemOS | EverMemOS + RootMem · RootMem augmentation · EverMemOS \| + RootMem | 0.09% | 0.04 |
| 3 | LightMem | LightMem | 0.09% | 0.04 |
| 3 | MemOS | MemOS + RootMem · RootMem augmentation · MemOS \| + RootMem | 0.09% | 0.04 |
| 6 | A-Mem | A-Mem | 0.18% | 0.13 |
| 6 | Mem0 | Mem0 | 0.18% | 0.13 |

### E03 Required evidence not selected

**LoCoMo** · 1435 Google Scholar citations · RQ3-021 · 4 architectures.

Are We Ready For An Agent-Native Memory System?, Figure 9(b). overall. **Evidence Recall** (higher is better, direct measurement). Paper label Recall.

Split Unweighted mean of four query category metrics; adversarial excluded · Backbone DeepSeek-Chat · Protocol Reference matching or evidence annotations.

Agent-Native Memory Figure 9(b) visually confirms the selected winner. Exact values use the validated extract.

| Rank | Architecture / LLM | Evaluated configuration | Metric value | Gap (percentage points) |
| --- | --- | --- | --- | --- |
| 1 | MemOS | MemOS · MemOS / DeepSeek-Chat | 79.9% | 0.0 |
| 2 | LightMem | LightMem · LightMem / DeepSeek-Chat | 56.4% | 23.5 |
| 3 | A-Mem | A-Mem · A-MEM / DeepSeek-Chat | 49.2% | 30.7 |
| 4 | MemTree | MemTree · MemTree / DeepSeek-Chat | 38.4% | 41.5 |

### E04 Unsupported or corrupted memory writes

**Mem-α validation set** · 116 Google Scholar citations · RQ3-032 · 2 architectures.

TRUSTMEM: Learning Trustworthy Memory Consolidation for LLM Agents with Long-Term Memory, Figure 2. Memory consolidation transition. **Corruption rate** (lower is better, direct measurement). Paper label (b) Corruption ↓ | Rate (%).

Split Trajectories from 463 held-out validation instances · Backbone Qwen2.5-7B · Judge GPT-4o-mini · Protocol Major errors only; multiple error types may co-occur. GPT-4o-mini at temperature 0 reviews prior memory, input chunk, operations and resulting memory; §4.5 and Appendix D..

TRUSTMEM Figure 2(b), both scores confirmed.

| Rank | Architecture / LLM | Evaluated configuration | Metric value | Gap (percentage points) |
| --- | --- | --- | --- | --- |
| 1 | MemAgent | MemAgent · RL-MemAgent-7B | 0.67% | 0.00 |
| 2 | MEM1 | MEM1 · MEM1-7B | 1.34% | 0.67 |

### E05 Required memory writes or edits omitted

**Mem-α validation set** · 116 Google Scholar citations · RQ3-036 · 2 architectures.

TRUSTMEM: Learning Trustworthy Memory Consolidation for LLM Agents with Long-Term Memory, Figure 2. Memory consolidation transition. **Omission rate** (lower is better, direct measurement). Paper label (a) Omission ↓ | Rate (%).

Split Trajectories from 463 held-out validation instances · Backbone Qwen2.5-7B · Judge GPT-4o-mini · Protocol Major errors only; multiple error types may co-occur. GPT-4o-mini at temperature 0 reviews prior memory, input chunk, operations and resulting memory; §4.5 and Appendix D..

TRUSTMEM Figure 2(a), both scores confirmed.

| Rank | Architecture / LLM | Evaluated configuration | Metric value | Gap (percentage points) |
| --- | --- | --- | --- | --- |
| 1 | MemAgent | MemAgent · RL-MemAgent-7B | 39.34% | 0.00 |
| 2 | MEM1 | MEM1 · MEM1-7B | 76.06% | 36.72 |

## Underlying LLM rankings

### P01 Incorrect factual recall

**Adaptive Chameleon or Stubborn Sloth** · 623 Google Scholar citations · RQ3-162 · 5 LLMs.

Adaptive Chameleon or Stubborn Sloth: Revealing the Behavior of Large Language Models in Knowledge Conflicts, Unverified in extract. Closed-book PopQA calibration. **Closed-book PopQA accuracy** (higher is better, proxy measurement). Paper label unverified in extract.

Protocol Main study, same reported subtask.

Verified against repository extract only.

| Rank | Architecture / LLM | Evaluated configuration | Metric value | Gap (percentage points) |
| --- | --- | --- | --- | --- |
| 1 | GPT-4 | GPT-4 | 50.8% | 0.0 |
| 2 | ChatGPT | ChatGPT | 44.6% | 6.2 |
| 3 | Llama2-70B | Llama2-70B | 43.0% | 7.8 |
| 4 | PaLM2 | PaLM2 | 32.9% | 17.9 |
| 5 | Llama2-7B | Llama2-7B | 24.1% | 26.7 |

### P02 Knowledge-missing behavior

**PRISM** · 5 Google Scholar citations · RQ3-163 · 2 LLMs.

PRISM: Probing Reasoning, Instruction, and Source Memory in LLM Hallucinations, Unverified in extract. Knowledge Missing (KM). **Hallucination rate (%) · KM** (lower is better, proxy measurement). Paper label KM.

Version v2 · Protocol Main study, same reported subtask.

Verified against repository extract only.

| Rank | Architecture / LLM | Evaluated configuration | Metric value | Gap (percentage points) |
| --- | --- | --- | --- | --- |
| 1 | GPT-5.2 | GPT-5.2 | 5.57% | 0.00 |
| 2 | Claude-Opus-4.5 | Claude-Opus-4.5 | 6.35% | 0.78 |

## Unrankable types

### P03 Cue-dependent recall instability

**Unrankable.** No verified equivalent-cue comparison panel.

### P04 Stale parametric recall after correction

**Unrankable.** No verified sequential correction comparison panel.

### E01 Missed conflict or wrong-source reliance

**Unrankable.** Separate scores exist, but no eligible directional panel of distinct named designs or LLMs was confirmed on the mapped task.

## Performance profiles

Cells show rank/panel size. An em dash marks absence from the selected panel. Top three counts include ties and can include every participant in a small panel.

### Memory architectures

| Entity | L01 | L02 | L03 | L04 | L05 | L06 | E02 | E03 | E04 | E05 | Types entered | First places | Top three |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| A-Mem | — | 3/5 | 3/5 | — | 6/7 | 2/2 | 6/7 | 3/4 | — | — | 6 | 0 | 4 |
| EverMemOS | — | — | — | — | 3/7 | — | 3/7 | — | — | — | 2 | 0 | 2 |
| Generative Agents | — | — | — | 3/4 | — | — | — | — | — | — | 1 | 0 | 1 |
| LangMem | — | 4/5 | 2/5 | — | — | — | — | — | — | — | 2 | 0 | 1 |
| LightMem | — | — | — | — | 1/7 | — | 3/7 | 2/4 | — | — | 3 | 1 | 3 |
| MEM1 | — | — | — | — | — | — | — | — | 2/2 | 2/2 | 2 | 0 | 2 |
| MRAgent | — | 1/5 | 1/5 | — | — | — | — | — | — | — | 2 | 2 | 2 |
| Mem0 | 4/5 | 2/5 | 4/5 | — | 5/7 | — | 6/7 | — | — | — | 5 | 0 | 1 |
| MemAgent | — | — | — | — | — | — | — | — | 1/2 | 1/2 | 2 | 2 | 2 |
| MemGPT | — | — | — | 1/4 | — | — | — | — | — | — | 1 | 1 | 1 |
| MemGuard | — | — | — | — | — | 1/2 | — | — | — | — | 1 | 1 | 1 |
| MemOS | 1/5 | — | — | — | 4/7 | — | 3/7 | 1/4 | — | — | 4 | 2 | 3 |
| MemTree | — | — | — | — | — | — | — | 4/4 | — | — | 1 | 0 | 0 |
| Memobase | 5/5 | — | — | — | — | — | — | — | — | — | 1 | 0 | 0 |
| MemoryBank | — | — | — | 2/4 | — | — | — | — | — | — | 1 | 0 | 1 |
| MemoryOS | — | 5/5 | 5/5 | — | — | — | — | — | — | — | 2 | 0 | 0 |
| SCMemory | — | — | — | 4/4 | — | — | — | — | — | — | 1 | 0 | 0 |
| Supermemory | 3/5 | — | — | — | — | — | — | — | — | — | 1 | 0 | 1 |
| T-Mem | — | — | — | — | 2/7 | — | 1/7 | — | — | — | 2 | 1 | 2 |
| TACITREE | — | — | — | — | 7/7 | — | 1/7 | — | — | — | 2 | 1 | 1 |
| Zep | 2/5 | — | — | — | — | — | — | — | — | — | 1 | 0 | 1 |

### Underlying LLMs

| Entity | P01 | P02 | Types entered | First places | Top three |
| --- | --- | --- | --- | --- | --- |
| ChatGPT | 2/5 | — | 1 | 0 | 1 |
| Claude-Opus-4.5 | — | 2/2 | 1 | 0 | 1 |
| GPT-4 | 1/5 | — | 1 | 1 | 1 |
| GPT-5.2 | — | 1/2 | 1 | 1 | 1 |
| Llama2-70B | 3/5 | — | 1 | 0 | 1 |
| Llama2-7B | 5/5 | — | 1 | 0 | 0 |
| PaLM2 | 4/5 | — | 1 | 0 | 0 |
