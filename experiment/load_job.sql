-- The five IMDb tables used by JOB query 6a.
-- Same source as DuckDB's own JOB benchmark (benchmark/imdb/init/load.sql
-- in the DuckDB repository): the IMDb data of the Join Order Benchmark,
-- as Parquet files.
CREATE OR REPLACE TABLE cast_info     AS SELECT * FROM read_parquet('https://blobs.duckdb.org/duckdb-data/job_cast_info.parquet');
CREATE OR REPLACE TABLE keyword       AS SELECT * FROM read_parquet('https://blobs.duckdb.org/duckdb-data/job_keyword.parquet');
CREATE OR REPLACE TABLE movie_keyword AS SELECT * FROM read_parquet('https://blobs.duckdb.org/duckdb-data/job_movie_keyword.parquet');
CREATE OR REPLACE TABLE name          AS SELECT * FROM read_parquet('https://blobs.duckdb.org/duckdb-data/job_name.parquet');
CREATE OR REPLACE TABLE title         AS SELECT * FROM read_parquet('https://blobs.duckdb.org/duckdb-data/job_title.parquet');
