# Relative performance across the original 15 memory-failure types

## Result and target of inference

**The strongest multi-study candidates are the LightMem and MemOS lineages.** In the primary maximum-architectures selection they face each other on three types across two sources and two workload lineages. LightMem has a small advantage by mean normalized rank, 0.722 versus 0.667. They divide their three direct comparisons equally. The strongest unaugmented candidate under a two-type, two-paper minimum is **MemOS**, and the strongest observed episodic-QA specialist is **MRAgent**. These conclusions answer different questions. An all-type winner, a transferable architecture-family effect and calibrated first-place probabilities remain unidentified. [Slide summary](presentation.md) · [Performance profiles](figures/type_profiles.png)

The target is the mean position of an evaluated configuration’s design lineage among its actual competitors on its observed failure types, conditional on a specified benchmark-selection strategy. As a secondary question, we ask which lineages still lead when we require evidence on multiple types and in multiple papers. This threshold is an interpretive sensitivity choice. A source paper is a publication count. Independence is unknown, and we report conservative workload-lineage counts separately.

### Analysis population

- The fixed taxonomy has **ten architecture-rankable types**, L01–L06 and E02–E05. P01/P02 compare underlying LLMs. P03/P04/E01 lack eligible architecture panels. Missing cells contribute neither a win nor a loss. [Original taxonomy](../original_failure_mode_taxonomy.md) · [Locked strategy mapping](../multi_strategy_benchmark_mapping.csv)
- We ranked **all 161 eligible architecture panels** once each using the audited observation IDs, original direction, exact scores and existing pairwise comparability decisions. Overlapping maximal panels contain 748 memberships from 282 distinct observations. Averaging this inventory would overweight studies that publish many configurations. Only the preselected panels contribute to the main synthesis. [All panel scores](eligible_panel_scores.csv) · [Audit ledger](../../data/comparability.csv)
- The five selections reuse **14 unique architecture panels, 61 observations, 21 lineages and seven papers**. The primary strategy includes **43 observations in ten panels**, 18 lineages, four benchmarks, six source papers and four workload lineages. The four benchmark labels are LoCoMo, MemBench, IMLogic and the Mem-α validation set. Across strategies, IMLogic and HaluMem share a workload lineage because IMLogic reuses HaluMem histories. Shared LoCoMo tasks also travel together. Four blocks remain a small basis for assessing robustness. [Observations with source IDs](observations.csv) · [Source audit](../final_scientific_audit.md)
- Primary selection maximizes comparable architecture count. Maximum overlap favors recurring competitors. The targeted MemOS sensitivity favors MemOS inclusion. Minimum benchmarks minimizes workload. Citation-based selection uses the existing Google Scholar snapshot. We reused the locked selection before accessing scores. The two additional architecture panels needed for the citation strategy were checked against MemBench Table 10 (participation emotion accuracy, an L05 proxy) and HaluMem Table 3 (Medium QA hallucination category, E02 proxy). The latter’s rubric includes incorrect answers. [Selection rules](../multi_strategy_benchmark_selection.md) · [Source checks](test_core.py)

## Scoring and evidence coverage

For system i in a panel of n systems, orient the original metric toward better performance. Let r be the midrank, giving tied values their average position. The normalized score is **(n − r)/(n − 1)**. Equivalently, it is the fraction of opponents beaten plus half the fraction tied. A score of 0.5 means performance at the panel midpoint. This is an ordinal comparison on observed point estimates. A tiny win and a large win carry equal weight until a practical tie threshold is applied. Raw effect sizes remain available with their original endpoint and unit. [Source observations](observations.csv) · [Earlier panel gaps](../strategy_rankings/unique_panel_rankings.csv)

We average one normalized score per observed type per lineage within each strategy. We retain configurations, backbone, judge, table, source, measurement class and competitors. A shared lineage can represent a base system on one task and an augmented configuration on another. Panel scores have a common mathematical range but competitor strength and item difficulty still differ. The exact head-to-head result on shared types is stronger evidence for choosing between two systems than comparing their separate marginal scores.

**Primary standings.** The network has components of 12, 4 and 2 lineages with 34, 6 and 1 direct edges. A path through another competitor establishes graph connectivity only. The table shows selected rows within each component. The full table gives all lineages and ranks, paper, benchmark, cohort and opponent counts across all strategies. [Complete ranking](rankings.csv) · [Comparison network](figures/comparison_network.png)

