"""الغلطة الأشهر: line.split(',') بدل csv.reader."""
import csv
from pathlib import Path

DATA = Path(__file__).resolve().parent.parent / "data"
src = DATA / "orders.csv"

bad_lines = 0
example = None
with open(src, encoding="utf-8", newline="") as f:
    header = f.readline().rstrip("\r\n")
    ncols = len(header.split(","))
    for line in f:
        parts = line.rstrip("\r\n").split(",")
        if len(parts) != ncols:
            bad_lines += 1
            if example is None:
                example = (line.rstrip("\r\n"), parts)

print("header_columns:", ncols)
print("lines_with_wrong_column_count:", bad_lines)
raw, parts = example
print("raw_line:", raw)
print("split_columns:", len(parts))
print("split_city:", parts[2])
print("split_qty:", parts[3])

with open(src, encoding="utf-8", newline="") as f:
    reader = csv.reader(f)
    next(reader)
    for rec in reader:
        if rec[2].startswith("El Sheikh"):
            print("csv_columns:", len(rec))
            print("csv_city:", rec[2])
            print("csv_qty:", rec[3])
            break
