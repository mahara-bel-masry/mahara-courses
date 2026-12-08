from common import versions, rule, sqlite_con

versions()
rule("the report query, ready to paste")
con = sqlite_con()
rows = con.execute("""
SELECT coalesce(city,'unknown') AS city_label,
       count(*) AS orders,
       round(sum(price*qty),2) AS revenue,
       round(avg(qty),2) AS avg_qty
FROM orders
WHERE status IS NOT NULL
GROUP BY city_label
HAVING count(*) >= 5
ORDER BY revenue DESC
""").fetchall()
for r in rows:
    print("%-12s orders %-3d revenue %-8s avg qty %s" % tuple(r))
print("groups in the report", len(rows))
con.close()
