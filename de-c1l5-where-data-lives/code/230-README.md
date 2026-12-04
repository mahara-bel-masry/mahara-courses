# Lesson 1.5: where data lives: relational tables, CSV, JSON, Parquet, and a local lake folder (invented Nile Basket orders)
Run every command from this folder, in this order. We ran Python 3.13.18, SQLite 3.53.1, DuckDB 1.5.6, Linux. Install DuckDB with: pip install duckdb==1.5.6. Set PYTHONPATH=script. pyarrow is not used.
1. python script/make_data.py        -> run/files/ (200000 invented orders in csv, jsonl, sqlite, duckdb, 3 parquet files)
2. python script/sizes.py           -> sizes in bytes and the ratio to the csv; rows and revenue 63500000.0 in every form
3. python script/small_sizes.py     -> the 41-row file in csv, jsonl, parquet
4. python script/parquet_inspect.py -> schema, row groups, column chunk sizes, min and max per row group (writes run/files/orders_groups.parquet)
5. python script/types_roundtrip.py -> types per format
6. python script/pushdown_explain.py (needs step 4) -> EXPLAIN plans and the row group check. Nothing is timed.
7. python script/relational.py, json_nested.py, lake_layout.py, append_demo.py, nulls_quotes.py
8. python script/rerun_sizes.py (last) -> rebuilds the files and compares every size
Every .out file in run/ is the raw output of the real run; the first two lines are the Python, SQLite and DuckDB versions (relational.out also prints them). A fresh copy of script/ and data/ was rerun on Python 3.13.18 in the order above and all 12 .out files matched byte for byte. The same 12 scripts on Python 3.10.12 (SQLite 3.37.2, DuckDB 1.5.6) matched on every line except the first (the version line).
data/orders_raw.csv is the 41-row file from lessons 1.1 to 1.4 (invented). make_data.py builds the 200000-row data from arithmetic patterns, so it compresses far better than real data would: only this file was measured. Code lines are wrapped to at most 115 columns for the video panel. run/files, run/lake, run/app, run/small and the sqlite and duckdb files are rebuilt by the scripts, so they are not in the zip.
Nothing here measures speed, memory or cost. Cloud services, PostgreSQL and MySQL were not run. Sources read: https://parquet.apache.org/docs/file-format/, https://duckdb.org/docs/1.5/data/parquet/overview and https://duckdb.org/docs/1.5/data/partitioning/partitioned_writes (copies in docs/).
