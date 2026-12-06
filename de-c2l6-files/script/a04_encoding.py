"""الترميز: utf-8 هو الأصل، والبايتات هي الحقيقة."""
import csv
from pathlib import Path

DATA = Path(__file__).resolve().parent.parent / "data"
rows = [["city", "qty"], ["القاهرة", 3], ["الإسكندرية", 5], ["Giza", 2]]

files = {}
for enc in ("utf-8", "utf-8-sig", "cp1256", "latin-1"):
    path = DATA / f"enc_{enc.replace('-', '_')}.csv"
    try:
        with open(path, "w", encoding=enc, newline="") as f:
            csv.writer(f).writerows(rows)
    except UnicodeEncodeError as exc:
        print(enc, "write_error:", type(exc).__name__, "|", exc.reason, "| char:", repr(exc.object[exc.start:exc.end]))
        continue
    files[enc] = path
    print(enc, "bytes:", path.stat().st_size, "first8:", path.read_bytes()[:8])

utf8 = files["utf-8"]
with open(utf8, encoding="utf-8") as f:
    print("utf8_read_ok:", f.readline().strip(), "|", f.readline().strip())

with open(utf8, encoding="cp1256") as f:
    print("utf8_read_as_cp1256:", f.readline().strip(), "|", f.readline().strip())

try:
    with open(files["cp1256"], encoding="utf-8") as f:
        f.read()
except UnicodeDecodeError as exc:
    print("cp1256_read_as_utf8_error:", type(exc).__name__, "|", exc.reason, "| byte:", exc.object[exc.start:exc.end].hex())

with open(utf8, encoding="utf-8-sig") as f:
    print("utf8_sig_read_ok:", f.readline().strip())