| Component | Lineage | Mean position | Types | Papers / workload lineages | Distinct opponents | Interpretation |
|---|---|---:|---:|---:|---:|---|
| Largest | MRAgent | 1.000 | 3 | 1 / 1 | 4 | Unbeaten on three LoCoMo QA proxies against the same roster |
| Largest | MemGuard | 1.000 | 1 | 1 / 1 | 1 | First of two on false-premise rejection |
| Largest | T-Mem | 0.875 | 2 | 1 / 1 | 6 | Both endpoints come from IMLogic |
| Largest | LightMem | 0.722 | 3 | 2 / 2 | 7 | Strongest mean among the four primary lineages with ≥2 types and ≥2 papers |
| Largest | MemOS | 0.667 | 3 | 2 / 2 | 7 | Leads evidence recall and the base-only multi-paper sensitivity |
| Largest | Mem0 | 0.333 | 5 | 2 / 2 | 9 | Second-broadest type coverage |
| Largest | A-Mem | 0.298 | 7 | 4 / 2 | 11 | Broadest coverage, at the panel midpoint on three types and below it on four |
| MemBench | MemGPT | 1.000 | 1 | 1 / 1 | 3 | Leads the knowledge-update panel |
| Write failures | MemAgent | 1.000 | 2 | 1 / 1 | 1 | Beats MEM1 on write corruption and omission |

A demanding interpretation of breadth is performance at or above the observed panel midpoint in several types and studies. LightMem and MemOS both achieve this on all three of their primary types, spanning L and E. MRAgent does so on three types in a single study. A-Mem has the widest evaluation but meets this criterion on three of seven types. Sparse scheduling leaves generalist capability on the other types an open question. The comparisons are descriptive and the audit contains no all-system contest.

## Direct matchups, trade-offs and alternative panels

For each strategy the undirected graph contains an edge only when the two architectures share an eligible panel. The W/L/T table counts each selected type once. A second share first averages within workload lineage and then gives each represented lineage equal weight. Repeated papers, common backbones or reuse in another strategy do not generate additional trials for inference. [Pair ledger](pairs.csv) · [Pairwise heatmap](figures/pairwise_results.png)

- **LightMem versus MemOS** is one win, one loss, one tie. LightMem + RootMem leads base MemOS by **10.79 percentage points** on L05 implicit-constraint accuracy. Base LightMem and MemOS + RootMem tie on E02 fabrication traps. Base MemOS leads base LightMem by **23.50 points** on E03 evidence recall. Equal type weighting gives either system half of the head-to-head points. Equal workload-lineage weighting gives MemOS **0.625** because its E03 win is from a separate lineage, whereas L05 and E02 share a study. Variation in third-party competitors explains why the marginal rank scores can differ even with a tied direct record.
- **Pareto comparisons** require the same two systems on at least two common types. At zero tolerance each lineage above equals or exceeds A-Mem throughout their three common types, with strictly better printed scores on all three. LightMem and MemOS exhibit a trade-off against one another even at three percentage points. MRAgent leads each of its four LoCoMo opponents on every primary type they share. These are local dominance relations on observed support. They cannot be chained into a universal front across different outcome sets. At a positive tolerance, we report a pairwise sensitivity relation only. [Shared-type differences and dominance](shared_support.csv)
- **Alternative-panel check.** Across the full eligible inventory only seven lineage-pair/type combinations occur in multiple papers. We checked every observation pair for these combinations, deduplicating repeated membership in cliques. Only **one of seven** has the same strict winner everywhere: Mem0 versus Memobase on L01. The differences favor Mem0 by 6.90 points on HaluMem-Medium omission (8.65 for Mem0-Graph) and 4.26 points on LoCoMo single-hop QA. For E02, MemOS beats or ties Mem0 across both source papers, which share histories. For L02, Mem0 leads A-Mem in the MRAgent study and A-Mem leads in TeleMem. Different configurations, readers, metrics and cohorts constrain transfer. Each selected strategy alone has zero same-pair/same-type comparisons repeated across source papers. [Seven comparisons](recurring_summary.csv) · [Configuration-level evidence](recurring_comparisons.csv)

## Sensitivity to selection, missingness and evidence dependence

