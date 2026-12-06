"""علامات التنصيص: csv بيتعامل معاها لوحده، وإنت مش بتلمسها."""
import csv
from pathlib import Path

DATA = Path(__file__).resolve().parent.parent / "data"
src = DATA / "orders.csv"

with open(src, encoding="utf-8", newline="") as f:
    for line in f:
        if 'Sheikh' in line or 'Sayeda' in line:
            print("raw:", line.rstrip("\r\n"))
            if 'Sayeda' in line:
                break

small = DATA / "sample7.csv"
rows = [["order_id", "city", "note"],
        [1, "Cairo", "ok"],
        [2, "El Sheikh Zayed, Giza", "comma inside"],
        [3, 'Sayeda "Zeinab"', 'quote inside']]
for mode, name in ((csv.QUOTE_MINIMAL, "minimal"), (csv.QUOTE_ALL, "all")):
    path = DATA / f"sample7_{name}.csv"
    with open(path, "w", encoding="utf-8", newline="") as f:
        csv.writer(f, quoting=mode).writerows(rows)
    print(name, "bytes:", path.stat().st_size)
    print(name, "line3:", path.read_text(encoding="utf-8").splitlines()[2])
    print(name, "line4:", path.read_text(encoding="utf-8").splitlines()[3])
