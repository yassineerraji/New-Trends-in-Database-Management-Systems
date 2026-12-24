# The paper: core notes

Leis, Gubichev, Mirchev, Boncz, Kemper, Neumann. *How Good Are Query Optimizers, Really?* PVLDB 9(3): 204–215, 2015. [Local copy](../sources/Leis2015_How_Good_Are_Query_Optimizers.pdf). Page numbers follow the PVLDB pagination.

> **Warning.** The plan-space numbers of 2015 (Sec. 6) were wrong because of a data-handling mistake. The 2018 journal version ([local copy](../sources/Leis2018_Looking_Glass.pdf)) corrects them, and the conclusions still hold. Quote only the corrected values below. All other numbers are identical in both versions.

## In five sentences

1. A cost-based optimizer picks a join order with three components: cardinality estimation, a cost model and plan enumeration (Fig. 1).
2. The authors built the Join Order Benchmark (JOB) on real IMDb data, because synthetic benchmarks such as TPC-H share the estimators' assumptions and hide their errors (Fig. 4).
3. Join estimates of five systems are often far off, errors grow with the number of joins, and they are mostly underestimates (Sec. 3).
4. Running plans chosen with estimated vs. true cardinalities shows that these errors usually cause the slow plans. A more robust engine avoids most disasters when only primary-key indexes exist (Sec. 4).
5. The cost model and plan enumeration matter too, but less than estimation errors in this in-memory setting (Sec. 5–6).

## Background: textbook estimation (Sec. 2.3)

- Per-column statistics (histograms, most common values, distinct counts). Selectivities of several predicates are multiplied.
- Join size: |T1 ⋈ T2| = |T1| · |T2| / max(dom(x), dom(y)), where dom = number of distinct values of the join key.
- Three assumptions: **uniformity**, **independence** (also between joined tables) and **inclusion** (keys of the smaller domain always find a match).
- A **join-crossing correlation** links predicates on different tables, e.g. "actors born in Paris are likely to play in French movies" (Sec. 4.4). It breaks independence, and no tested system detected such correlations (p. 208).

## The Join Order Benchmark (p. 205–206)

- IMDb snapshot (May 2013), 21 tables, 3.6 GB of CSV. Largest tables: `cast_info` (36 M rows) and `movie_info` (15 M).
- 113 queries from 33 structures, 3 to 16 joins (8 on average). Select-project-join only, equi-joins, some `LIKE` and `OR` filters.
- Written by hand as realistic questions, not designed to trick optimizers.

## Method

- Change one component at a time, keep the rest fixed, in one engine.
- Estimates of five systems (PostgreSQL, HyPer, three anonymized commercial systems) for every intermediate result, compared with true counts from `SELECT COUNT(*)`.
- A modified PostgreSQL accepts injected cardinalities. Plans chosen with estimates or with true cardinalities all run on PostgreSQL's engine, so the comparison is between estimates, not engines.
- PostgreSQL 9.4, single core, all data in RAM. The timeout and the number of repetitions are not reported.
- **q-error** = max(est/true, true/est), so 1 is perfect. **Slowdown** = runtime with estimates / runtime with true cardinalities.

## Key results

| Claim | Number | Source |
|---|---|---|
| Base-table estimates are mostly fine | median q-error 1.00–1.06 for all 5 systems, but maxima from 43.4 to 104,000 | Table 1 |
| Join estimates are often far off | routinely off by 1000× or more | Fig. 3, p. 207 |
| Errors grow with joins | PostgreSQL off by ≥ 10× for 16% / 32% / 52% of estimates with 1 / 2 / 3 joins (best system: 15% / 25% / 36%) | p. 208 |
| Estimates are brittle | 3, 9, 128 or 310 rows estimated for 2,600 true, depending only on the order of tables in the query | p. 208 |
| Better statistics can make things worse | true distinct counts increase underestimation ("two wrongs that make a right") | Sec. 3.4, Fig. 5 |
| Bad estimates give slow queries | queries less than 2× slower: 78% with DBMS A's estimates (the best), 53% with DBMS B's | p. 209 |
| Two causes of disasters | nested-loop joins chosen on tiny estimates, hash tables sized from underestimates. With both fixed, fewer than 4% of queries are more than 2× slower | Sec. 4.1, Fig. 6c |
| More indexes, harder problem | with foreign-key indexes, 40% of queries are at least 2× slower | Fig. 7b, p. 210 |
| Cost model matters less | a tuned cost model and a trivial one give runtimes 41% and 34% faster than PostgreSQL's default model (true cardinalities, geometric mean), "dwarfed" by the effect of estimates | p. 212 |
| Tree shapes (corrected) | zig-zag trees at most 1.88× worse than bushy, right-deep up to 6,108× worse (FK indexes) | Journal 2018, Table 3 |
| Enumeration (corrected) | dynamic programming with PostgreSQL's estimates: median 1.42×, max 35.3× the optimal cost (FK indexes) | Journal 2018, Table 4 |

Do **not** use the uncorrected 2015 plan-space figures: 44% / 39% / 4%, 101× / 115× / 48,120×, 738,349×, 186,367×.

The authors' lesson (p. 209): choosing operators purely on estimated cost, without regard to uncertainty, is risky. Prefer robust operators that adapt at runtime.

## Misreadings to avoid

1. Not "only estimation matters": the cost model, enumeration, engine robustness and indexes all change the outcome.
2. Not a ranking of products: every runtime comes from PostgreSQL's engine (p. 208).
3. Sec. 6 reports costs from a simple cost model with true cardinalities, not measured runtimes.
4. The results hold for single-threaded, in-memory PostgreSQL 9.4. On disk, the cost model matters more (journal, Sec. 8).
5. "Left-deep" and "right-deep" follow the Garcia-Molina convention: the left input of a hash join is the build side.

## Our assessment (to discuss)

**Strengths:** real, correlated data. Clean isolation by injecting cardinalities. Estimates from five systems. Distributions rather than averages. Several index configurations. Concrete diagnosed causes. A public benchmark.

**Limitations:**
- One data set and 113 hand-written SPJ queries.
- One engine (single-threaded, in-memory PostgreSQL 9.4), and fixes specific to it.
- Sec. 6 relies on a cost model instead of measurements.
- No timeout or repetition count reported.
- Components interact (errors can cancel out), so their effects are not fully separable.
- The plan-space numbers needed a correction.
- On a newer benchmark (SQLStorm), optimizers overestimate instead (retrospective, 2025).

**Overall:** the central claim is well supported. The exact effect sizes are specific to PostgreSQL in memory, as the authors say themselves.
