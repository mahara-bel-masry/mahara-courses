#!/bin/bash
# Lab driver for DE 2.5. Run from this folder: bash lab.sh (needs Python 3.13, no packages).
cd "$(dirname "$0")"
export PY313=${PY313:-$(command -v python3.13)}
PY313DIR=$(dirname "$(dirname "$PY313")")
export PATH="$PY313DIR/bin:$PATH"
mkdir -p run data
rm -f run/*.out data/rows.txt
rm -rf script/__pycache__ script/step2/__pycache__ script/step2/shadow/__pycache__ script/step2/nested/__pycache__
norm() { sed -e "s#$PWD#~/de25#g" -e "s#$PY313DIR#~/py313#g"; }
step() { n=$1; shift; { $PY313 script/common_line.py; for c in "$@"; do echo "\$ $c"; bash -c "$c" 2>&1; echo "[exit $?]"; done; } | norm > run/$n.out; }
step 01-make-sample 'python3.13 script/make_sample.py' 'cat -A data/rows.txt'
step 02-define-call 'python3.13 script/f01_define.py'
step 03-params 'python3.13 script/f02_params.py'
step 04-return 'python3.13 script/f03_return.py'
step 05-multi-return 'python3.13 script/f04_multi_return.py'
step 06-defaults 'python3.13 script/f05_defaults.py' 'python3.13 -c "def bad(price=100, rate): pass"'
step 07-scope 'python3.13 script/f06_scope.py'
step 08-docstring 'python3.13 script/f07_docstring.py'
step 09-parse-row 'python3.13 script/f08_parse_row.py'
step 10-clean-rows-fn 'python3.13 script/f09_clean_rows_fn.py'
step 11-summarize 'python3.13 script/f10_summarize.py'
step 12-missing-return 'python3.13 script/f11_missing_return.py'
step 13-mutable-default 'python3.13 script/f12_mutable_default.py'
step 14-script-listing 'cat -n script/clean_orders.py'
step 15-run-functions 'python3.13 script/clean_orders.py'
step 16-modules 'cat -n script/step2/cleaning.py' 'cat -n script/step2/clean_orders.py' 'python3.13 script/step2/clean_orders.py' 'cat -n script/step2/import_test.py' 'python3.13 script/step2/import_test.py' 'python3.13 script/step2/module_info.py' 'ls script/step2/__pycache__'
step 17-name-trap 'cat -n script/step2/shadow/random.py' 'python3.13 script/step2/shadow/use_random.py' 'cat -n script/step2/shadow/pick_one.py' 'python3.13 script/step2/shadow/use_pick.py'
step 18-import-styles 'cat -n script/step2/import_style.py' 'python3.13 script/step2/import_style.py'
step 19-path-trap 'cat -n script/step2/nested/run_from_here.py' 'python3.13 script/step2/nested/run_from_here.py' 'PYTHONPATH=script/step2 python3.13 script/step2/nested/run_from_here.py'
step 20-test-one 'cat -n script/step2/test_one_function.py' 'python3.13 script/step2/test_one_function.py'
rm -rf script/__pycache__ script/step2/__pycache__ script/step2/shadow/__pycache__ script/step2/nested/__pycache__