| Strategy | LightMem score (types) | MemOS score (types) | Highest with ≥2 types and ≥2 papers in their component | What drives the result |
|---|---:|---:|---|---|
| Maximum architectures, primary | 0.722 (3) | 0.667 (3) | LightMem | Three shared types, two augmented configurations |
| Maximum architecture overlap | 0.722 (3) | 0.667 (3) | LightMem | L02 switches to a disjoint MemBench roster. MemoryBank leads that component at 0.833. |
| MemOS inclusion | 0.722 (3) | 0.750 (4) | MemOS | Adds HaluMem’s L01 omission result for MemOS |
| Minimum benchmarks | 0.722 (3) | 0.667 (3) | LightMem | Exactly the primary panels |
| Citation-based | 0.667 (1) | 1.000 (2) | MemOS | E02 uses HaluMem QA and L05 uses MemBench emotion accuracy. LightMem has only E03. |

The five choices are related views of the same evidence. The three selections favoring LightMem use exactly the same three LightMem/MemOS matchups. MRAgent scores 1.000 wherever selected, entering two or three types, always in one study. MemAgent beats its sole opponent twice in all five strategies. [Strategy figure](figures/strategy_sensitivity.png) · [Scenario results](sensitivity.csv)

| Primary perturbation | Consequence |
|---|---|
| Weight each represented domain equally, then its types equally | LightMem rises to 0.792, MemOS falls to 0.625. Both have one L and two E types. Each absent domain receives zero weight in this observed-support summary. |
| Require minimum coverage | At three types MRAgent leads its component. At four only Mem0 (0.333) and A-Mem (0.298) qualify. Filters retain the original panel roster for scoring. Changing the coverage rule changes the question. |
| Exclude RootMem additions and recompute ranks on surviving rosters | Among the same four multi-paper candidates, MemOS leads at **0.800** and LightMem scores **0.583**. Each retains two types, with only E03 in common. |
| Retain direct measurements only | Five architecture types remain in the primary analysis. MRAgent’s evidence drops out. MemOS scores 0.750 and LightMem 0.583. Directness is relative to the subtype: a forced-choice trap, evidence recall and open-ended hallucination rates measure different events. |
| Count absolute differences ≤1 or ≤3 percentage points as practical ties | T-Mem falls from 0.875 to 0.625 at either threshold. All seven primary IMLogic fabrication-trap values lie within one point. MemAgent falls to 0.750 because its corruption advantage is only 0.67 points. MRAgent remains at 1.000. These exploratory tolerances express practical preferences, with 0.01 on a proportion scale equal to one point. |
| Delete one benchmark, paper or linked workload lineage | Dropping LoCoMo or the MRAgent paper leaves MRAgent unevaluable. Dropping Root Memory leaves LightMem at 0.667 and MemOS at 1.000. Dropping Agent-Native Memory gives 0.750 versus 0.500. Each reduced graph is reconstructed. |

**Uncertainty that the data can support.** We enumerated the empirical cluster bootstrap over four workload lineages, drawing four entire blocks with replacement (256 equally weighted ordered draws). Every occurrence carries its complete original panels, opponents and scores. We report architecture availability and score percentiles conditional on availability. In the primary analysis LightMem and MemOS are evaluable in 240/256 draws (93.75%). Their conditional 5th–95th percentiles are **0.667–0.750** and **0.500–1.000**. MRAgent is evaluable in only 175/256 (68.36%), scoring 1.000 whenever its workload appears. The degenerate conditional range reveals single-source dependence. These are composition sensitivities for four observed workloads. They do not measure item-level sampling error or give posterior probabilities. Published runs and uncertainty vary by source, the test sets were selected purposefully, and methods can share generated answers or user histories. [Block stability](block_stability.csv)

## Why probabilistic first-place and top-three estimates remain unresolved

Bradley–Terry represents pairwise log odds by an ability difference. Plackett–Luce represents a ranked contest by sequential choices proportional to exp(ability). Neither assigns a data-supported relative location to disconnected groups. Under each of the five strategies there are three undirected components. Even crediting exact ties in both directions, **none of the 15 strategy-component graphs is strongly connected**. The primary components have respectively 5, 4 and 2 strongly connected subgroups. The unregularized BT likelihood separates. Inside a component, repeated ranks on the same questions supply little independent information about a probability of outperforming a rival on a future type. PL can avoid pretending that the pairs in one ordering are independent, but it still requires comparable repeated contests and an interpretable choice model across rosters. [Graph diagnostics](model_diagnostics.csv)

