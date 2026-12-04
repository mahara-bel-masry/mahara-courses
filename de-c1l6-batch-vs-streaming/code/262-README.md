# Lesson 1.6: batch vs streaming, a small local simulation (invented Nile Basket order events)
Run every command from this folder, in this order. We ran Python 3.13.18, SQLite 3.53.1, Linux. No other package is needed. DuckDB is not used in this lesson. Set PYTHONPATH=script.
1. python script/make_events.py     -> run/events.jsonl (3000 invented events, 30 late)
2. python script/batch_report.py    -> 6 windows of 600 simulated seconds, total 952500
3. python script/stream_sim.py      -> windows closed with 30 s of patience, 4 dropped events, total 951900
4. python script/patience_sweep.py  -> patience 0, 30, 120, 220, 330
5. python script/micro_batch.py     -> 30 batches of 100 events
6. python script/restart_demo.py    -> restart from the beginning vs from a saved position
7. python script/delay_profile.py, arrival_windows.py, patience_detail.py
Every .out file in run/ is the raw output of the real run; the first line is the Python and SQLite versions. A fresh copy of script/, data/ and docs/ was rerun on Python 3.13.18 in the order above and all 9 .out files matched byte for byte. The same 9 scripts on Python 3.10.12 (SQLite 3.37.2) matched on every line except the first (the version line).
All events are invented by arithmetic in make_events.py. Every time in this lesson is a simulated second computed from the event numbers, not time measured on a machine. Nothing here measures speed, memory or cost. Code lines are wrapped to at most 115 columns for the video panel. run/events.jsonl is rebuilt by step 1, so it is not in the zip.
Kafka was not installed or run. It is explained only, from the intro page copied to docs/kafka-intro.txt (source: https://kafka.apache.org/intro/).
