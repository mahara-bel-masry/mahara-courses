from common import versions, rule, sqlite_con

versions()
rule("not in with and without a null in the list")
con = sqlite_con()
print("city not in cairo", con.execute(
    "SELECT count(*) FROM orders WHERE city NOT IN ('Cairo')").fetchone()[0])
print("city not in cairo and giza", con.execute(
    "SELECT count(*) FROM orders WHERE city NOT IN ('Cairo','Giza')").fetchone()[0])
print("city not in cairo and null", con.execute(
    "SELECT count(*) FROM orders WHERE city NOT IN ('Cairo', NULL)").fetchone()[0])
print("city is not null and not cairo", con.execute(
    "SELECT count(*) FROM orders WHERE city IS NOT NULL AND city <> 'Cairo'").fetchone()[0])
con.close()
