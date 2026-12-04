# Lesson 1.2: read the keyword counts from the 53 data engineering job ads (research doc section 1,
# copied to data/ads_table.md).
from common import *
versions()
rows = {}
for line in open("data/ads_table.md", encoding="utf-8"):
    if line.startswith("|") and not line.startswith("|---") and "Keyword" not in line:
        c = [x.strip() for x in line.strip().strip("|").split("|")]
        rows[c[0]] = [int(x) for x in c[1:]]
cols = ["all 53", "junior 12", "mid 18", "senior 17", "egypt 22", "gulf 22"]
print("keywords read:", len(rows))
for k in ["SQL", "Python", "Data modeling (dimensional, star, Kimball, 'data model')",
    "Data quality / governance / lineage", "ETL / ELT", "LLM / AI / ML words", "Power BI"]:
    v = rows[k]; print(k, "->", dict(zip(cols, v)), "| share of all 53 =", round(v[0] / 53 * 100),
        "percent | share of junior =", round(v[1] / 12 * 100), "percent")
ml = rows["LLM / AI / ML words"]
print("ML words: junior + mid + senior =", ml[1] + ml[2] + ml[3], "of", ml[0],
    "ads that mention them (the one left over is an ad whose level is unstated)")
print("Egypt (22 ads) against Gulf (22 ads), keyword by keyword:")
for k in ["SQL", "Python", "Data modeling (dimensional, star, Kimball, 'data model')",
    "Spark / PySpark", "Azure", "Databricks", "GCP / BigQuery", "Power BI",
        "Fabric / Synapse / Data Factory"]:
    v = rows[k]; e, g = v[4], v[5]
    print(" ", k, "| Egypt", e, "of 22 |", "Gulf", g, "of 22 | difference", g - e)
print("both regions together = 44 of 53 ads; the other 9 ads are outside both")
