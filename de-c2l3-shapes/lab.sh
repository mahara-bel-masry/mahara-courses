#!/bin/bash
# Lab driver for DE 2.3. Run from this folder: bash lab.sh (needs a Python 3.13 interpreter, no packages).
# Writes run/NN-*.out. Machine paths are replaced by placeholders; nothing else is edited.
cd "$(dirname "$0")"
export PYTHONPATH=script
export PY313=${PY313:-$(command -v python3.13)}
PY313DIR=$(dirname "$(dirname "$PY313")")
export PATH="$PY313DIR/bin:$PATH"
mkdir -p run data
rm -f run/*.out data/rows.txt
norm() { sed -e "s#$PWD#~/de23#g" -e "s#$PY313DIR#~/py313#g"; }
step() { n=$1; shift; { $PY313 script/common_line.py; for c in "$@"; do echo "\$ $c"; bash -c "$c" 2>&1; echo "[exit $?]"; done; } | norm > run/$n.out; }
step 01-make-sample 'python3.13 script/make_sample.py' 'cat -A data/rows.txt'
step 02-list-basics 'python3.13 script/list_basics.py'
step 03-aliasing 'python3.13 script/aliasing.py'
step 04-remove-loop 'python3.13 script/remove_loop.py'
step 05-tuples 'python3.13 script/tuples_demo.py'
step 06-dict-build 'python3.13 script/dict_build.py'
step 07-dict-missing 'python3.13 script/dict_missing.py'
step 08-dict-traps 'python3.13 script/dict_traps.py'
step 09-dict-key-type 'python3.13 script/dict_key_type.py'
step 10-dict-iter 'python3.13 script/dict_iter.py'
step 11-set-basics 'python3.13 script/set_basics.py'
step 12-set-case 'python3.13 script/set_case.py'
step 13-membership 'python3.13 script/membership.py'
step 14-sizes 'python3.13 script/sizes.py'
step 15-choose-shape 'python3.13 script/choose_shape.py'
step 16-exercises 'bash script/exercise_solutions.sh'
