#!/bin/bash
# Lab driver for DE 2.1. Run from this folder: bash lab.sh (needs uv and a Python 3.13 interpreter).
# Writes run/NN-*.out. Machine paths are replaced by placeholders and uv timings by "N ms"; nothing else is edited.
cd "$(dirname "$0")"
export PYTHONPATH=script
export PY313=${PY313:-$(command -v python3.13)}
PY313DIR=$(dirname "$(dirname "$PY313")")
export PATH="$PY313DIR/bin:$PATH"
export HOME_SHORT=~
rm -rf .venv .venv-uv .venv-moved .venv-ex run/*.out
norm() { sed -e "s#$PWD#~/de21#g" -e "s#$PY313DIR#~/py313#g" -e "s# in [0-9.]*ms# in N ms#g"; }
step() { n=$1; shift; { $PY313 script/common_line.py; for c in "$@"; do echo "\$ $c"; bash -c "$c" 2>&1; echo "[exit $?]"; done; } | norm > run/$n.out; }
step 01-python-versions 'python3 -V' 'python3.13 -V'
step 02-make-sample 'python3.13 script/make_sample.py' 'cat data/orders_sample.csv'
step 03-create-venv 'python3.13 -m venv .venv' 'cat .venv/pyvenv.cfg' 'ls -a .venv' 'cat .venv/.gitignore' 'ls .venv/bin'
step 04-env-probe 'python3.13 script/env_probe.py' '.venv/bin/python script/env_probe.py' 'bash -c "source .venv/bin/activate && which python && python script/env_probe.py && deactivate"'
step 05-first-script '.venv/bin/python script/first_script.py' '.venv/bin/python script/first_script.py data/orders_sample.csv' '.venv/bin/python script/first_script.py data/missing.csv' '(cd data && ../.venv/bin/python ../script/first_script.py orders_sample.csv)'
step 06-pip-install '.venv/bin/python -m pip --version' '.venv/bin/python -m pip install humanize' '.venv/bin/python -m pip list' '.venv/bin/python -m pip freeze > requirements.txt; cat requirements.txt'
step 07-wrong-python 'python3 script/check_import.py' '.venv/bin/python script/check_import.py'
step 08-pip-errors '.venv/bin/python -m pip install humanise-not-a-package' '.venv/bin/python -m pip show humanize' '.venv/bin/python -m pip uninstall -y humanize' '.venv/bin/python script/check_import.py' '.venv/bin/python -m pip install -q -r requirements.txt && .venv/bin/python script/check_import.py'
step 09-uv 'uv venv .venv-uv --python 3.13' 'uv pip install --python .venv-uv/bin/python -r requirements.txt' 'uv pip list --python .venv-uv/bin/python' '.venv-uv/bin/python script/check_import.py'
step 10-rebuild 'bash script/rebuild.sh'
step 11-moved-venv 'mv .venv .venv-moved; ls .venv-moved/bin' '.venv-moved/bin/python -m pip --version' '.venv-moved/bin/pip --version' '.venv-moved/bin/python script/check_import.py'
step 12-exercises 'bash script/exercise_solutions.sh'
