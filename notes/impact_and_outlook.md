# Impact, critique and outlook: core notes

Main sources, all in `sources/`: the 2025 retrospective by the original authors, the 2018 journal version, the Robust Predicate Transfer paper (Zhao et al., 2025) and the VLDB award page.
Labels: **[read]** we read it ourselves. **[via retro]** only known from the retrospective's summary: read it before using any detail.

## Recognition

- **2025 VLDB Test-of-Time Award** (official page) [read]. The committee values impact "in practice, e.g., in products and services" and "significant follow-through research by the community". Our evidence is mainly about research. Evidence of impact on products is thin, and we should say so.
- Yearly citations (Google Scholar, as reported by the authors): 35 in 2017, 176 in 2024 (retrospective, Sec. 1).
- Published in the Experiments & Analyses track of PVLDB.

## Why it became influential (retrospective, Sec. 1–2) [read]

- It challenged the belief that query optimization was "a solved problem".
- It gave evidence for what industry already saw. Lohman (IBM, 2014): the cost model introduces errors "of at most 30%", the cardinality model "of many orders of magnitude".
- JOB made the problem measurable, and was easy to adopt: only inner joins on integer keys, manageable size.
- It became the standard target of the "learned optimizer" wave. This is our reading, consistent with the retrospective linking citation growth to learned approaches.
- The authors: "Much of the impact of our paper stems from the wide adoption of the Join Order Benchmark" (retrospective, Sec. 2) [read]. Evidence we checked ourselves: Neo is evaluated on JOB, JOB-light (MSCN) and JOB-Complex are cut from it, CEB generates queries on its IMDb data, DuckDB keeps it in its benchmark suite.

## What followed

| Direction | Representative work | Status |
|---|---|---|
| Extended version | Leis et al., VLDB Journal 2018: disk experiments, corrected plan-space numbers | read |
| Learned cardinality estimation | MSCN and the JOB-light variant (Kipf et al., CIDR 2019) | read |
| Learned optimizers | Bao (Marcus et al., SIGMOD 2021) | via retro |
| Critical evaluation of learned estimators | Wang et al., "Are We Ready for Learned Cardinality Estimation?" (PVLDB 2021) | via retro |
| New, harder benchmarks | CEB (Negi et al., PVLDB 2021, read), JOB-Complex (Wehrstein et al., AIDB 2025, read), SQLStorm (Schmidt et al., PVLDB 2025, via retro) | mixed |
| Learned optimizers tested on JOB | Neo (Marcus et al., PVLDB 2019) | read |
| Industry study | Lee et al. on SQL Server (PVLDB 2023): misestimates hurt more when more indexes exist | via retro |
| Runtime adaptivity | POLAR (Justen et al., PVLDB 2024) | via retro |
| Making join order matter less | Predicate Transfer (Yang et al., CIDR 2024), Robust Predicate Transfer (Zhao et al., SIGMOD 2025) | RPT read |

## Systems: what we may and may not claim

**May claim:**
- DuckDB includes JOB in its benchmark suite (`benchmark/imdb` on GitHub, checked 23 Dec 2026).
- Learned techniques "have yet to see widespread adoption in industry" (retrospective, Sec. 4.1). Microsoft reported limited gains in production for a Bao-style approach (via retro: Interlandi, HPTS 2024).
- Runtime adaptivity is "increasingly widespread" (retrospective, Sec. 4.4). The retrospective does not credit the paper for this, so neither do we.

**May not claim:**
- That any product changed because of this paper.
- That PostgreSQL's runtime hash-table resizing came from the paper. It was an upcoming PostgreSQL 9.5 feature that the authors backported.
- That RPT is part of DuckDB. It is a research fork built by the RPT authors.

## Ten years later: the authors' view (retrospective) [read]

- Estimation errors remain "widespread and often the dominant factor behind poor query plans".
- About 10% of JOB queries did not finish in reasonable time in PostgreSQL 9.4 because of estimation errors (Sec. 1). This figure is not in the 2015 paper.
- They do not claim JOB is "realistic", only "reasonable" (Sec. 2). It is small and lacks GROUP BY, outer joins and subqueries, and the way its queries were written "may also influence some of the findings": optimizers overestimate on SQLStorm.
- Learned optimization on JOB is "vulnerable to overfitting", and regressions block adoption because users "are quick to report regressions" (Sec. 5).
- Outlook: combine static and run-time optimization, use new kinds of metadata, keep benchmarking robustly (Sec. 5).

## Robust Predicate Transfer (Zhao et al., SIGMOD 2025) [read]

- **Idea:** before joining, filter every table with Bloom filters passed along the join graph (in the spirit of Yannakakis, 1981). Useless rows disappear early, so the join order matters much less.
- **Robustness factor** = slowest / fastest runtime over random join orders, single thread. On JOB with left-deep plans (Table 1): plain DuckDB 30.4 on average and 371 at worst. With RPT: 1.2 and 1.6. Cite Table 1, because the text gives other worst-case values.
- 1.46× faster than DuckDB's own plans on JOB (Table 3). No guarantee for cyclic queries.
- It does not fix the estimates. It makes execution less sensitive to them.

## Critique and outlook

**Limitations:**
1. Workload: one data set and 113 hand-written queries. Even the authors do not call JOB representative.
2. Generality: runtimes come from one engine, single-threaded and in memory. On disk the cost model matters more (journal). Modern techniques such as RPT can make join order far less critical.
3. Reliability: the plan-space numbers needed a correction, and the timeout and repetitions are not reported.
4. Components interact, so their effects cannot be cleanly separated.

**Open problems:** join-crossing correlations, learned methods that overfit and cause regressions, cyclic queries, and systems with little metadata such as data lakes.

**Our ideas (to discuss, not claims):** judge estimators by their worst plans rather than average error. Repeat the JOB method on a modern engine (our DuckDB experiment is a tiny step). Test whether robust execution and better estimation are complementary.
