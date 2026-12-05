# Lesson 2.2: Values, types and text

Data Engineering, Course 2 (Python for the Data Engineer), Lesson 2. We look at int, float, str, bool and None, convert text to numbers, meet ValueError and TypeError, see float rounding, index and slice strings, then clean an invented messy orders file with split, strip, replace, join, title and f-strings. Demo data is invented (`make_sample.py` writes 8 order lines, some with deliberate defects).

## Versions
Python 3.13.18 and SQLite 3.53.1 (first line of every `run/*.out`). The same scripts were also run on Python 3.10.22: all outputs identical except line 1. Only the standard library is used.

## Folders
- `script/`: `common.py` (version line), `common_line.py` (the `$ python3.13 ...` line that `lab.sh` prints before each command), `make_sample.py`, `types_tour.py`, `conversions.py`, `numbers_demo.py`, `text_basics.py`, `field_types.py`, `empties.py`, `clean_line.py`, `parse_orders.py`, `fstring_demo.py`, `exercise_solutions.sh`.
- `data/`: `raw_lines.txt` (made by `make_sample.py`) and `ex3.txt` (made by the exercise solutions).
- `run/`: raw output of each step, 11 files.
- `docs/`: the Python floating-point tutorial page cited in the lesson, saved as text on the date it was opened (5 Dec 2026).
- `lab.sh`: runs every step and writes `run/*.out`.

## How to run
From inside this folder. We ran it on Python 3.13.18 and on 3.10.22 with identical output except line 1. Set `PY313` to the full path of the interpreter you want, or put it first on your PATH as `python3.13`:

    bash lab.sh

Every command is printed with a `$` in the `.out` files. Machine paths are replaced by `~/py313` and `~/de22`. Nothing else is edited.

## Checks we ran
- `lab.sh` run twice in the same folder and once in a clean copy: all 11 `.out` files identical.
- Run on Python 3.10.22: all 11 `.out` files identical except line 1.
- No `.out` line is longer than 115 columns, and none holds a machine path.
- Not run: Windows, macOS, Arabic text in the string tools, decimal-comma numbers, the `csv` module, files larger than 8 lines.

## Limits (please read)
- All names, cities, quantities and prices are invented.
- The floating-point page is the Python 3.15.2 documentation; the lab ran on 3.13.18 and 3.10.22. The lesson says so.
- `round` behaviour is shown only by the two cases in the log, not from its documentation.
