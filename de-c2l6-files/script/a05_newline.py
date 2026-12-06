"""السطر الجديد: خانة فيها سطر مكسور، والفرق بين newline='' ومن غيرها."""
import csv
from pathlib import Path

DATA = Path(__file__).resolve().parent.parent / "data"
crlf = DATA / "orders_crlf.csv"
raw = (DATA / "orders.csv").read_bytes()[:20000].replace(b"\r\n", b"\n").replace(b"\n", b"\r\n")
crlf.write_bytes(raw)
with open(crlf, "rb") as f:
    print("file_head_repr:", f.read(60))

notes = DATA / "notes.csv"
rows = [["order_id", "note"],
        [1, "call before 6pm"],
        [2, "first line\nsecond line"],
        [3, "ok"]]
with open(notes, "w", encoding="utf-8", newline="") as f:
    csv.writer(f).writerows(rows)
print("notes_bytes:", notes.stat().st_size)
print("notes_raw:", notes.read_bytes())

try:
    with open(notes, encoding="utf-8") as f:
        list(csv.reader(f))
except csv.Error as exc:
    print("default_open_error:", type(exc).__name__, "|", exc)

with open(notes, encoding="utf-8", newline="") as f:
    recs = list(csv.reader(f))
print("newline_empty_rows:", len(recs))
print("newline_empty_note2:", repr(recs[2][1]))

out = DATA / "tiny.csv"
with open(out, "w", encoding="utf-8", newline="") as f:
    csv.writer(f).writerows([["a", "b"], [1, 2]])
print("tiny_bytes_repr:", out.read_bytes())
