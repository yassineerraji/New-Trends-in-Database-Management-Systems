# Worked example

Our own example, a simpler variant of the paper's "actors born in Paris are likely to play in French movies" (Sec. 4.4). The data are constructed by us, so every number below is exact. Feeds slides 2, 4 and 6–10, and the report's section 2.

## The question

*How many French movies by directors born in Paris are tagged 'murder'?*

```sql
SELECT count(*)
FROM director d, movie m, movie_keyword mk, keyword k
WHERE d.id = m.director_id
  AND m.id = mk.movie_id
  AND mk.keyword_id = k.id
  AND d.birth_city = 'Paris'
  AND m.country = 'France'
  AND k.keyword = 'murder';
-- answer: 2
```

## The data

| Table | Rows | How the values are spread |
|---|---:|---|
| `director` | 100 | 50 birth cities, 2 directors each. Paris: 2 directors |
| `movie` | 1,000 | 20 countries, 50 movies each. Each director directs 10 movies |
| `movie_keyword` | 50,000 | 50 keywords per movie. Each keyword is on exactly 100 movies |
| `keyword` | 500 | one row per keyword. 'murder' is on 100 movies (10%) |

**The one correlation:** all 20 movies by the two Paris-born directors are French (the other 30 French movies have other directors).
Everything else is independent: 'murder' is on 10% of the movies in every country and for every director (5 of the 50 French movies, 2 of the 20 Paris-directed ones).

## How the optimizer estimates (textbook rules, paper Sec. 2.3)

- Filter `column = value`: rows / number of distinct values (uniformity).
- Join on `x = y`: |A| · |B| / max(distinct x, distinct y) (independence, inclusion).
- Cost of a plan: total rows produced by its joins. A deliberately simple model, in the spirit of the paper's C_mm (Sec. 5.4), which also just counts tuples.

## Estimates vs. truth

Single tables are estimated perfectly: 2 Paris-born directors (100 / 50), 50 French movies (1,000 / 20), 1 'murder' keyword. As in the paper, the trouble starts at the joins.

**The key join (area model, slide 4).** Paris-born directors made 2% of the movies (20 of 1,000), and 5% of the movies are French. Independence predicts 2% × 5% = 0.1% of the movies, i.e. **1 movie** (formula: 2 · 50 / 100 = 1). In truth, all 2% are French: **20 movies**. The estimate is 20× too low, because independence assumes only 5% of the Paris-directed movies are French when in fact 100% are.

| Intermediate result | Estimated rows | True rows | q-error |
|---|---:|---:|---:|
| director ⋈ movie | 1 | 20 | 20 |
| director ⋈ movie ⋈ movie_keyword | 50 | 1,000 | 20 |
| all four tables (the answer) | 0.1 | 2 | 20 |
| movie ⋈ movie_keyword | 2,500 | 2,500 | 1 |
| movie_keyword ⋈ keyword | 100 | 100 | 1 |
| movie ⋈ movie_keyword ⋈ keyword | 5 | 5 | 1 |

Every result that contains the Paris–France join is 20× too low. All others are exact.

## The optimizer's choice

The query is a chain director – movie – movie_keyword – keyword, so there are 5 join trees without cross products:

| Join tree | Estimated cost | True cost |
|---|---:|---:|
| T1 `d ⋈ (m ⋈ (mk ⋈ k))` | 105.1 | **107** (truly best) |
| T2 `d ⋈ ((m ⋈ mk) ⋈ k)` | 2,505.1 | 2,507 |
| T3 `(d ⋈ m) ⋈ (mk ⋈ k)` | 101.1 | 122 |
| T4 `((d ⋈ m) ⋈ mk) ⋈ k` | **51.1** (chosen) | 1,022 |
| T5 `(d ⋈ (m ⋈ mk)) ⋈ k` | 2,550.1 | 3,502 |

- **Chosen from estimates, T4:** join the Paris-born directors with the French movies first. The optimizer expects 1 movie, so fetching its 50 keywords looks cheap. In reality there are 20 movies, and 1,000 keyword rows.
- **Best given true sizes, T1:** start from the rare keyword. 100 'murder' rows, 5 of them in French movies, 2 of those by Paris-born directors.
- **Same answer, 1,022 vs. 107 rows: about 9.6× more work.** With the true sizes, the same procedure would pick T1. This comparison (plan chosen with estimates vs. plan chosen with true sizes) is the paper's method in miniature.

## Takeaways

1. Statistics on single tables are perfect here. The error appears only when the two correlated filters meet in a join.
2. The error then carries into every larger result built on that join.
3. The optimizer reasons correctly from wrong inputs: the bad plan comes from the estimate, not from the algorithm.

**Simplifications, stated on the slides:** all Paris-directed movies are French (real data would say "mostly"), and values are perfectly uniform, so that the correlation is the only source of error. With a single correlation, the error stays at 20×. Real queries combine several correlations, whose errors multiply: that is why the paper's errors grow with the number of joins (slide 13).

The experiment rebuilds these tables at a larger scale in DuckDB.
