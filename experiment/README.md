# Bonus experiment: does DuckDB fall into the trap?

We run our worked example and one real JOB query on DuckDB 2.0.1, with DuckDB's own join order and with every join order we can force.
The experiment illustrates the paper on a modern engine. It does not replicate it.
The report discusses it in its bonus section, the slides on pages 21 to 23.

## What we found

- **DuckDB repeats our error.** On our example, 200 times larger, it estimates 199 rows where the join of directors and movies has 4,000, the same factor of 20. It then picks T4, like the textbook optimizer of our worked example.
- **But the mistake costs little.** T4 produces 9.6 times more join rows than T1, yet runs only 1.16 times slower with run-time filters off. With them on, all five trees take 14.5 to 15.3 ms. Every tree scans the same 10 million movie_keyword rows, and without filters probes a hash table with each of them. Our cost measure ignores this shared work.
- **On JOB 6a, the filters change the picture.** The 18 forced join orders differ by 9.2× with run-time filters off, and by 1.4× with them on. DuckDB's estimates were off by up to 7.2×, yet no forced order beat its own plan.

## Files

| File | What it does |
|---|---|
| `example.sql` | builds our worked example, 200 times larger |
| `run_example.py` | runs it with DuckDB's plan and with the five join trees T1 to T5 |
| `load_job.sql` | loads the five IMDb tables of JOB query 6a |
| `job_6a.sql` | JOB query 6a, word for word |
| `run_job.py` | runs it with DuckDB's plan and with the 18 left-deep join orders |
| `measure.py` | times a query and reads DuckDB's profile of it |

| In `results/` | What it holds |
|---|---|
| `example.csv`, `job6a.csv` | one line per plan and filter setting, with its runtime in ms (median, min, max) |
| `example_estimates.csv`, `job6a_estimates.csv` | for each join of DuckDB's own plan, its estimate, its true size and the q-error |
| `plans/` | DuckDB's profile of every run, as JSON |

In the CSV files, `true_join_rows` is our cost measure, the rows the joins would produce. `executed_join_rows` is what they actually produced, fewer when run-time filters drop rows early.

## How to run

```sh
python3 -m venv .venv
.venv/bin/pip install duckdb==2.0.1
.venv/bin/python run_example.py   # a few seconds
.venv/bin/python run_job.py       # about 5 minutes, downloads about 820 MB first
```

The scripts build their databases in `data/` (about 620 MB, not in git).

## Method

- **Forced join orders.** `SET disabled_optimizers = 'join_order'` makes DuckDB keep the join tree as written. It still picks the build side of each hash join. We checked every executed tree in its profile.
- **Run-time filters.** Once a hash table is built, DuckDB uses its keys to skip rows during the scan. Every plan ran with these filters on, the default, and off (`join_filter_pushdown` disabled too).
- **Timing.** One thread, one warm-up run, then the median of ten runs. Every plan's answer is checked.
- **Machine.** Apple M2 (8 cores), 8 GB RAM, macOS 15.7.7, Python 3.13.5. Run on 25 December 2026.

## Limits

One engine, one machine, one thread and two queries.
Zhao et al. (SIGMOD 2025) measured the same ratio on DuckDB 0.9.2, over random left-deep orders of all JOB queries, and found 30.4× on average and 371× at worst.
Our 1.4× is for one query on a newer version, so it does not contradict them.
