# Lesson 1.2: Data Engineer vs Data Analyst vs Data Scientist (same invented orders file, three jobs)
Run every command from this folder, in this order. Python 3.13 (we ran 3.13.18, SQLite 3.53.1, Linux; only the standard library is used).
1. python script/engineer.py            -> run/clean.db (36 rows)
2. python script/careless_load.py       -> run/careless.db (40 rows, no checks)
3. python script/analyst.py run/clean.db ; python script/analyst.py run/careless.db
4. python script/scientist.py ; scientist_more.py ; scientist_daily.py ; scientist_peek.py
5. any order: engineer_profile.py, engineer_rules.py, checks.py, reconcile.py, saturday_check.py, analyst_more.py, analyst_weekly.py, analyst_trap.py, handoffs.py, ads_read.py, lab_solution.py, lab_three_solution.py
data/orders_raw.csv is the file from lesson 1.1. data/ads_table.md is the keyword table from the 53 data engineering job ads (method and caveats are in its first lines; counts are lower bounds).
Every .out file in run/ is the raw output of the real run; the first line is the Python and SQLite versions. A fresh copy of data/ and script/ was rerun and every .out file matched.
Sources read before the script: docs.python.org/3.13/library/statistics.html (linear_regression), sqlite.org/lang_datefunc.html (%W, %w), sqlite.org/windowfunctions.html (lag).

Note (build 1): code lines are wrapped to at most 115 columns (inside brackets, after commas) for the video panel. All 20 run/*.out files were re-run after wrapping and are byte-identical to the earlier logs.
