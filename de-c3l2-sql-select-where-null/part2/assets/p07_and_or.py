from common import versions, rule, sqlite_con

versions()
rule("and, or, and what happens without brackets")
con = sqlite_con()
a = "city = 'Cairo' OR city = 'Giza' AND qty > 5"
b = "(city = 'Cairo' OR city = 'Giza') AND qty > 5"
c = "(city = 'Cairo' OR city = 'Giza') AND NOT (qty > 5)"
for label, cond in (("without brackets", a), ("with brackets", b), ("not", c)):
    print("%-16s rows %d" % (label, con.execute(
        "SELECT count(*) FROM orders WHERE " + cond).fetchone()[0]))
print("cairo rows", con.execute(
    "SELECT count(*) FROM orders WHERE city = 'Cairo'").fetchone()[0])
print("giza rows with qty above five", con.execute(
    "SELECT count(*) FROM orders WHERE city = 'Giza' AND qty > 5").fetchone()[0])
con.close()
