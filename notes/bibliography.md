# Bibliography

One list for the slides and the report. **[read]** we read it, **[checked]** we checked the page, **[via retro]** details from the 2025 retrospective only.

## Core

1. **[read]** V. Leis, A. Gubichev, A. Mirchev, P. Boncz, A. Kemper, T. Neumann. 2015. How Good Are Query Optimizers, Really? *PVLDB* 9(3): 204–215. https://doi.org/10.14778/2850583.2850594 — `sources/Leis2015_How_Good_Are_Query_Optimizers.pdf`
2. **[read]** V. Leis, B. Radke, A. Gubichev, A. Mirchev, P. Boncz, A. Kemper, T. Neumann. 2018. Query optimization through the looking glass, and what we found running the Join Order Benchmark. *The VLDB Journal* 27(5): 643–668. https://doi.org/10.1007/s00778-017-0480-7 — `sources/Leis2018_Looking_Glass.pdf` (author manuscript)
3. **[read]** V. Leis, A. Gubichev, A. Mirchev, P. Boncz, A. Kemper, T. Neumann. 2025. Still Asking: How Good Are Query Optimizers, Really? *PVLDB* 18(12): 5531–5536. https://doi.org/10.14778/3750601.3760521 — `sources/Leis2025_Still_Asking.pdf`
4. **[checked]** VLDB Endowment. VLDB Test of Time Award. https://www.vldb.org/awards_10year.html — `sources/VLDB_Test_of_Time_Awards.html` (saved 23 Dec 2026)
5. **[read]** J. Zhao, K. Su, Y. Yang, X. Yu, P. Koutris, H. Zhang. 2025. Debunking the Myth of Join Ordering: Toward Robust SQL Analytics. *Proc. ACM Manag. Data* 3(3), SIGMOD 2025. arXiv:2502.15181 — `sources/Zhao2025_Debunking_Join_Ordering.pdf`
6. **[checked]** DuckDB. Join Operations (DuckDB 2.0 documentation). https://duckdb.org/docs/2.0/guides/performance/join_operations.html — `sources/DuckDB_Join_Operations.html` (saved 23 Dec 2026)
7. **[checked]** DuckDB repository, `benchmark/imdb` (the 113 JOB queries). https://github.com/duckdb/duckdb/tree/main/benchmark/imdb (accessed 23 Dec 2026)

## Background (as cited in [1] and [3])

8. P. G. Selinger et al. 1979. Access Path Selection in a Relational Database Management System. *SIGMOD*, 23–34.
9. G. Lohman. 2014. Is Query Optimization a "Solved" Problem? ACM SIGMOD Blog. https://wp.sigmod.org/?p=1075
10. G. Moerkotte, T. Neumann, G. Steidl. 2009. Preventing Bad Plans by Bounding the Impact of Cardinality Estimation Errors. *PVLDB* 2(1): 982–993. (q-error)

## Follow-up work [via retro]

11. **[read]** A. Kipf et al. 2019. Learned Cardinalities: Estimating Correlated Joins with Deep Learning. *CIDR*. (MSCN, JOB-light: 70 of the 113 JOB queries, one to four joins) — `sources/Kipf2019_Learned_Cardinalities.pdf` (arXiv:1809.00677)
12. R. Marcus et al. 2021. Bao: Making Learned Query Optimization Practical. *SIGMOD*, 1275–1288.
13. X. Wang et al. 2021. Are We Ready For Learned Cardinality Estimation? *PVLDB* 14(9): 1640–1654.
14. **[read]** P. Negi et al. 2021. Flow-Loss: Learning Cardinality Estimates That Matter. *PVLDB* 14(11): 2019–2032. (CEB: about 13K queries on IMDb, over 100× larger than JOB) — `sources/Negi2021_Flow_Loss_CEB.pdf` (arXiv:2101.04964)
15. K. Lee, A. Dutt, V. R. Narasayya, S. Chaudhuri. 2023. Analyzing the Impact of Cardinality Estimation on Execution Plans in Microsoft SQL Server. *PVLDB* 16(11): 2871–2883.
16. M. Interlandi. 2024. Running a Query Optimizer Advisor in Production: What we Learned (and What the Model didn't). HPTS 2024.
17. D. Justen et al. 2024. POLAR: Adaptive and Non-invasive Join Order Selection via Plans of Least Resistance. *PVLDB* 17(6): 1350–1363.
18. Y. Yang, H. Zhao, X. Yu, P. Koutris. 2024. Predicate Transfer: Efficient Pre-Filtering on Multi-Join Queries. *CIDR*.
19. T. Schmidt, V. Leis, P. Boncz, T. Neumann. 2025. SQLStorm: Taking Database Benchmarking into the LLM Era. *PVLDB* 18(11).
20. **[read]** R. Marcus et al. 2019. Neo: A Learned Query Optimizer. *PVLDB* 12(11): 1705–1718. (evaluated on JOB, TPC-H and Corp) — `sources/Marcus2019_Neo.pdf` (arXiv:1904.03711)
21. **[read]** J. Wehrstein, T. Eckmann, R. Heinrich, C. Binnig. 2025. JOB-Complex: A Challenging Benchmark for Traditional & Learned Query Optimization. VLDB 2025 Workshop AIDB. (30 harder queries on the IMDb data of JOB) — `sources/Wehrstein2025_JOB_Complex.pdf` (arXiv:2507.07471)
