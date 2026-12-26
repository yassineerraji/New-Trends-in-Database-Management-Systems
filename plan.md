# Final edits to the slides and report

## Three priorities

- [ ] **Slide 29 and report p. 5 — Make the critique your own.** Replace the in-memory bullet with “Runtime filters can make a poor join order less costly. On JOB 6a, the slowest forced order took 9.2× as long as the fastest without filters and 1.4× with them.” Replace the generic next step with “Test all 113 JOB queries with filters on and off.” Replace the report’s last sentence with “Even with a 20-fold estimation error, DuckDB’s chosen order ran almost as fast as the best one in our example.”

- [ ] **Slide 22 and report p. 4 — Separate scans from hash probes.** Remove the claim that every row probes the hash table. “T4 scans 10 million movie_keyword rows either way. With filters on, only 400 reach the join.” On p. 4, label 204,400 → 4,800 as total output across all three joins.

- [ ] **Slides 11–12 and report pp. 2 and 4 — Test the course model.** Under the formula, write “As in class, we approximate cost by adding up each join’s output. This leaves out scans.” Label the trees T4 and T1 on slide 12. On p. 2, replace “almost ten times the work” with “1,022 join rows versus 107.” On p. 4, write “With filters off, T4 produced 9.6 times as many join rows as T1 but took only 16% longer.”

## Quick corrections

- [ ] **Slide 26** — Describe Robust Predicate Transfer as “tested in a research version of DuckDB” to match p. 5.
- [ ] **Slide 5 and report p. 1** — Define inclusion as “Every key in the smaller domain has a match in the larger one.”
- [ ] **Slide 15** — Write “The authors measured runtime to compare estimators and used model costs to compare search algorithms.”
- [ ] **Both PDFs** — Cross-check figures, units and filter settings. On slide 17, add “Percentages are rounded independently” to explain the difference between 36% + 18% and the reported 53% for DBMS B.
