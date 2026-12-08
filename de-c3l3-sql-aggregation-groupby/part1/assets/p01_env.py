import os
from common import versions, rule, reset, SQLITE_FILE
from seed import rows

versions()
rule("one store table, forty rows")
reset()
print("sqlite file", os.path.basename(SQLITE_FILE))
print("rows prepared", len(rows()))
