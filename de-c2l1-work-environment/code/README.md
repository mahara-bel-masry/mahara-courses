# Lesson 2.1: Set up the work environment

Data Engineering, Course 2 (Python for the Data Engineer), Lesson 1. We pick the interpreter, create a virtual environment with `venv` and with `uv`, install a package with `pip` and with `uv pip`, freeze the packages to `requirements.txt`, rebuild the environment from it, and run a first script from the command line. Demo data is invented (`make_sample.py` writes 8 order rows).

## Versions
Python 3.13.18 and SQLite 3.53.1 (first line of every `run/*.out`). pip 26.3 prints its version in the logs (06 and 11). humanize 4.17.0 is the demo package.

## Folders
- `script/`: `common.py` (version line), `make_sample.py`, `env_probe.py`, `first_script.py`, `check_import.py`, `rebuild.sh`, `exercise_solutions.sh`.
- `data/`: `orders_sample.csv` (made by `make_sample.py`) and `ex3.csv` (made by the exercise solutions).
- `run/`: raw output of each step, 12 files.
- `docs/`: the two pages cited in the lesson, saved as text on the date they were opened (4 Dec 2026).
- `requirements.txt`: written by `pip freeze` in step 6.
- `lab.sh`: runs every step and writes `run/*.out`.

## How to run
From inside this folder (needs uv and a Python 3.13 interpreter; set `PY313` to its full path, or put it first on your PATH as `python3.13`):

    bash lab.sh

Every command is printed with a `$` in the `.out` files. Machine paths are replaced by `~/py313` and `~/de21`, and uv timings by `N ms`. Nothing else is edited.

## Checks we ran
- `lab.sh` run twice, the second time in a clean copy (scripts, data and `lab.sh` only): all 12 `.out` files identical (`../DOUBLE-RUN-PROOF.txt`).
- Not run: Python 3.10 (this lesson's subject is picking the interpreter, so the logs name versions by design), Windows or macOS (the commands shown are Linux), conda, poetry, pipenv, Docker.
- No `.out` line is longer than 115 columns, and none holds a machine path.

## Limits (please read)
- The demo package, orders and totals are invented or arbitrary; they say nothing about real data.
- The pip install lines and package versions are what the package index returned on 4 Dec 2026. Run it later and you may get newer versions.
- The venv doc page we saved is the current "3" page of docs.python.org, which showed Python 3.15.2 on 4 Dec 2026, not 3.13.
- Moving a venv: `python` still ran, `pip` stopped (step 11). We did not test other moves or copies.
