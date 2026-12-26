# Towards 20/20

Where we stand on 26 December 2026. The slides and the report are strong. A fair grader would likely give them about 18/20 today, plus the 2 bonus points for the experiment. The video is a third of what we hand in, and we have not recorded it yet. So 20/20 is realistic but not guaranteed. It depends on the few fixes below and, above all, on a good video.

The items are ranked by gain per hour. Tick them as we go.

## 1. Fix first (about 30 minutes)

- [ ] **Slide 26, the Robust Predicate Transfer card.** It says "robust joins in DuckDB". The handout itself says this method "is still research, not a standard feature of production engines", and the professor wrote that sentence. Change it to "robust joins in a research DuckDB fork". The report already says it correctly.
- [ ] **Slide 29, add our own critique.** Most limits on that slide come from the authors themselves. Add the one our experiment found. In a modern engine with run-time filters, a bad join order costs far less (from 9.2× down to 1.4× on JOB 6a). The report already makes this point. Section 5 says that “our small test suggests they change the picture”, and the bonus section ends on it. So only the slide needs the change.
- [ ] **Push the latest changes to GitHub.** The report links to the repository, so it must show the final state. Not pushed yet are the first names on the slides and the report's new page layout.

## 2. Link our work to the course (about 30 minutes)

The Relational Algebra lecture (slide 26 of 47, "Join order and intermediate cardinalities") ranks two join trees by their total join output. That is exactly our cost, C_out. The lecture then warns that "Output cardinalities are a cost proxy. Actual costs also depend on scans, algorithms, memory and physical properties." That is exactly what our DuckDB test shows.

- [ ] Say it in the talk on slide 11, where C_out appears. It is the cost proxy from lecture 2.
- [ ] Say it again on slide 22. Our 20× error barely mattered in DuckDB because every plan scans and probes the same 10 million rows, the very caveat the lecture names.
- [ ] Add one sentence to the report, in the bonus section. Page 4 still has room for about three lines. Page 2 is full, so Section 2 cannot take it.

The professor will recognise their own slide. It shows we connected the paper to the course, at almost no cost in space.

## 3. The video (most of the remaining grade)

The handout asks for 18 to 20 minutes, a substantial part for every member, and voices that are clearly identifiable.

- [ ] **Write the four speaker scripts from the final deck.** Do not start from storyline.md, which is out of date. Same writing rules as the report.
- [ ] **Rebalance the four blocks.** The new slide 26 makes Yassine's block the longest (bonus, impact and critique). Either give the critique slide to William, who closes the talk, or keep it with Yassine and trim his script. Aim for 4:30 to 5:00 per block and 19:00 in total, so a slow or a fast take still lands between 18 and 20 minutes.
- [ ] **Each speaker names themselves** at the start of their block, for example "I'm Simon, and I'll take the evaluation". The first names on the section slides back this up.
- [ ] **Use the section slides as hand-offs.** The grey card at the bottom recaps the section that just ended. The next speaker reads it, then asks the new section's question.
- [ ] **Explain the visuals rather than read them.** Point the cursor at what you describe, especially on slides 3, 9 to 12, 22 and 23. Read slide 14's figure as a shape. The JOB boxes spread wide, and the TPC-H boxes stay flat.
- [ ] **Sound.** Use the same microphone and the same quiet room for all four if possible. No music. Even out the levels before export. Bad audio costs more than any slide.
- [ ] **Rehearse with a stopwatch, then record block by block.** Time the final cut again.
- [ ] **Export as MP4 in 1080p**, then watch the whole file once before submitting.

## 4. Polish (optional, about 1 hour)

- [ ] **Logos on the title and thank-you slides**, as in the report, instead of "CentraleSupélec × ESSEC". The two deliverables will then look designed together. The title slide is done. The thank-you slide still has the old line.
- [ ] **A fresh pair of eyes.** One member who did not write the report reads it aloud once and checks every number on the slides against it. The numbers to check are 20×, 1,022 against 107 rows, 51.1, DuckDB's errors of up to 7× on 6a, 78% against 53%, under 4%, 41% and 34%, 1.42 and 35.3, 199 against 4,000, 9.2× and 1.4×, 371× to 1.6×, and 35 to 176 citations.
- [ ] **PDF properties.** Give both PDFs a proper title and the four authors in their metadata.
- [x] **Repository.** Delete experiment/__pycache__ from GitHub and add it to .gitignore.

## 5. Already decided, leave as is

- **The report's page layout.** Section 2 ends on page 2, the bonus starts on page 4, and Impact starts on page 5. Pages 2 and 5 are full. Any line added there moves the breaks, so cut the same length on the same page and recompile.
- **No reference list.** Each work gives its venue at first mention. A compact list would push the report past 5 pages.
- **Slide 14 keeps the paper's original figure.** Redrawing it would mean reading values off an image.
- **No more experiments.** The bonus is capped at 2 points, and the current experiment already earns them.

## 6. Submission

- [ ] The submission folder holds exactly Query_Optimizers_Video.mp4, Query_Optimizers_Presentation.pdf and Query_Optimizers_Report.pdf.
- [ ] Final checks. The report is 5 pages and its page breaks still hold, the video runs 18 to 20 minutes, and all four voices are heard.
- [ ] Submit on 1 January 2027, one day before the deadline, to leave room for upload problems.

## Done since the first version of this file

- [x] Report layout, 26 December. Page breaks before the bonus and before Impact, and one paragraph of Section 2 set a line shorter.
- [x] Three small cuts on page 5, so Impact and Critique fit on one page. A repeated citation in Impact, the opening sentence of Critique, and a few words in the conclusion. No claim changed.
- [x] Equal space, 27pt, above and below Table 1 and Figure 2.
