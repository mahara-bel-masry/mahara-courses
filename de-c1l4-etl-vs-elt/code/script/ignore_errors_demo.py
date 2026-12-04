# Lesson 1.4: two read_csv options from the docs, tried on the invented late_bad.csv (run break_demo first).
import duckdb
from common import versions
versions()
con = duckdb.connect()
n = con.execute("SELECT COUNT(*), MAX(qty) FROM read_csv('run/late_bad.csv', ignore_errors=true)").fetchone()
print("ignore_errors=true: rows, max qty:", n)
con.execute("CREATE TABLE got AS SELECT * FROM read_csv('run/late_bad.csv', store_rejects=true)")
print("store_rejects=true: rows kept:", con.execute("SELECT COUNT(*) FROM got").fetchone()[0])
print("reject_errors columns:", [r[0] for r in con.execute("DESCRIBE reject_errors").fetchall()])
print("reject_errors rows:", con.execute("SELECT COUNT(*) FROM reject_errors").fetchone()[0])
print("reject_errors, line, column, error type, text:",
    con.execute("SELECT line, column_name, error_type, csv_line FROM reject_errors").fetchall())
