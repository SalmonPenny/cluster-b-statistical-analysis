# Which memory architectures stand out across failure types?

**Carry two names into a broader evaluation: LightMem and MemOS.** LightMem leads the primary comparison among systems tested on at least two types in at least two papers. MemOS leads when we restrict that comparison to configurations without RootMem additions. **MRAgent is the clearest specialist** for questions about past conversations. The evidence supports a shortlist and a specialist, with no identifiable winner across the full taxonomy.

| Finding | Number to put on the slide | What qualifies it |
|---|---|---|
| LightMem and MemOS have the strongest multi-study profiles in the primary comparison | **0.722 and 0.667** across the same three types. Head-to-head, each wins once and they tie once. | Each score measures relative position among the competitors tested. LightMem’s L05 win uses LightMem + RootMem. MemOS’s E02 tie uses MemOS + RootMem. |
| Configuration and benchmark choices change the lead | Across the five strategies, the multi-study screen favors **LightMem in three and MemOS in two**. With RootMem additions excluded from the primary panels, MemOS scores **0.800**, LightMem **0.583**. | Two strategies use identical panels. The two base-only scores each cover two types, with only evidence recall in common. |
| MRAgent has the strongest repeated performance on episodic QA | **First of five on all three** LoCoMo tasks: single-hop, multi-hop and temporal QA. | All three use the same four opponents, paper, reader and judge. Omitting that paper removes its evidence. |
| Agent-directed memory access merits a controlled evaluation | MRAgent and MemGPT led **four primary episodic QA panels in two studies**. Their type-balanced group score fell from **1.000 to 0.833** under maximum overlap. | All four outcomes are proxies. The two systems occupy separate comparison groups and differ from their competitors in several features. |
| Coverage and performance tell different stories | **A-Mem** has the broadest primary evidence, seven of ten architecture types and eleven opponents. Its mean score is **0.298**. | **MemAgent** has a perfect score on two write-failure types, both against MEM1 alone. Neither breadth nor an unbeaten record settles overall strength. |

**How we scored.** Within each matched evaluation, a system gets one point per opponent it beats and half a point for a tie. Its panel score is the fraction of available points earned. We average across the failure types on which it was evaluated. Ten of the original 15 types have eligible architecture comparisons. The primary evidence splits 18 systems into three groups with no head-to-head path between groups. The study mix, competitor roster and missing types limit any generalization.

**Suggested conclusion slide**

> **LightMem and MemOS are the strongest candidates for broader testing. MRAgent leads the observed episodic QA tasks.** Which system leads depends on the failure, the competitors and the configuration tested.

**Oral explanation.** “We compared systems only when they faced the same task under a matched protocol. LightMem and MemOS both held up across more than one study, but they traded wins. MRAgent’s three wins are especially clear for episodic questions, and all three came from one experiment. The most useful next comparison would put these candidates on the same retrieval, grounding and episodic tasks with a common reader.”

[Performance heatmap](figures/type_profiles.png) · [Strategy sensitivity](figures/strategy_sensitivity.png) · [Methods and quantitative results](methodology.md)
