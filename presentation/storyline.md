# Storyline (draft 4)

**Two questions drive the talk.**
- Ours, technical: *why can two plans for the same SQL query differ so much in speed?*
- The handout's: *why did this paper become influential, and what happened afterwards?*

**Arc:** a puzzle → the mechanism on our own example → the paper's evidence → our own test in 2026 → ten years of impact → what is still open.
**One running example** (`notes/worked_example.md`): a small movie database (directors, movies, keywords) in which directors born in Paris make French movies. It is a variant of the paper's own example of a hidden correlation, actors born in Paris playing in French movies (Sec. 4.4). It appears in the hook, the worked example and the experiment.

**Display rules**
- Each title states the slide's message in one sentence, and the content proves it.
- Every slide carries a small section tag with the handout's exact names: "1. Problem and context", "2. Key idea", "3. Evaluation", "Bonus experiment", "4. Impact", "5. Critique and outlook".
- Every number and every impact claim shows its source on the slide, e.g. [Leis et al. 2015, Fig. 3].
- Each speaker says their name on their first slide, and the name appears in the slide footer.

| # | Title = message | Content and visual | Time |
|---|---|---|---|
| | **1. Problem and context · William · 4:00** | | |
| 1 | How Good Are Query Optimizers, Really? | Paper, authors, PVLDB 2015, 2025 VLDB Test-of-Time Award, our four names | 0:15 |
| 2 | The same question can cost very different amounts of work | Our question in plain English. Two join orders, same answer (2 movies), 107 vs. 1,022 intermediate rows (our example). At real scale: on one JOB query, DuckDB's slowest random join order ran 371× slower than its fastest [Zhao et al. 2025]. Roadmap: the mechanism, the paper's evidence, **our own DuckDB test**, ten years of impact | 1:00 |
| 3 | The optimizer bets on size estimates | Our diagram of the three components: enumerate plans, estimate their sizes, cost them, keep the cheapest | 1:00 |
| 4 | Estimates rest on simple assumptions | Selectivities multiply, the join-size formula, uniformity and independence, shown on one tiny case | 0:50 |
| 5 | In 2015, no one had tested optimizers end to end on real data | The "solved problem" belief. Components studied separately, on synthetic benchmarks like TPC-H. Lohman's quote. The paper's three questions | 0:55 |
| | *→ "Let's see on our own example what happens when the independence assumption is wrong."* | | |
| | **2. Key idea, on our worked example · Jacopo · 4:50** | | |
| 6 | Our data hides a correlation that per-table statistics cannot see | The question and its 4 tables (director, movie, movie_keyword, keyword) as a query diagram. The data rule: Paris-born directors make French movies | 1:00 |
| 7 | Where the two filters meet, the estimate is 20× too low | Single tables are estimated exactly. Callback to slide 4's square: the Paris–France join is expected to give 1 movie, the truth is 20. The q-error is introduced here | 1:00 |
| 8 | Every result built on that join inherits the error | Estimate vs. truth for the 6 intermediate results: exact without the Paris–France join, 20× too low with it. Several correlations multiply, as slide 13 will show | 0:50 |
| 9 | With these estimates, the optimizer picks a plan that looks cheap | The chosen join tree: Paris-born directors with French movies first. 51 rows expected, 1,022 in truth | 1:00 |
| 10 | With true sizes, it would pick another plan: same answer, almost 10× less work | The best tree (start from 'murder', 107 rows) next to the chosen one (1,022 rows), both sizes on every node. The algorithm was right, its inputs were wrong. **This is the paper's method in miniature:** choose with estimates, choose with the truth, compare | 1:00 |
| | *→ "One example proves nothing. Here is how the authors showed it happens in real systems."* | | |
| | **3. Evaluation · Simon · 4:50** | | |
| 11 | To see the problem, you need real, correlated data | JOB: IMDb, 21 tables, 113 queries, 3–16 joins. TPC-H estimates are near perfect, JOB's are far off (the original Fig. 4, cropped and cited) | 0:45 |
| 12 | Change one component, keep the rest fixed | The comparison of slide 10, on 113 queries: estimated or true sizes injected into PostgreSQL. Estimates of 5 systems vs. true counts. The same for cost models and enumeration | 0:45 |
| 13 | Finding 1: estimates break down as joins add up | Base tables fine (median q-error ≈ 1). Joins routinely off by 1000× or more. PostgreSQL off by ≥ 10× for 16% / 32% / 52% of estimates at 1 / 2 / 3 joins, mostly underestimates | 0:55 |
| 14 | Finding 2: bad estimates usually cause the slow plans | Slowdowns of the 5 systems in 4 merged categories (table p. 209). 78% vs. 53% of queries under 2× slower (best vs. worst estimator). Disasters come from risky nested loops and undersized hash tables: under 4% after fixing both. Said, not shown: with FK indexes, 40% are at least 2× slower | 0:55 |
| 15 | Finding 3: cost model and enumeration matter, but less | Better cost models: up to 41% faster, "dwarfed" by the effect of estimates. Exhaustive vs. greedy vs. random search with PostgreSQL's estimates, median and worst query: 1.42/35.3, 2.04/136, 2.10/3,303 × the optimal plan (2018, Table 4): moderate gains, estimates matter more. Zig-zag trees within 1.88× of the best plan (2018, Table 3) | 0:40 |
| 16 | The core claim is convincing, the exact numbers are setting-specific | Strengths: real data, clean isolation, 5 systems, full distributions. Limits: one engine (single-core, in-memory PostgreSQL 9.4), 113 hand-written queries, Sec. 6 uses model costs, numbers corrected in 2018 | 0:50 |
| | *→ "That was PostgreSQL in 2015. Does a modern engine still fall into the trap? We tested it."* | | |
| | **Bonus experiment · Yassine · 2:15** | | |
| 17 | We tested the trap in a 2026 engine | Our example's tables, scaled up, plus one real JOB query. DuckDB's own plan vs. forced join orders (join-order optimizer on vs. off). Estimated vs. actual rows (`EXPLAIN ANALYZE`). DuckDB version, hardware, threads and repetitions shown | 0:40 |
| 18 | *Message written after the run* | Results on our example, reported honestly, whatever they show | 0:55 |
| 19 | *Message written after the run* | Results on one real JOB query (to choose), same comparison | 0:40 |
| | *→ "Our test is one engine, today. What did ten years of research make of the paper?"* | | |
| | **4. Impact · Yassine · 1:45** | | |
| 20 | It became influential because it turned a vague worry into a measurable target | Why: it challenged the belief that optimization was solved, confirmed with evidence what industry already saw (Lohman), and gave everyone a simple shared benchmark [Leis et al. 2025]. Recognition: 2025 Test-of-Time Award, citations per year 35 (2017) → 176 (2024) | 0:50 |
| 21 | Ten years of answers: better estimates, or execution that needs them less | Research timeline: learned estimators (2019) and optimizers (2021), critical evaluations (2021), new benchmarks (2021–2025), Robust Predicate Transfer (2025). **Systems and products:** JOB is used to test engines (DuckDB's benchmark suite). Learned optimizers are rarely adopted (Microsoft: limited gains). We found no product change we can attribute to the paper | 0:55 |
| | **5. Critique and outlook · Yassine · 0:50** | | |
| 22 | The problem is now measured, not solved | Four limits: one data set, too small for distributed systems; inner joins only; runtimes from PostgreSQL only; in memory only (on disk, bad plans cost more: 2018, Sec. 8). Open: join-crossing correlations, regressions, cyclic queries, data lakes. Next: judge estimators by their worst plans, repeat the JOB method on a modern engine, adapt plans at run time | 0:50 |
| | **Close · William · 0:50** | | |
| 23 | Plans differ because optimizers trust estimates that real data breaks | Short answers to both questions. Three takeaways: the paper's finding, why it mattered, **what our DuckDB test showed** | 0:45 |
| 24 | References | Shown, not read | 0:05 |

**24 slides, total 19:20, four equal blocks of 4:50:** William = slides 1–5 and 23–24, Jacopo = 6–10, Simon = 11–16, Yassine = 17–22. This split is provisional, to confirm as a group. The worked example gets five slides with one idea each, because it is the hardest part to follow by ear. Rehearse towards 19:00–19:30: safely inside the 18–20 minute window.
**Report:** the same five headings as the handout, plus a labeled "Bonus experiment" section with everything needed to reproduce it.
**Slide tool:** LaTeX Beamer (`presentation/slides/`). The deck adds a section slide before each section, so it has 31 pages; slide numbers in this table are the storyline's, not the PDF's. Some titles were shortened in the deck. **To confirm as a group:** the provisional speaker split.
