#!/bin/bash
# Lab driver for DE 2.2. Run from this folder: bash lab.sh (needs a Python 3.13 interpreter, no packages).
# Writes run/NN-*.out. Machine paths are replaced by placeholders; nothing else is edited.
cd "$(dirname "$0")"
export PYTHONPATH=script
export PY313=${PY313:-$(command -v python3.13)}
PY313DIR=$(dirname "$(dirname "$PY313")")
export PATH="$PY313DIR/bin:$PATH"
rm -f run/*.out data/raw_lines.txt data/ex3.txt
norm() { sed -e "s#$PWD#~/de22#g" -e "s#$PY313DIR#~/py313#g"; }
step() { n=$1; shift; { $PY313 script/common_line.py; for c in "$@"; do echo "\$ $c"; bash -c "$c" 2>&1; echo "[exit $?]"; done; } | norm > run/$n.out; }
step 01-make-sample 'python3.13 script/make_sample.py' 'cat -A data/raw_lines.txt'
step 02-types-tour 'python3.13 script/types_tour.py'
step 03-conversions 'python3.13 script/conversions.py'
step 04-numbers 'python3.13 script/numbers_demo.py'
step 05-text-basics 'python3.13 script/text_basics.py'
step 06-field-types 'python3.13 script/field_types.py'
step 07-empties 'python3.13 script/empties.py'
step 08-clean-line 'python3.13 script/clean_line.py'
step 09-parse-orders 'python3.13 script/parse_orders.py data/raw_lines.txt'
step 10-fstrings 'python3.13 script/fstring_demo.py'
step 11-exercises 'bash script/exercise_solutions.sh'
