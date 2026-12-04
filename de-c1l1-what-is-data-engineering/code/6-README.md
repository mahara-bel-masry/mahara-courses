# Lesson 1.1: one small pipeline (invented store "Nile Basket", all data generated)
Run every command from this folder. Python 3.13 (we ran 3.13.18, SQLite 3.53.1, Linux; Windows and Mac not tried). Only the standard library is used.
script/make_data.py        -> data/orders_raw.csv (41 rows, 5 planted problems)
script/pipeline.py         -> run/shop.db, run/rejected_rows.csv
script/steps/step_a_extract.py, step_b_transform.py
script/verify_pen.py, queries.py, review_rejects.py
script/mistakes_demo.py, bug_demo.py, money_demo.py, date_demo.py
script/pipeline_day_two.py -> data/orders_day_two.csv, run/shop_day_two.db
Labs: lab/ (starter.py, solution.py), lab_two/ (starter_two.py, solution_two.py), lab_three/ (starter_three.py, solution_three.py); outputs in each run/ folder.
run/diff.out: the command "diff run/pipeline_run1.out run/pipeline_run2.out", its empty output and exit code 0.
Every .out file is the raw output of the real run; the first line is the Python and SQLite versions.

Note (build 8): code lines are wrapped to about 100 columns inside brackets and comments for the video panel. Outputs in run/ were re-run after wrapping and are byte-identical to the earlier logs.
