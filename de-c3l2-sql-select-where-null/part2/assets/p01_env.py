import os
from common import versions, rule, reset, SQLITE_FILE

versions()
rule("one table, twenty rows")
reset()
print("sqlite file", os.path.basename(SQLITE_FILE))
print("data folder exists", os.path.isdir(os.path.dirname(SQLITE_FILE)))
