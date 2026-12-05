import csv, sys
from common import version_line
print(version_line())
if len(sys.argv) != 2:
    print("usage: python script/first_script.py <orders.csv>")
    sys.exit(2)
total = 0
n = 0
with open(sys.argv[1], newline="") as f:
    for row in csv.DictReader(f):
        n += 1
        total += int(row["qty"]) * int(row["price"])
print("file:", sys.argv[1])
print("rows:", n)
print("total value:", total)
