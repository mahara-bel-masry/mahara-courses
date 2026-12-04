# Lesson 1.1 mistake: dates kept as text in the wrong format. Real run.
import sys, sqlite3, datetime
print("python", sys.version.split()[0], "| sqlite", sqlite3.sqlite_version)
iso = ["2026-11-02", "2026-11-14", "2026-11-28"]
dmy = ["02/11/2026", "14/11/2026", "28/11/2026", "05/12/2025"]
print("ISO text sorted      :", sorted(iso))
print("day/month text sorted:", sorted(dmy))
print("day/month parsed then sorted:",
    [d.strftime("%d/%m/%Y") for d in sorted(datetime.datetime.strptime(x,
        "%d/%m/%Y") for x in dmy)])
try:
    datetime.date.fromisoformat("28/11/2026")
except ValueError as e:
    print("fromisoformat on day/month text -> ValueError:", e)
