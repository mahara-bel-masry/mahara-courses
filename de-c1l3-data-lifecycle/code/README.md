# Lesson 1.3: The data lifecycle, collect, store, process, serve (invented Nile Basket orders, two sources)
Run every command from this folder, in this order. Python 3.13 (we ran 3.13.18, SQLite 3.53.1, Linux; only the standard library is used).
1. python script/collect.py        -> run/landing/ (two files + manifest.json)
2. python script/store.py          -> run/lifecycle.db (raw_csv 41 rows, raw_json 10 rows)
3. python script/process.py        -> tables lines (42 rows) and rejects (11 rows)
4. python script/serve.py          -> run/served_products.csv and .json
5. checks: verify_landing.py, lifecycle_counts.py, rerun.py
6. labs and demos, after step 3: json_pitfalls.py, sources_by_product.py, rerun_naive.py, drift_demo.py, lab_schema_check.py, lab_upsert.py, lab_reports.py, lab_text_vs_int.py, lab_fix_loop.py
Set PYTHONPATH=script. data/orders_raw.csv is the file from lesson 1.1; data/orders_app.jsonl is an invented app export (10 lines, some deliberately bad).
Every .out file in run/ is the raw output of the real run; the first line is the Python and SQLite versions. A fresh copy of data/ and script/ was rerun and all 16 .out files matched byte for byte. run/json_pitfalls_py310.out is the same json_pitfalls.py on Python 3.10.12 (SQLite 3.37.2): same numbers, only two error messages differ (NaN with allow_nan=False, and the trailing comma).
Note: code lines are wrapped to at most 115 columns for the video panel. verify_landing.py appends one line to a landing copy and restores it; rerun.py reruns stages one to three. Both are safe in this folder.
Source read for the json section: docs.python.org/3.13/library/json.html.
