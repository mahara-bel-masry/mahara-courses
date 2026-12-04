# Lesson 1.8: the source script planted 40 unpaid orders but payment_check shows fewer. Where did the rest go?
import sqlite3
from common import versions
versions()
con = sqlite3.connect("run/shop.db")
no_pay = {int(o) for (o,) in con.execute("SELECT DISTINCT order_id FROM raw_orders WHERE order_id NOT IN (SELECT order_id FROM raw_payments)")}
clean_no = {o for (o,) in con.execute("SELECT order_id FROM payment_check WHERE status = 'no_payment'")}
rej_ids = {int(o) for (o,) in con.execute("SELECT DISTINCT order_id FROM rejects")}
print("order ids in raw_orders with no payment line:", len(no_pay))
print("  of them in payment_check as no_payment:", len(clean_no & no_pay))
print("  of them among rejected order ids:", len(no_pay & rej_ids), sorted(no_pay & rej_ids))
print("  neither:", len(no_pay - clean_no - rej_ids))
print("rejected order ids that do have a payment:", len(rej_ids - no_pay), sorted(rej_ids - no_pay))
kept = [r for (r,) in con.execute("SELECT j.order_id FROM rejects j WHERE j.reason = 'duplicate' AND CAST(j.order_id AS INTEGER) IN (SELECT order_id FROM clean_orders) ORDER BY CAST(j.order_id AS INTEGER)")]
print("rejected duplicates whose first copy was kept:", len(kept), kept)
print("  of them with no payment line:", [k for k in kept if int(k) in no_pay])
