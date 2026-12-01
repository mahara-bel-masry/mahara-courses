# Lesson 15 step 1 (python 3.10.12): invented 30-row sales list (date, region, product, qty, amount) -> xlsx + json. Excel not run.
import openpyxl, random, datetime, json
random.seed(15)
regs = ["East", "North", "West"]; prods = ["Pens", "Paper", "Ink"]; price = {"Pens": 15, "Paper": 60, "Ink": 120}
rows = []
for i in range(30):
    d = datetime.date(2026, 1, 1) + datetime.timedelta(days=random.randrange(0, 90))
    q = random.randrange(2, 20); p = random.choice(prods)
    rows.append([d.isoformat(), random.choice(regs), p, q, q * price[p]])
wb = openpyxl.Workbook(); ws = wb.active; ws.append(["date", "region", "product", "qty", "amount"])
for r in rows:
    ws.append([datetime.date.fromisoformat(r[0])] + r[1:])
for c in range(2, 32): ws.cell(c, 1).number_format = "yyyy-mm-dd"
wb.save("/tmp/p15.xlsx"); json.dump(rows, open("/tmp/p15rows.json", "w"))
print("rows", len(rows), "total amount", sum(r[4] for r in rows), "total qty", sum(r[3] for r in rows))
