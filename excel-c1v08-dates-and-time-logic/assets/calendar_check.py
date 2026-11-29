# independent calendar facts used in the narration (Python only, no spreadsheet)
import datetime as d
print("Sundays in Nov 2026:", [k for k in range(1, 31) if d.date(2026, 11, k).weekday() == 6])
print("Fridays in Nov 2026:", [k for k in range(1, 31) if d.date(2026, 11, k).weekday() == 4])
for x in [(2026,11,22),(2026,11,24),(2026,11,26),(2026,11,27),(2026,11,29),(2026,11,30),(2026,12,1),(2026,12,2),(2026,12,11),(2026,12,13),(2027,3,2),(2027,2,28),(2026,10,25),(2026,10,26)]:
    print(x, d.date(*x).strftime("%A"))
print("2026-11-29 + 12 =", d.date(2026,11,29)+d.timedelta(12), "; +14 =", d.date(2026,11,29)+d.timedelta(14))
print("2027-01-31 + 30 days =", d.date(2027,1,31)+d.timedelta(30), "; 2026-08-31 + 90 -> overdue days on 2026-11-29:", (d.date(2026,11,29)-d.date(2026,8,31)).days)
print("serial of 2026-12-13:", (d.date(2026,12,13)-d.date(1899,12,30)).days, "; serial of 2026-11-29:", (d.date(2026,11,29)-d.date(1899,12,30)).days)
