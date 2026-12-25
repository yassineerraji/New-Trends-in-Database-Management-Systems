"""Part A: our worked example, 200 times larger, in DuckDB.

The query runs with DuckDB's own join order, then with each of the five join
trees T1-T5 of the worked example forced. Every plan runs twice: with DuckDB's
run-time join filters on (its default) and off.

Builds data/example.duckdb from example.sql the first time.
Writes results/example.csv, results/example_estimates.csv and results/plans/.
"""
import csv
import pathlib

import duckdb

from measure import executed_plan, joins, runtime_ms

ALIAS = {"director": "d", "movie": "m", "movie_keyword": "mk", "keyword": "k"}
FILTERS = "WHERE d.birth_city = 'Paris' AND m.country = 'France' AND k.keyword = 'murder'"

# DuckDB's own plan: the query as written on our slides.
# T1-T5: the parentheses fix the join tree. DuckDB keeps it when join ordering is off.
QUERIES = {
    "DuckDB": "SELECT count(*) FROM director d, movie m, movie_keyword mk, keyword k "
              "WHERE d.id = m.director_id AND m.id = mk.movie_id AND mk.keyword_id = k.id "
              "AND d.birth_city = 'Paris' AND m.country = 'France' AND k.keyword = 'murder'",
    "T1": "SELECT count(*) FROM director d JOIN (movie m JOIN (movie_keyword mk JOIN keyword k "
          "ON mk.keyword_id = k.id) ON m.id = mk.movie_id) ON d.id = m.director_id " + FILTERS,
    "T2": "SELECT count(*) FROM director d JOIN ((movie m JOIN movie_keyword mk "
          "ON m.id = mk.movie_id) JOIN keyword k ON mk.keyword_id = k.id) ON d.id = m.director_id " + FILTERS,
    "T3": "SELECT count(*) FROM (director d JOIN movie m ON d.id = m.director_id) JOIN "
          "(movie_keyword mk JOIN keyword k ON mk.keyword_id = k.id) ON m.id = mk.movie_id " + FILTERS,
    "T4": "SELECT count(*) FROM ((director d JOIN movie m ON d.id = m.director_id) JOIN "
          "movie_keyword mk ON m.id = mk.movie_id) JOIN keyword k ON mk.keyword_id = k.id " + FILTERS,
    "T5": "SELECT count(*) FROM (director d JOIN (movie m JOIN movie_keyword mk "
          "ON m.id = mk.movie_id) ON d.id = m.director_id) JOIN keyword k ON mk.keyword_id = k.id " + FILTERS,
}

# Each tree, given by the tables of its two lower joins (the top join has all four).
TREES = {
    "T1": [{"mk", "k"}, {"m", "mk", "k"}],
    "T2": [{"m", "mk"}, {"m", "mk", "k"}],
    "T3": [{"d", "m"}, {"mk", "k"}],
    "T4": [{"d", "m"}, {"d", "m", "mk"}],
    "T5": [{"m", "mk"}, {"d", "m", "mk"}],
}

JOIN_CONDITIONS = {("d", "m"): "d.id = m.director_id",
                   ("m", "mk"): "m.id = mk.movie_id",
                   ("mk", "k"): "mk.keyword_id = k.id"}
TABLE_FILTERS = {"d": "d.birth_city = 'Paris'", "m": "m.country = 'France'", "k": "k.keyword = 'murder'"}


def tree_of(found):
    """Name of the tree that DuckDB executed, from the tables of its joins."""
    lower = {tables for tables, _, _ in found if len(tables) < 4}
    for name, sets in TREES.items():
        if lower == {frozenset(s) for s in sets}:
            return name
    return "other"


def label(tables):
    """'d ⋈ m' for {'d', 'm'}, always in the order of the chain."""
    return " ⋈ ".join(t for t in ["d", "m", "mk", "k"] if t in tables)


true_sizes = {}


def true_rows(con, tables):
    """Exact number of rows of the join of these tables, with their filters."""
    if tables not in true_sizes:
        name = {short: table for table, short in ALIAS.items()}
        conditions = [c for pair, c in JOIN_CONDITIONS.items() if set(pair) <= tables]
        conditions += [f for t, f in TABLE_FILTERS.items() if t in tables]
        sql = (f"SELECT count(*) FROM {', '.join(name[t] + ' ' + t for t in sorted(tables))} "
               f"WHERE {' AND '.join(conditions)}")
        true_sizes[tables] = con.execute(sql).fetchone()[0]
    return true_sizes[tables]


def main():
    pathlib.Path("results/plans").mkdir(parents=True, exist_ok=True)
    if not pathlib.Path("data/example.duckdb").exists():
        pathlib.Path("data").mkdir(exist_ok=True)
        duckdb.connect("data/example.duckdb").execute(open("example.sql").read()).close()
    con = duckdb.connect("data/example.duckdb", read_only=True)
    con.execute("SET threads = 1")
    rows, estimates = [], []
    for plan, sql in QUERIES.items():
        for filters in ["on", "off"]:
            disabled = []
            if plan != "DuckDB":
                disabled.append("join_order")
            if filters == "off":
                disabled.append("join_filter_pushdown")
            con.execute(f"SET disabled_optimizers = '{','.join(disabled)}'")

            assert con.execute(sql).fetchone()[0] == 400  # same answer for every plan
            median, fastest, slowest = runtime_ms(con, sql)
            root = executed_plan(con, sql, f"results/plans/example_{plan}_filters_{filters}.json")
            _, found = joins(root, ALIAS)
            rows.append({
                "plan": plan,
                "tree": tree_of(found),
                "runtime_filters": filters,
                "true_join_rows": sum(true_rows(con, t) for t, _, _ in found),
                "executed_join_rows": sum(actual for _, _, actual in found),
                "median_ms": round(median, 2),
                "min_ms": round(fastest, 2),
                "max_ms": round(slowest, 2),
            })
            print(rows[-1])
            # Join ordering computes the estimates, so they exist only for DuckDB's own plan.
            if plan == "DuckDB" and filters == "on":
                for tables, estimate, actual in found:
                    true = true_rows(con, tables)
                    estimates.append({"join": label(tables), "estimated_rows": estimate,
                                      "true_rows": true, "executed_rows": actual,
                                      "q_error": round(max(estimate / true, true / estimate), 1)})

    for path, table in [("results/example.csv", rows), ("results/example_estimates.csv", estimates)]:
        with open(path, "w", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=table[0].keys())
            writer.writeheader()
            writer.writerows(table)
    for e in estimates:
        print(e)


if __name__ == "__main__":
    main()
