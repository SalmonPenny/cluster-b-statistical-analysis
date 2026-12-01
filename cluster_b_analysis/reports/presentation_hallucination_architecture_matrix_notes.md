# Hallucination types by memory architecture

**Scope.** The balanced set covers LongMemEval, HaluMem, PRISM, LoCoMo and RealMem. The matrix includes all 31 named architecture and mitigation lineages with audited subtype scores in this set.

A-Mem, AtomMem, Cognee, GAM, LangMem, LD-Agent, Letta, LightMem, Mem-T, Mem0, MemAgent, MemBook, MemGPT, MemGuard, Memobase, MemoChat, MemoryBank, MemoryOS, MemOS, MemTree, MemZero, MRAgent, Oracle Agent Memory, RMM, SimpleMem, SIRIN, Supermemory, Synthius-Mem, TeleMem, TRUSTMEM, Zep.

- **Solid square** means the lineage has a strict matched comparison against another named lineage for that subtype in at least one selected benchmark.
- **Open ring** means the lineage has a verified subtype score in the selected set with no strict matched edge in that set.
- **Blank** means the selected evidence establishes no audited architecture-level score for that cell. Conceptual relevance and results from other benchmarks fall outside this encoding.

A marked cell indicates evidence availability. Some metrics are proxies, and comparisons apply within the source panel. PRISM contributes P01/P02 comparisons of underlying LLMs, which explains the blank architecture cells for those types.

[Final taxonomy](original_failure_mode_taxonomy.md) · [Balanced selection](benchmark_selection_analysis.md) · [Architecture evidence](failure_mode_architecture_coverage.csv) · [Matched metric reference](rankable_hallucination_type_metrics.md)
