"""Part B: one real query, JOB 6a (5 tables), on the IMDb data in DuckDB.

The query runs with DuckDB's own join order, then with every left-deep join
order that never joins two tables without a join condition between them
(no cross products). There are 18 such orders. DuckDB still picks which
side of each join builds the hash table. Every plan runs twice: with DuckDB's
run-time join filters on (its default) and off.

Builds data/job.duckdb from load_job.sql the first time (downloads about 820 MB).
Writes results/job6a.csv, results/job6a_estimates.csv and results/plans/.
"""
import csv
import itertools
import pathlib

import duckdb

from measure import executed_plan, joins, runtime_ms

ALIAS = {"cast_info": "ci", "keyword": "k", "movie_keyword": "mk", "name": "n", "title": "t"}
SELECT = ("SELECT MIN(k.keyword) AS movie_keyword, MIN(n.name) AS actor_name, "
          "MIN(t.title) AS marvel_movie")
FILTERS = ("WHERE k.keyword = 'marvel-cinematic-universe' AND n.name LIKE '%Downey%Robert%' "
           "AND t.production_year > 2010")
TABLE_FILTERS = {"k": "k.keyword = 'marvel-cinematic-universe'",
                 "n": "n.name LIKE '%Downey%Robert%'",
                 "t": "t.production_year > 2010"}
# The five join conditions of the query.
JOIN_CONDITIONS = {("k", "mk"): "k.id = mk.keyword_id",
                   ("t", "mk"): "t.id = mk.movie_id",
                   ("t", "ci"): "t.id = ci.movie_id",
                   ("ci", "mk"): "ci.movie_id = mk.movie_id",
                   ("n", "ci"): "n.id = ci.person_id"}
ANSWER = [("marvel-cinematic-universe", "Downey Jr., Robert", "Iron Man 3")]


def conditions_between(new, before):
    """The join conditions between table new and the tables in before."""
    return [c for (a, b), c in JOIN_CONDITIONS.items()
            if (a == new and b in before) or (b == new and a in before)]


def left_deep_orders():
    """All orders that add one table at a time, always with a join condition.

    The first two tables are kept in name order: (k, mk) and (mk, k) give the
    same plan, since DuckDB chooses the build side of each join itself.
    """
    for order in itertools.permutations(sorted(ALIAS.values())):
        if order[0] > order[1]:
            continue
        if all(conditions_between(order[i], order[:i]) for i in range(1, 5)):
            yield order


def forced_sql(order):
    """The query with explicit JOINs in this order: (((a JOIN b) JOIN c) JOIN d) JOIN e."""
    name = {short: table for table, short in ALIAS.items()}
    sql = f"{name[order[0]]} {order[0]}"
    for i in range(1, 5):
        on = " AND ".join(conditions_between(order[i], order[:i]))
        sql = f"({sql} JOIN {name[order[i]]} {order[i]} ON {on})"
    return f"{SELECT} FROM {sql} {FILTERS}"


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


def order_of(found):
    """The left-deep order of an executed plan, e.g. 'k mk t ci n', or 'bushy'."""
    sets = sorted((tables for tables, _, _ in found), key=len)
    if [len(s) for s in sets] != [2, 3, 4, 5]:
        return "bushy"
    order = sorted(sets[0])
    for smaller, larger in zip(sets, sets[1:]):
        if not smaller < larger:
            return "bushy"
        order += list(larger - smaller)
    return " ".join(order)


def main():
    pathlib.Path("results/plans").mkdir(parents=True, exist_ok=True)
    if not pathlib.Path("data/job.duckdb").exists():
        pathlib.Path("data").mkdir(exist_ok=True)
        duckdb.connect("data/job.duckdb").execute(open("load_job.sql").read()).close()
    con = duckdb.connect("data/job.duckdb", read_only=True)
    con.execute("SET threads = 1")
    plans = {"DuckDB": open("job_6a.sql").read()}
    for order in left_deep_orders():
        plans[" ".join(order)] = forced_sql(order)
    print(len(plans) - 1, "left-deep orders")

    rows, estimates = [], []
    for filters in ["on", "off"]:
        for plan, sql in plans.items():
            disabled = []
            if plan != "DuckDB":
                disabled.append("join_order")
            if filters == "off":
                disabled.append("join_filter_pushdown")
            con.execute(f"SET disabled_optimizers = '{','.join(disabled)}'")

            assert con.execute(sql).fetchall() == ANSWER  # same answer for every plan
            median, fastest, slowest = runtime_ms(con, sql)
            path = f"results/plans/job6a_{plan.replace(' ', '_')}_filters_{filters}.json"
            _, found = joins(executed_plan(con, sql, path), ALIAS)
            rows.append({
                "plan": plan,
                "order": order_of(found),
                "runtime_filters": filters,
                "true_join_rows": sum(true_rows(con, t) for t, _, _ in found),
                "executed_join_rows": sum(actual for _, _, actual in found),
                "median_ms": round(median, 1),
                "min_ms": round(fastest, 1),
                "max_ms": round(slowest, 1),
            })
            print(rows[-1])
            # Join ordering computes the estimates, so they exist only for DuckDB's own plan.
            if plan == "DuckDB" and filters == "on":
                for tables, estimate, actual in sorted(found, key=lambda j: len(j[0])):
                    true = true_rows(con, tables)
                    estimates.append({"join": " ⋈ ".join(sorted(tables)), "estimated_rows": estimate,
                                      "true_rows": true, "executed_rows": actual,
                                      "q_error": round(max(estimate / true, true / estimate), 1)})
    for path, table in [("results/job6a.csv", rows), ("results/job6a_estimates.csv", estimates)]:
        with open(path, "w", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=table[0].keys())
            writer.writeheader()
            writer.writerows(table)
    for e in estimates:
        print(e)
    for filters in ["on", "off"]:
        forced = [r["median_ms"] for r in rows if r["plan"] != "DuckDB" and r["runtime_filters"] == filters]
        print(f"run-time filters {filters}: slowest / fastest order =", round(max(forced) / min(forced), 1))


if __name__ == "__main__":
    main()
