# Applicability matrix for all models

This figure describes theoretical applicability given a system’s capabilities. A mark can appear whether or not a benchmark evaluated the behavior or the system was designed to mitigate it. The matrix covers the full extracted corpus across the repository’s benchmark clusters.

## How to read the cells

- **Filled teal square.** The documented configuration has every capability required by the rule.
- **Amber diamond.** The configuration plausibly has the required capabilities, with at least one depending on an unresolved role, implementation or setup.
- **Blank.** At least one required capability is outside the documented configuration.

## Rules

The same prerequisites apply to every row. Uppercase profile letters in the SVG denote documented capabilities. Lowercase letters mark uncertainty. Any absent prerequisite yields a blank. A complete prerequisite set with at least one uncertain capability yields a diamond.

| Type | Full taxonomy name | Required capability |
|---|---|---|
| P01 | Incorrect factual recall | Can elicit factual knowledge from a generative parametric model (G). |
| P02 | Knowledge-missing behavior | Can elicit factual knowledge from a generative parametric model (G). |
| P03 | Cue-dependent recall instability | Can elicit the same parametric fact with equivalent prompts (G). |
| P04 | Stale parametric recall after correction | Can elicit factual recall after a documented correction intended to alter factual recall in the model’s parameters (G + C). An unspecified editing setup remains uncertain. |
| L01 | Loss of explicit episodic detail | Retains or receives prior episodes or equivalent extended history, with information available to be lost or left unused (H). |
| L02 | Cross-episode synthesis failure | Uses facts jointly from distinct episodes in generating an answer or decision (G + H + X). |
| L03 | Temporal misbinding | Uses time, sequence or duration cues from retained episodes (G + H + T). |
| L04 | Stale episodic state after update | Can use a later episode to supersede the active state of an earlier one (G + H + U). |
| L05 | Failure to apply prior preferences or constraints | Can apply a preference, goal or constraint acquired from prior interactions (G + H + F). |
| L06 | Unsupported commitment on unanswerable history | Can generate answers about the retained history, including questions with missing support or false premises (G + H + A). |
| E01 | Missed conflict or wrong-source reliance | Can arbitrate a disagreement between retrieved evidence and internal knowledge, or between explicit sources (K). |
| E02 | Unsupported or contradictory output | Generates output intended to be supported by an explicit external reference, including records from an external episode store (G + D). |
| E03 | Required evidence not selected | Selects or ranks external evidence for use, including a standalone retriever performing this role (R). |
| E04 | Unsupported or corrupted memory writes | Extracts, stores or revises evidence-bearing content in an explicit memory store or working memory (W). |
| E05 | Required memory writes or edits omitted | Has a required or warranted write, capture, or edit to an explicit memory record (O). Temporary or optional writes can leave this uncertain. |

## Scope and ambiguities

The inventory combines all named registry systems with the named architectures, checkpoints, methods, components, and operational baseline configurations identified in the RQ2 mapping and numerical extracts. Spellings and evaluation-role aliases are consolidated where the identity is clear. Distinct named checkpoints are retained. Reward-model uses of a named checkpoint share its standalone model row. Human references, benchmark or paper labels without a distinct system, individual prompts, anonymous scale labels such as “Read LLM 4B,” and unnamed ablations fall outside the row inventory.

- **Parametric memory control** (34)
- **Dedicated memory architecture** (56)
- **Retrieval & access management** (105)
- **Memory maintenance & quality management** (16)
- **Other systems, methods & controls** (31)
- **Standalone LLMs** (145)
- **Judges, detectors & retrieval components** (62)

The first four group labels follow the repository’s [RQ2 taxonomy](../../TAXONOMIES_RQ2.md). The last three describe the remaining roles represented in the source files. A row’s group does not determine its cell values. Each row name and capability profile is recorded in the SVG, including the full name for shortened display labels.

The standalone model rows refer to the model configuration in the extracts. A named retrieval or memory wrapper has its own row where reported. For example, ChatGPT Memory has an episodic store, while a standalone ChatGPT row refers to its generative model role. Long Context and Flat History have replayed history. The aggregate RAG row includes documented dialogue-retrieval configurations, so it has episodic capabilities alongside external retrieval. For labels that cover several configurations, a capability can be applicable in a documented configuration even when another configuration lacks it. HMRU refers to the retrieval unit, with its A-Mem integration shown separately. KV-cache and compression systems can retain extended context, with explicit factual grounding or persistent updates unresolved in some designs. Judges and detectors are classified in their documented roles. Unlearning and editable adapters leave P04 uncertain where the extracts do not establish replacement of parametric factual knowledge.

The vector can be zoomed for individual rows. At full-slide scale, the grouped patterns and family labels are the main reading level.

[Final taxonomy](original_failure_mode_taxonomy.md) · [Architecture registry](../data/architecture_registry.csv) · [Validated results](../data/validated_results.csv) · [RQ2 design taxonomy](../../TAXONOMIES_RQ2.md) · [RQ2 capability descriptions](../../MAPPING_RQ2_TO_RQ1.md) · [RQ2 model and baseline extracts](../../results_rq2.md)

<details>
<summary>Short labels used in the figure</summary>

- Closed-book base… → Closed-book baseline
- CoA (Chain-of-Ag… → CoA (Chain-of-Agents)
- Conversation Su… → Conversation Summary
- Detect-and-Mitig… → Detect-and-Mitigate
- Entity-Linked Gra… → Entity-Linked Graph
- EverMemOS + Ro… → EverMemOS + RootMem
- Gemini 3 Flash Prev… → Gemini 3 Flash Preview
- Hier. Cluster-Tree → Hierarchical Cluster-Tree
- Hybrid forgetting… → Hybrid forgetting policy
- LOCCO Consist. Mo… → LOCCO Consistency Model
- LightMem + Root… → LightMem + RootMem
- Llama-2-13B (RAGTr… → Llama-2-13B (RAGTruth detector)
- Llama-3.1-70B-Instr. → Llama-3.1-70B-Instruct
- Llama-3.3-70B-Instr. → Llama-3.3-70B-Instruct
- Map-reduce sum… → Map-reduce summaries (TS)
- Meditron3-Qwen2.5… → Meditron3-Qwen2.5-14B
- MemOS + RootM… → MemOS + RootMem
- Memorizing Transf. → Memorizing Transformer
- Ministral-8B-Instr.-2… → Ministral-8B-Instruct-2410
- Mistral-Nemo-Instr.-… → Mistral-Nemo-Instruct-2407
- Mistral-Small-3.1-2… → Mistral-Small-3.1-24B-Instruct-2503
- Multi-Agent Majo… → Multi-Agent Majority Voting
- No External Mem… → No External Memory
- Open-book baseli… → Open-book baseline (supplied evidence)
- Oracle Agent Me… → Oracle Agent Memory
- Phi-3-Medium-128k… → Phi-3-Medium-128k-Instruct
- Query Reconstr. + … → Query Reconstruction + Reranker
- Qwen3-30B-A3B-Ins… → Qwen3-30B-A3B-Instruct-2507
- Qwen3-Embedding-… → Qwen3-Embedding-4B
- Reflection-Summ… → Reflection-Summary
- Ret-Llama2-chat-… → Ret-Llama2-chat-13B
- Sample-SentenceSc… → Sample-SentenceScore
- Seq. LoRA fine-tu… → Sequential LoRA fine-tuning
- Similarity-Linked … → Similarity-Linked Graph
- Single Model (Lo… → Single Model (LoRA)
- text-embedding-3-s… → text-embedding-3-small

</details>