We quantified prior sensitivity in the isolated two-design write component. Conservatively collapsing its two agreeing endpoints to one directional block gives one observed MemAgent win. Under a centered normal prior on its BT ability contrast with standard deviation 0.5, 1.5 or 4, the fitted inverse logit at the posterior mode changes from **0.529 to 0.675 to 0.877**. The data are identical. Treating the two endpoints as independent would add artificial precision. This is a penalty-sensitivity illustration, not a posterior win probability. Across disconnected components the likelihood is exactly invariant to relative offsets. Given these diagnostics we present component-specific observed positions and block stability, and leave predictive probabilities and a probabilistic ranking plot unreported. Recovering a population estimand would require an explicit target task distribution, overlapping fixed configurations and opponents, independent cohorts, paired outcomes or valid covariance, and comparable assessment protocols. [Penalty illustration](prior_sensitivity.csv)

## Architectural properties and scientific interpretation

Agent-directed memory access is the most promising **family hypothesis for episodic QA**. MRAgent and MemGPT lead their four primary panels, for a type-balanced family position of 1.000 across two studies. It drops to 0.833 under maximum overlap. The four primary outcomes are proxies and the two systems belong to disconnected components. Graph or linked-note implementations cover seven primary types with a mean of 0.476. Both systems in the write component have RL-trained memory management, so their group mean necessarily equals 0.5. This design provides no between-family evidence about learning. Source-affirmed mechanism tags are configuration-specific, can overlap and are incomplete. An absent tag conveys unknown status. Family means average within each type before averaging types; group-specific rosters and type coverage preclude causal comparison. [Family methods and results](family_analysis.md) · [Within-panel family comparisons](family_within_panel.csv)

Benchmark developers, quality of comparisons and differing budgets can affect the standings. For example, HaluMem’s author overlap with the MemOS team makes an external reference evaluation valuable. The newly verified MemBench emotion column is an indirect preference/constraint outcome, so a change of winner there has limited specificity for L05. Model performance on retrieval, faithful generation, writes and abstention should continue to be distinguished at presentation. The evidence for a universal architecture or feature winner is insufficient; the clearest actionable contrast is to test base LightMem and base MemOS, alongside MRAgent on episodic QA, with the same reader and opponents across several independent workloads.

## Statistical references and reproduction

- Demšar (2006), *Statistical Comparisons of Classifiers over Multiple Data Sets*, motivates within-dataset rank comparisons. Our incomplete rosters and linked workloads preclude applying its complete-block tests as if all systems ran on all datasets. [JMLR](https://www.jmlr.org/papers/v7/demsar06a.html)
- Bradley and Terry (1952), *Rank Analysis of Incomplete Block Designs. I. The Method of Paired Comparisons*, and Plackett (1975), *The Analysis of Permutations*, provide the likelihoods assessed above. [Bradley–Terry](https://doi.org/10.1093/biomet/39.3-4.324) · [Plackett](https://doi.org/10.2307/2346567)
- Wainer (2023), *A Bayesian Bradley–Terry model to compare multiple ML algorithms on multiple data sets*, motivates modeling practical equivalence and examining prior sensitivity. Its common-dataset comparison target would require additional design alignment here. [JMLR](https://www.jmlr.org/papers/v24/22-0907.html)
- Davison and Hinkley (1997), *Bootstrap Methods and their Application*, provides background on resampling at the dependence unit. Our small, purposive inventory supports a descriptive resampling exercise. [Cambridge](https://doi.org/10.1017/CBO9780511802843)

From this directory, run the commands below with Python 3 and the project plotting dependencies (Matplotlib and NumPy). The first command verifies the saved selections against source observations, ranks the full eligible inventory and writes the strategy-specific inputs. The scripts use local files and deterministic calculations. Tests independently reconcile selected scores, architecture identities, direct ledger edges, W/L/T, tied midranks, panels shared across strategies, perturbations, family summaries and source checks.

```bash
python -B core.py
python -B sensitivity.py
python -B families.py
python -B recurring.py
python -B model_diagnostics.py
python -B prior_sensitivity.py
python -B plots.py
python -B -m unittest discover -v
```
