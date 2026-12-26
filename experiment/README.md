# Bonus experiment: does DuckDB fall into the trap?

We run the same query with DuckDB's own join order and with forced join orders,
and compare estimated rows, true rows and runtimes. The experiment illustrates
the paper on a modern engine. It does not replicate it.

## Files

| File | What it does |
|---|---|
| `example.sql` | builds our worked example 200 times larger (exact counts, see below) |
| `load_job.sql` | loads the 5 IMDb tables of JOB query 6a (same source as DuckDB's own JOB benchmark) |
| `job_6a.sql` | JOB query 6a, copied verbatim from the Join Order Benchmark |
| `measure.py` | timing, and reading the executed plan from DuckDB's profiler |
| `run_example.py` | Part A: our example, DuckDB's plan and the 5 join trees T1–T5 |
| `run_job.py` | Part B: JOB 6a, DuckDB's plan and the 18 left-deep join orders |
| `results/` | CSV results, `log.txt` (console output) and `plans/` (one profile per run) |

`data/` holds the two DuckDB files (about 620 MB). It is not in git: the scripts rebuild it.

## How to run

```sh
python3 -m venv .venv
.venv/bin/pip install duckdb==2.0.1
.venv/bin/python run_example.py   # a few seconds, builds data/example.duckdb first
.venv/bin/python run_job.py       # about 5 minutes, downloads about 820 MB first
```

## Method

- **Forcing a join order.** `SET disabled_optimizers = 'join_order'` turns off DuckDB's join ordering. DuckDB then keeps the join tree as written with explicit, parenthesized `JOIN`s. It still chooses which side of each join builds the hash table. We check every executed tree in the profile, we do not trust the setting alone.
- **Run-time filters on and off.** By default DuckDB passes filters from one join to the scans below other joins while the query runs (shown as "Dynamic Filters" in its plans). Every plan runs twice: with these filters on (the default) and off (`join_filter_pushdown` added to the disabled optimizers).
- **Estimates.** DuckDB computes join estimates during join ordering. So they exist only for DuckDB's own plan, and we report them only there.
- **Four things kept apart:** DuckDB's estimated rows, the true rows of each join (counted with `count(*)`), the rows each join actually produced (fewer than the true rows when run-time filters remove rows early) and the runtime.
- **Timing.** 1 thread, 1 warm-up run, then 10 timed runs. We report the median (min and max in the CSV). Every plan's answer is checked: 400 for Part A, "Iron Man 3" for Part B.
- **Machine.** Apple M2 (8 cores), 8 GB RAM, macOS 15.7.7, Python 3.13.5, DuckDB 2.0.1. Data in memory after the warm-up run.

## Data

**Part A: our worked example ×200.** Every count of `notes/worked_example.md` is multiplied by 200:
20,000 directors (400 born in Paris), 200,000 movies (10,000 French, 4,000 of them by Paris-born directors),
10,000,000 movie_keyword rows, 500 keywords ('murder' on 20,000 movies). Answer: 400.
`run_example.py` recounts the true rows of every join from the data. They equal the worked example ×200 for all five trees.

**Part B: JOB query 6a.** We chose it because its 5 tables are few enough to force every left-deep join order. Tables: cast_info (36.2 M rows), movie_keyword (4.5 M), name (4.2 M), title (2.5 M), keyword (134 k).
Answer: marvel-cinematic-universe, Downey Jr., Robert, Iron Man 3 (the same as in DuckDB's benchmark answers).
The 5 tables allow 36 left-deep orders without cross products, so 18 distinct ones once the first two tables are treated as one pair (DuckDB picks the build side itself).

## Results (run of 25 December 2026)

Runtimes are medians in ms. "Join rows" = rows produced by all joins of the plan, our cost measure on the slides.

**Part A: our example ×200** (`results/example.csv`, `results/example_estimates.csv`)

| Tree | True join rows | Runtime, filters on | Runtime, filters off |
|---|---:|---:|---:|
| T1 (best with true sizes) | 21,400 | 14.5 | 17.4 |
| T2 | 501,400 | 15.0 | 24.3 |
| T3 | 24,400 | 14.8 | 17.2 |
| T4 (chosen with estimates) | 204,400 | 15.3 | 20.2 |
| T5 | 700,400 | 14.9 | 26.3 |
| DuckDB's own plan (= T4) | 204,400 | 14.2 | 19.6 |

- DuckDB makes our error: it estimates 199 rows for director ⋈ movie, the truth is 4,000 (q-error 20.1). The two larger results are also about 20× too low (10,523 vs 200,000, and 20 vs 400).
- With these estimates it picks T4, the same tree as the textbook optimizer of our worked example.
- But T4 costs little: with filters off it is 1.16× slower than T1 (20.2 vs 17.4 ms), although it produces 9.6× more join rows. With filters on, all five trees run in 14.5–15.3 ms.
- Why: every tree scans all 10 M movie_keyword rows. With filters off, each of them then probes a hash table, and the hash joins take more than half of the time even in T1. With filters on, the scan already drops all but a few of them (400 remain in T4, 1,000 in T1), and the scan takes most of the time. Our cost measure counts only the rows the joins produce, so it misses this shared work. With filters on, DuckDB also drops most movie_keyword rows during the scan: T4 produces 4,800 join rows instead of 204,400.

**Part B: JOB 6a** (`results/job6a.csv`, `results/job6a_estimates.csv`)

- DuckDB's own plan is the left-deep order keyword, movie_keyword, title, cast_info, name. Its join estimates are off by 1.3× to 7.2× (for example 217 rows estimated vs 1,224 true after the cast_info join).
- Filters off: the 18 forced orders take 326 ms to 2,985 ms, a ratio of **9.2×**. The slowest six start by joining cast_info with movie_keyword, which alone produces 215.8 M rows.
- Filters on (DuckDB's default): the 18 orders take 230 ms to 325 ms, a ratio of **1.4×**. No order produces more than 3,588 join rows, against up to 233 M without the filters.
- DuckDB's own plan was at least as fast as every forced order in both settings (223 ms with filters, 319 ms without).

**Unexpected results, reported as they are**

- In our example the join order barely changes the runtime, even with filters off (see Part A). The worked example's 9.6× is a difference in join rows, not in time.
- Forcing an order also costs DuckDB its estimates: they are needed to choose build sides. Forcing DuckDB's own order gave 232 ms instead of 223 ms, because some hash tables were built on the other side (on 391,666 title rows, for example).
- With join ordering off, DuckDB prints no meaningful join estimates. So estimates are compared only for DuckDB's own plan.

**How far this goes.** One engine, one machine, one thread, one constructed query and one real query. Zhao et al. (2025, Table 1) measured this ratio for DuckDB 0.9.2 over random left-deep plans of every JOB query: 30.4× on average, from 1.1× for the most robust query to 371× for the least robust one. Our 1.4× is for one query and a newer version, so it does not contradict them. What our filters-off run does show is that, for 6a, the run-time filters are what keeps the ratio small. Our interpretation, not tested further: DuckDB's run-time filters apply, in a simple form, the idea behind predicate transfer (slide "Should we improve estimates or rely on them less?"), which is to filter one table with the join keys of another while the query runs.
