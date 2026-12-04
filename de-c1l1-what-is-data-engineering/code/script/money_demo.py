# Lesson 1.1 mistake: money kept as float. Real run, nothing invented.
import sys, sqlite3
from decimal import Decimal
print("python", sys.version.split()[0], "| sqlite", sqlite3.sqlite_version)
print("float 0.1 + 0.2 =", 0.1 + 0.2, "| equals 0.3 ?", 0.1 + 0.2 == 0.3)
x = 0.0
for _ in range(10): x += 0.1
print("adding 0.1 ten times in a loop as float =", x, "| equals 1.0 ?", x == 1.0)
print("built-in sum() of ten 0.1 floats =", sum([0.1] * 10),
    "(sum is more careful than a plain loop in this Python)")
print("same with Decimal =", sum([Decimal("0.1")] * 10), "| equals 1 ?",
    sum([Decimal("0.1")] * 10) == 1)
cents = [10] * 10
print("same in whole cents =", sum(cents), "cents")
print("our report used ROUND(..., 2) on prices that are whole numbers, so it was not hit by this")
