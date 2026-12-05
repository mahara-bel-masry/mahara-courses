#!/bin/bash
# Lab driver for DE 2.4. Run from this folder: bash lab.sh (needs Python 3.13, no packages).
cd "$(dirname "$0")"
export PYTHONPATH=script
export PY313=${PY313:-$(command -v python3.13)}
PY313DIR=$(dirname "$(dirname "$PY313")")
export PATH="$PY313DIR/bin:$PATH"
mkdir -p run data
rm -f run/*.out data/rows.txt
norm() { sed -e "s#$PWD#~/de24#g" -e "s#$PY313DIR#~/py313#g"; }
step() { n=$1; shift; { $PY313 script/common_line.py; for c in "$@"; do echo "\$ $c"; bash -c "$c" 2>&1; echo "[exit $?]"; done; } | norm > run/$n.out; }
step 01-make-sample 'python3.13 script/make_sample.py' 'cat -A data/rows.txt'
step 02-conditions 'python3.13 script/conditions.py'
step 03-loops 'python3.13 script/loops.py'
step 04-clean-rows 'python3.13 script/clean_rows.py'
step 05-branch-order 'python3.13 script/branch_order.py'
step 06-comparisons 'python3.13 script/comparisons.py'
step 07-truthiness 'python3.13 script/truthiness.py'
step 08-empty-vs-none 'python3.13 script/empty_vs_none.py'
step 09-not-a-number 'python3.13 script/not_a_number.py'
step 10-mutate-while-loop 'python3.13 script/mutate_while_loop.py'
step 11-gate-field-count 'python3.13 script/gate_field_count.py'
step 12-scale 'python3.13 script/scale.py'
step 13-script-listing 'cat -n script/clean_rows.py'
step 14-clean-rows-report 'python3.13 script/clean_rows_report.py'
step 15-output-files 'cat -A data/clean.txt' 'cat -A data/rejected.txt'
