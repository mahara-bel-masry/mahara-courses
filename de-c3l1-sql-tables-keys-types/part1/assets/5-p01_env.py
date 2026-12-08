import os
from common import versions, rule, reset, SQLITE_FILE, DUCK_FILE, DATA

versions()
rule("the two engines on this machine")
reset()
print("data folder exists", os.path.isdir(DATA))
print("sqlite file", os.path.basename(SQLITE_FILE))
print("duckdb file", os.path.basename(DUCK_FILE))
