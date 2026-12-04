# Lesson 1.4: ETL vs ELT, the same cleaning done both ways in DuckDB (invented Nile Basket orders)
Run every command from this folder, in this order. We ran Python 3.13.18, SQLite 3.53.1, DuckDB 1.5.6, Linux. Install DuckDB with: pip install duckdb==1.5.6. Set PYTHONPATH=script.
1. python script/infer_default.py  -> what read_csv decides alone, and all_varchar
2. python script/etl.py            -> run/etl.duckdb (orders 36, rejects 5)
3. python script/elt.py            -> run/elt.duckdb (raw, typed, checked, verdict, orders 36, rejects 5)
4. python script/compare.py        -> EXCEPT both ways: 0 and 0
5. after step 3: new_question.py, layers_trace.py, reasons_count.py, rerun.py, new_rule.py, etl_keep_raw.py, lab_unknown_product.py
6. python script/break_demo.py, then ignore_errors_demo.py and careful_etl_late.py (they read run/late_bad.csv, an invented file made by break_demo.py)
Every .out file in run/ is the raw output of the real run; the first two lines are the Python, SQLite and DuckDB versions. A fresh copy of script/ and data/ was rerun on Python 3.13.18 and all 14 .out files matched byte for byte. The same 14 scripts on Python 3.10.12 (SQLite 3.37.2, DuckDB 1.5.6) matched on every line except the first (the version line).
data/orders_raw.csv is the file from lessons 1.1 and 1.3 (41 rows, invented). new_rule.py and etl_keep_raw.py hide the csv for a moment and restore it. Code lines are wrapped to at most 115 columns for the video panel. The .duckdb files are rebuilt by the scripts, so they are not in the zip.
Nothing here measures speed, memory or cost. Sources read: https://duckdb.org/docs/1.5/data/csv/overview and https://duckdb.org/docs/1.5/sql/expressions/cast (copies in docs/).
