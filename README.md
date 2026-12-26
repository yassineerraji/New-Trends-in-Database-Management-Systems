# How Good Are Query Optimizers, Really?

Our presentation of the paper by Leis, Gubichev, Mirchev, Boncz, Kemper and Neumann (PVLDB 2015), which received the VLDB Test of Time Award in 2025.
Final project for *New Trends in Database Management Systems*, BSc AIDAMS, CentraleSupélec and ESSEC, January 2027.
By Jacopo Fuga, William Peltier, Simon Amar and Yassine Erraji.

**[Report (PDF)](report/report.pdf)** · **[Slides (PDF)](presentation/slides/slides.pdf)** · **[DuckDB experiment](experiment/)**

[![Title slide of our presentation, links to the full slides](presentation/title_slide.png)](presentation/slides/slides.pdf)

## In short

Why can two plans for the same SQL query differ so much in speed?
The paper answers with measurements on real data. The optimizer's size estimates are often far off, more so as joins accumulate, and these errors usually explain the slow plans. The cost model and the plan space matter too, but less.

We explain this on a small example of our own. In our movie database, directors born in Paris make only French movies. A textbook optimizer misjudges one join by a factor of 20, and the plan it picks produces almost ten times more rows than the best one. Both return the same two movies.

We then set the same trap for DuckDB 2.0.1. It makes the same mistake, but in our test the mistake costs little. On JOB query 6a, the gap between the slowest and the fastest join order falls from 9.2× to 1.4× once DuckDB's run-time join filters are on.

## What is in this repository

| Folder | What it holds |
|---|---|
| [`report/`](report/) | the report (`report.pdf`, 5 pages) and its LaTeX source |
| [`presentation/slides/`](presentation/slides/) | the slides (`slides.pdf`, 32 pages) and their LaTeX source |
| [`experiment/`](experiment/) | our DuckDB experiment, with its own README, scripts and raw results |
| [`notes/`](notes/) | our working notes on the paper, its impact, the worked example and our sources |
| [`sources/`](sources/) | the papers and pages we cite, as downloaded |

`presentation/` also holds the storyline and the visual plan we drafted before the slides.

## Sources

The papers in `sources/` belong to their authors and publishers. We keep these copies so that every number we quote can be checked against its source. The report gives the venue and year of each work where it first cites it.
