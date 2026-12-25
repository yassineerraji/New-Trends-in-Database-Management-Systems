# NTDBMS final project: paper presentation

Course *New Trends in Database Management Systems*, BSc AIDAMS (CentraleSupélec × ESSEC).
Group: Jacopo FUGA, William PELTIER, Simon AMAR, Yassine ERRAJI (main contact).
**Deadline: 2 January 2027.** Everything is in English.
Audience level: final-year students who know SQL, relational algebra, indexes and query plans.

## The paper (final choice)

Leis, Gubichev, Mirchev, Boncz, Kemper, Neumann. *How Good Are Query Optimizers, Really?* PVLDB 9(3): 204–215, 2015. 2025 VLDB Test-of-Time Award.

- **Our central question:** why can two plans for the same SQL query differ so much in speed?
- **Its finding:** cardinality estimation errors are frequent, grow with the number of joins and usually cause bad plans. The cost model and enumeration matter too, but less, in its setting. Never reduce it to "only estimation matters".
- Keep four things apart: the optimizer's estimates, the true intermediate sizes, the chosen plan and the measured runtime.

## What we hand in

Handout: `course/project-paper-presentation.pdf` (authoritative).

| File | Requirement |
|---|---|
| `Query_Optimizers_Video.mp4` | 18–20 min, slides with voice-over, all four speak substantially |
| `Query_Optimizers_Presentation.pdf` | the slides |
| `Query_Optimizers_Report.pdf` | 2–5 pages |

Talk and report follow the five required sections:
1. Problem and context.
2. Key idea, on a small **original** worked example (reusing the paper's figures is not enough).
3. Evaluation: how the claims were tested, and whether the evidence is convincing.
4. Impact: follow-up research, systems, awards, with sources.
5. Critique and outlook.

**Bonus (up to 2 points, we do it):** a small hands-on experiment, e.g. DuckDB with and without join-order optimization.

## Plan (proposals, not final)

- **Talk:** see `presentation/storyline.md` (draft): about 19 minutes. Slides in LaTeX Beamer, in `presentation/slides/` (`slides.tex`, and `slides_v2.tex`, the same deck with less text since a speaker presents it, and no references slide (30 pages); style in `ourstyle.sty`, join trees in `trees.tex`). Compile with XeLaTeX (Overleaf: Compiler > XeLaTeX) or `tectonic slides.tex`. 31 pages: title, a section slide that opens each section and closes the previous one, 22 content slides, references. The first PowerPoint version is in `archive/`. Four speaking blocks of 4:50 each, assigned for now (to confirm as a group): William opens and closes, Jacopo presents the worked example, Simon the evaluation, Yassine the experiment, impact and outlook.
- **Report:** about 4 pages, the five sections easy to find, references included.
- **Worked example:** done, see `notes/worked_example.md`. Four tables (director, movie, movie_keyword, keyword) in which Paris-born directors make French movies. Its numbers are exact for our constructed data. State its simplifications on the slides.
- **Experiment:** DuckDB with a short Python script, on our example's tables plus one real JOB query (IMDb data, about 1.75 GB to download). Run each query with DuckDB's plan and with forced join orders (`SET disabled_optimizers = 'join_order,build_side_probe_side'`). Check the executed plan with `EXPLAIN`, since the setting alone proves nothing. Compare estimated vs. actual rows and runtimes. Record the DuckDB version, hardware, thread count and repetitions. A first, too complex version is in `archive/` and is not used.

## Workspace

```text
CLAUDE.md      this brief
course/        handout and lecture slides (given, never edited)
sources/       papers and pages we cite, as downloaded (never edited)
notes/         our notes: paper_synthesis.md, impact_and_outlook.md, bibliography.md, worked_example.md
archive/       superseded work (first experiment, long notes, PowerPoint slides), not used
experiment/    later: the DuckDB experiment
presentation/  storyline.md, visuals.md, slides/ (LaTeX source and PDF), later the four speaker scripts
report/        later: report source
submission/    later: only the three files we hand in
```

Create a folder only when its work starts.

## Status

- [x] Paper read and summarized (`notes/paper_synthesis.md`)
- [x] Retrospective and follow-up work read (`notes/impact_and_outlook.md`, `notes/bibliography.md`)
- [x] Worked example (`notes/worked_example.md`)
- [ ] Storyline agreed by the group (draft in `presentation/storyline.md`)
- [ ] Experiment (simple version)
- [x] Slides, first version without the experiment (LaTeX, under review)
- [ ] Slides completed with the experiment results, exported to PDF
- [ ] Report, exported to PDF
- [ ] Speaker scripts and timed rehearsal
- [ ] Recording, exported to MP4
- [ ] Final checks (report ≤ 5 pages, video 18–20 min, all four voices) and submission

## Rules for anyone working here, human or AI

- **Simplicity first.** Nothing goes into the project that the group cannot fully explain. Choose the smallest design that meets the requirement, and agree on scope before building.
- Never invent data, results, citations or quotes. Check numbers against the primary source, and mark interpretation as interpretation.
- For plan-space numbers, use only the corrected 2018 values (see `notes/paper_synthesis.md`).
- The experiment illustrates the paper. It does not replicate it. Report results honestly, including unexpected ones.
- Write plain, natural academic English with short sentences.
- **Visuals are a top priority.** Every slide follows `presentation/visuals.md`: one visual system, our own diagrams, no figure values read by eye.
- Slides and report must agree on every number, figure and reference.