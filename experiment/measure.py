"""Helpers shared by run_example.py and run_job.py.

runtime_ms: time a query.
executed_plan: run a query once with DuckDB's profiler and return the plan it executed.
joins: list the joins of that plan, with their estimated and actual output rows.
"""
import json
import statistics
import time

WARMUP = 1   # untimed runs first, so that the data is in memory
RUNS = 10    # timed runs; we report their median, min and max


def runtime_ms(con, sql, runs=RUNS):
    """Median, min and max runtime of sql, in milliseconds."""
    for _ in range(WARMUP):
        con.execute(sql).fetchall()
    times = []
    for _ in range(runs):
        start = time.perf_counter()
        con.execute(sql).fetchall()
        times.append((time.perf_counter() - start) * 1000)
    return statistics.median(times), min(times), max(times)


def executed_plan(con, sql, path):
    """Run sql once with profiling on. Save the profile (JSON) to path and return its root."""
    con.execute("PRAGMA enable_profiling = 'json'")
    con.execute(f"PRAGMA profiling_output = '{path}'")
    con.execute(sql).fetchall()
    con.execute("PRAGMA disable_profiling")
    with open(path) as f:
        return json.load(f)["operator"][0]


def joins(node, alias):
    """Walk the executed plan below node.

    Returns the set of tables below node, and one entry per join:
    (the tables it joins, DuckDB's estimated output rows, actual output rows).
    alias maps a table name to the short name we use, e.g. 'movie_keyword' -> 'mk'.
    """
    if node["type"] == "TABLE_SCAN":
        table = node["extra_info"]["Table"].split(".")[-1].strip('"')  # 'job.main."name"' -> 'name'
        return frozenset([alias[table]]), []
    tables, found = frozenset(), []
    for child in node.get("children", []):
        child_tables, child_joins = joins(child, alias)
        tables |= child_tables
        found += child_joins
    if node["type"].endswith("JOIN"):
        estimate = int(node["extra_info"]["Estimated Cardinality"])
        found.append((tables, estimate, node["intermediate_rows"]))
    return tables, found
