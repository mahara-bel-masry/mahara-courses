# Lesson 1.8: Lab, the data-flow map of a made-up online store

Data Engineering, Course 1, Lesson 8 (lab). We draw the data-flow map of an invented shop (3 source files, 3 raw tables, 2 clean tables, 3 served tables, 1 reader), run the three stages on real code (load raw, clean, serve), count rows on every edge of the map, follow single orders, run the pipeline twice, and break it three ways. All data is invented by `make_sources.py`; the defects in it are planted on a fixed pattern. Nothing here is real shop data.

## Versions
Python 3.13.18 and SQLite 3.53.1. The first line of every `run/*.out` prints them. DuckDB is not used in this lesson. No external documentation is cited in the narration, so there is no `docs/` folder.

## Folders
- `script/`: 21 scripts, plus `common.py` (version line), `pipe.py` (the real code of the three stages) and `flowdef.py` (the map as data).
- `data/`: the three invented source files (`products.csv`, `web_orders.csv`, `payments.jsonl`), written by `make_sources.py`.
- `run/`: the raw output of every script. `run/flow.mmd` is the map in Mermaid text (we did not render a picture of it). `run/shop.db` is built by `load_raw.py`, `clean.py` and `serve.py` and is not included in the zip.

## How to run
From inside this folder, in this order. The first four must come first and in this order (they build `run/shop.db`); the rest can run in any order:

    PYTHONPATH=script python3 script/make_sources.py > run/make_sources.out
    PYTHONPATH=script python3 script/load_raw.py > run/load_raw.out
    PYTHONPATH=script python3 script/clean.py > run/clean.out
    PYTHONPATH=script python3 script/serve.py > run/serve.out
    for s in flow_map reconcile trace_order unpaid_gap rule_order rerun break_it fix_it types_check reload_twice by_day customers lineage price_change split_payment add_refunds reject_report; do PYTHONPATH=script python3 script/$s.py > run/$s.out; done

## Checks we ran
- The 20 original scripts: a clean copy of the zip, run in the order above on Python 3.13.18, gave every `.out` identical byte for byte to the one in `run/`, and `run/flow.mmd` identical.
- `fix_it.out` (the 21st script): its body comes from a real run on Python 3.10.12, and its line 1 was set by hand to the lesson standard (`python 3.13.18 | sqlite 3.53.1`). It was not run on 3.13.18.
- The same run on Python 3.10.12: every `.out` is identical except line 1 (the version line).
- No line in any `.out` is longer than 115 columns.

## Limits (please read)
- The shop, its orders, payments, refunds and prices are invented. The numbers say nothing about real shops.
- Every defect is planted by `make_sources.py`. The counts of rejected rows differ from the planted counts because of rule order (`rule_order.out`) and overlaps (`unpaid_gap.out`).
- `price_change.py`, `split_payment.py` and `add_refunds.py` run on a copy of the data (made inside `run/copy`, deleted at the end) with changes we made by hand; they show how the code reacts, not how a real shop behaves.
- `load_raw` checks the orders header before it drops the old raw tables, so a header stop keeps the earlier load (`break_it.out` prints the row count before and after the stop). `reconcile.py` is hand-written (it does not read `flowdef.py`) and covers 9 of the 14 arrows; the 2 raw_products arrows and the 3 read arrows are not covered.
- Not tried: incremental load, scheduling, Airflow, cloud, Docker, alerts, a picture of the map, a check that compares the map with the code, an order-time price column, a fix for split payments.
- The explanations of why (for example why days differ in revenue, what the XYZ product is) are marked in the narration as our reading, not as measured.
