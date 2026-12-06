#!/bin/bash
# Lab driver for DE 2.6. Run from this folder: bash lab.sh
# Needs Python 3.13. Steps 12-20 need internet once, for the venv.
cd "$(dirname "$0")"
export PY313=${PY313:-$(command -v python3.13)}
PY313DIR=$(dirname "$(dirname "$PY313")")
export PATH="$PY313DIR/bin:$PATH"
export PY="$PWD/.venv/bin/python"
mkdir -p run data
rm -f run/*.out
rm -rf .venv script/__pycache__
norm() { sed -e "s#$PWD#~/de26#g" -e "s#$PY313DIR#~/py313#g" -e "s#$PWD/.venv#~/de26/.venv#g"; }
step() { n=$1; shift; { $PY313 script/common_line.py; for c in "$@"; do echo "\$ $c"; bash -c "$c" 2>&1; echo "[exit $?]"; done; } | norm > run/$n.out; }
step 01-make-data 'python3.13 script/make_data.py'
step 02-csv-write-read 'python3.13 script/a01_write_read.py'
step 03-naive-split 'python3.13 script/a02_naive_split.py'
step 04-quoting 'python3.13 script/a03_quoting.py'
step 05-encoding 'python3.13 script/a04_encoding.py'
step 06-newline 'python3.13 script/a05_newline.py'
step 07-dictreader 'python3.13 script/a06_dictreader.py'
step 08-json 'python3.13 script/a07_json.py'
step 09-json-traps 'python3.13 script/a08_json_traps.py'
step 10-ndjson 'python3.13 script/a09_ndjson.py'
step 11-chunks 'python3.13 script/a11_chunks.py'
step 12-measure 'python3.13 script/a10_measure.py'
step 13-venv 'python3.13 -m venv .venv' '.venv/bin/pip install --quiet --disable-pip-version-check pandas openpyxl pyarrow' '.venv/bin/python script/versions.py'
step 14-read-csv '.venv/bin/python script/b01_read_csv.py'
step 15-pandas-write '.venv/bin/python script/b02_write.py'
step 16-excel '.venv/bin/python script/b03_excel.py'
step 17-parquet '.venv/bin/python script/b04_parquet.py'
step 18-compare '.venv/bin/python script/b05_compare.py'
step 19-compress '.venv/bin/python script/b06_compress.py'
step 20-dtype-trap '.venv/bin/python script/b07_dtype_trap.py'
step 21-pipeline '.venv/bin/python script/b08_pipeline.py'
rm -rf script/__pycache__
echo "done"
