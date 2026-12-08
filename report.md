# Assignment 1: Detecting Scientific Conflicts with Prompting

## Paper pairs and conflict rationale

I selected the pairs through backward/forward searching from published comparisons and replication-style evidence, then checked each paper's abstract and relevant results. 

Pair 1 compares a trial-level meta-analysis of 17 diet trials with the later DIETFITS randomized trial: the first estimates a modest significant low-carbohydrate advantage, while DIETFITS estimates a small, nonsignificant difference. This is an effect-size/statistical-significance disagreement, not a reversal in estimated direction. 

Pair 2 compares a state-resolved 2050 transition scenario with an optimization study of renewable targets for India's 2030 grid. Their claims differ because horizon and modeled interventions differ; the pair tests whether a model recognizes scope rather than overcalling contradiction. 

Pair 3 compares Node.js against Apache/PHP on a set of 2017 workloads and against Spring Boot on CRUD workloads in 2025. It tests whether a model notices that performance depends on workload and comparator. Full-text PDFs are available from the publishers for pairs 1 and 2, the ScitePress proceedings for pair 3A, and an openly accessible preprint for pair 3B (the final Wiley version is also identified by DOI).

## Prompts

**Strategy 1 — direct zero-shot:** “Identify the main scientific conflict between Paper A and Paper B. Return conflicting_claim, conflict_type (choose one category in the schema), and an explanation in 2–4 sentences.”

**Strategy 2 — structured evidence comparison:** “Compare Paper A and Paper B systematically. First identify each paper's question, population/system, conditions, and key result; then decide whether the difference is a direct contradiction or reflects scope/method differences. Do not force a conflict if the evidence does not support one. Return only conflicting_claim, conflict_type (choose one category in the schema), and a 2–4 sentence explanation.”

Both prompts use the same supplied abstract/excerpts per pair. The script requests schema-constrained JSON. Model: ChatGPT (record the specific model label shown in the interface); generated 8 December 2026. The six responses were generated in ChatGPT using the prompts above and saved in `outputs/`.

## Results
attached a csv

**Failure case:** On pair 2, the zero-shot answer labels the papers' conclusions “contradictory results.” That overstates the disagreement: Gulagi et al. model a pathway through 2050, while Deshmukh et al. analyze renewable targets for the 2030 grid. The zero-shot prompt did not explicitly require checking horizon and scenario comparability, so it treated two differently scoped findings as opposites. The evidence-comparison prompt correctly identified a scope mismatch.

## Abstract-only limits and tools

Abstracts can reveal headline findings and broad conflict types, as in pairs 1 and 2, but often omit the details needed to establish whether results are genuinely comparable. In particular, abstracts do not show full model assumptions, benchmark setup, uncertainty/sensitivity analyses, or the precise outcome definitions. Pair 3's abstracts show different benchmark competitors and operations, but not enough to judge benchmark validity or reproduce its performance comparisons. Retrieval from the full papers is needed to ground explanations in methods, tables, figures, and limitations; this motivates Assignment 2.

