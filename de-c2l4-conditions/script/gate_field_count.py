# The first gate on its own: a line must split into exactly four fields.
lines = [
    "1001|Cairo|3|120.50",
    "1002|Giza|1",
    "1003|Cairo|2|1200.00|extra",
]
for line in lines:
    parts = [p.strip() for p in line.strip().split("|")]
    verdict = "kept" if len(parts) == 4 else "rejected: field count"
    print(len(parts), "fields |", verdict, "|", line)
print("---")
print("the file we work on has 14 lines, all with 4 fields, so this gate rejects none of them")
