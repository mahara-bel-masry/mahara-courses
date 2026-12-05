#!/bin/bash
# Solutions of the three lesson exercises. Run from the lesson folder by lab.sh.
PY313=${PY313:-python3.13}
echo "--- exercise 1: a venv named .venv-ex, then show it is isolated"
$PY313 -m venv .venv-ex
.venv-ex/bin/python script/env_probe.py
echo "--- exercise 2: install a pinned older version, then upgrade it"
.venv-ex/bin/python -m pip install -q humanize==4.15.0
.venv-ex/bin/python -m pip freeze
.venv-ex/bin/python -m pip install -q --upgrade humanize
.venv-ex/bin/python -m pip freeze
echo "--- exercise 3: the first script on a second file"
cat > data/ex3.csv <<CSV
order_id,item,qty,price
1,PEN,3,8
2,NOTE,2,25
CSV
.venv-ex/bin/python script/first_script.py data/ex3.csv
