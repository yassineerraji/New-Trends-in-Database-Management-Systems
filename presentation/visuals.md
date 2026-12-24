# Visual plan (draft 4, matches the first version of the slides)

**Goal:** each slide is understood in five seconds from its visual alone. The narration adds the detail.

## One visual system for the whole deck

- **Color always means the same thing.** Orange `#f47230` = what the optimizer estimates or chooses. Blue `#257de0` = what is true or measured. Grey `#b3b3b3` = context. White background, text in `#191919` (secondary `#666666`). The orange/blue pair is colorblind-safe (checked). Orange and blue are for marks (bars, lines, nodes), never for text, and color is never the only cue: every mark also has a label.
- **One typeface: Calibri.** It ships with Office, and our previews render it true to width. The join symbol ⋈ uses Cambria Math, because Calibri has no glyph for it. Titles are full sentences, 30 pt, left-aligned. Body text 16–20 pt, labels at least 14 pt. Only footers and the reference list use 12 pt.
- **One layout:** 16:9. Section tag top left, title, one dominant visual (at least 60% of the slide), footer with speaker name and source. At most 25 words of running text per slide.
- **Three recurring visual "words"**, introduced once and then reused, so the audience learns them only once:
  1. *Query diagram:* tables as boxes with their row counts, joins as lines, filters as tags (slides 6, 17).
  2. *Join tree:* drawn the same way every time, each node labeled "est. X / true Y", edge thickness proportional to the true number of rows (slides 2, 9, 10, 12, 18, 23).
  3. *Estimate-vs-truth chart:* log scale, orange estimate against blue truth, the gap labeled as a factor such as "×20" (slides 8, 13, 18).

## Slide by slide

| # | Visual | Built from |
|---|---|---|
| 1 | Title on a quiet join-tree motif. No stock images | — |
| 2 | Two join trees for the same question, edge thickness = rows: one thin path (107 rows), one thick (1,022). One shared answer box on top (2 movies). Large "371×" callout with its source | worked example, Zhao et al. 2025 (Table 1) |
| 3 | Pipeline SQL → enumerate → **estimate** → cost → plan, with "estimate" highlighted as the weak link | our drawing |
| 4 | **Grid of independence:** our 1,000 movies as a grid of 20 rows (one per country) and 50 columns. Under independence, the 20 movies of Paris-born directors form one column, so only 1 cell is both French and Paris-directed: 2% × 5% = 0.1%. Formula beside it | worked example |
| 5 | Lohman's quote in large type. The paper's three questions, numbered | Leis et al. 2015 (p. 204), Lohman 2014 |
| 6 | Query diagram of our example: 4 tables with their row counts, 3 filters. The hidden correlation drawn as a dashed line between the Paris and France filters | worked example |
| 7 | Two grids: under independence 1 cell (orange), in our data 20 cells of the France row (blue). "×20" and the q-error beside them, plus the exact single-table estimates | worked example |
| 8 | Estimate vs. truth for the 6 intermediate results (log scale). Results without the Paris–France join: orange and blue coincide. Results with it: a ×20 gap, labeled | worked example |
| 9 | The chosen join tree in orange, each node labeled "est. X / true Y". Edge thickness shows the true rows, so the 1,000-row step stands out | worked example |
| 10 | The best tree in blue next to the chosen one, total rows processed below each (107 vs. 1,022) | worked example |
| 11 | The key numbers of JOB (113 queries, 21 tables, 3–16 joins) beside the original Fig. 4, cropped and cited. It prints no values, so we may not redraw it | Leis et al. 2015, Sec. 2.1–2.2, Fig. 4 |
| 12 | Method diagram that mirrors slide 10: same query, plan from estimates vs. plan from true sizes, runtimes compared, 5 systems supplying estimates | Leis et al. 2015, Sec. 2.4 |
| 13 | Bars: share of estimates off by ≥ 10× at 1, 2 and 3 joins, PostgreSQL vs. DBMS A | Leis et al. 2015, p. 208 |
| 14 | 100% stacked bars of slowdowns per system, one hue from light (fine) to dark (disaster). Callout: under 4% after the two fixes | Leis et al. 2015, table p. 209 |
| 15 | Left: bars of the cost-model gains (41%, 34%) and the "dwarfed" quote. Right: dot plot on a log scale, median and worst slowdown per tree shape | Leis et al. 2015 (p. 212), Leis et al. 2018, Table 3 (corrected) |
| 16 | Two columns, "convincing because" and "limited because", four short items each | our assessment |
| 17 | "Lab card": the query diagram plus the setup (DuckDB version, hardware, threads, repetitions) | experiment |
| 18–19 | Runtime of every forced join order as a dot, DuckDB's own plan highlighted. Estimated vs. actual rows per join | experiment (final form chosen after the run) |
| 20 | Three reasons as three columns. "35 → 176 citations per year" as two large numbers (only two data points, so no line chart) | Leis et al. 2025 |
| 21 | Timeline 2015–2025 with two lanes, "better estimates" and "needing estimates less", and a "systems and products" strip below | impact notes |
| 22 | Three columns: limits, open problems, what we would do next | impact notes |
| 23 | Callback to slide 2's two trees, now with the answer and three takeaways | — |
| 24 | References in two columns | bibliography |

## Rules

- Every diagram is our own drawing. In the evaluation, redraw a chart only from exact numbers printed in the paper. Where only a figure exists, show the original figure, cropped and cited. Never read values off a figure by eye.
- The same quantity always uses the same unit and scale: sizes in rows, times in ms or s, log scales labeled as log scales.
- Charts are drawn with native PowerPoint shapes, never screenshots. The only image in the deck is the original Fig. 4 (slide 11). Each has its message as title, labeled axes with units, its source in a corner, and direct labels rather than a legend where possible.
- Step-by-step reveals only where they follow the narration (slides 7, 10, 21). The PDF shows the final state of each slide, which must read well on its own.
- Check every slide at the size of a laptop video window. If a label is hard to read there, it is too small.
