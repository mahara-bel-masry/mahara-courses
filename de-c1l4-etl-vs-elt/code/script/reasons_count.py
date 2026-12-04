# Lesson 1.4: how many rows per reason, and does the order of the rules matter for our file?
import duckdb
from common import versions
versions()
con = duckdb.connect("run/elt.duckdb", read_only=True)
print("rejects per reason:", con.execute(
    "SELECT reason, COUNT(*) FROM rejects GROUP BY reason ORDER BY reason").fetchall())
print("rows with more than one problem at once (customer missing and qty not positive):", con.execute(
    "SELECT COUNT(*) FROM checked WHERE customer_id IS NULL AND qty <= 0").fetchone()[0])
print("rows where a row was rejected as duplicate but would have passed the other rules:", con.execute(
    "SELECT COUNT(*) FROM verdict WHERE reason = 'duplicate order_id' AND other_reason IS NULL").fetchone()[0])
print("rows rejected for a reason other than duplicate, with the same order_id as a later row:", con.execute(
    "SELECT COUNT(*) FROM verdict a WHERE a.other_reason IS NOT NULL AND EXISTS "
    "(SELECT 1 FROM verdict b WHERE b.order_id = a.order_id AND b.src_line > a.src_line)").fetchone()[0])
