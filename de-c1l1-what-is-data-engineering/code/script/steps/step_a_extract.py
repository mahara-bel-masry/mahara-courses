# Lesson 1.1 step A: Extract only. Read the file and look at it before doing anything else.
import csv, sys, sqlite3
print("python", sys.version.split()[0], "| sqlite", sqlite3.sqlite_version)
with open("data/orders_raw.csv", newline="") as f:
    rows = list(csv.DictReader(f))
print("rows read =", len(rows))
print("columns =", list(rows[0].keys()))
print("first row =", rows[0])
print("type of qty in first row =", type(rows[0]["qty"]).__name__)
