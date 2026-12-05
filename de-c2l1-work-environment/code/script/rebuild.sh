#!/bin/bash
# Throw the venv away and rebuild it from requirements.txt, then compare the freeze.
PY313=${PY313:-python3.13}
rm -rf .venv
$PY313 -m venv .venv
.venv/bin/python -m pip install -q -r requirements.txt
.venv/bin/python -m pip freeze > /tmp/freeze-rebuild.txt
diff requirements.txt /tmp/freeze-rebuild.txt && echo "freeze identical"
