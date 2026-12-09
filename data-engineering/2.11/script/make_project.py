# builds the project tree under proj/ (one module per job)
import os, io
FILES = {
 'pipeline/__init__.py': '"""pipeline package: reader, checks, report."""\n__version__ = "0.1.0"\nprint("pipeline package loaded")\n',
 'pipeline/config.py': '''import os

DATA_PATH = os.environ.get("PIPELINE_DATA", "data/orders.csv")
OUT_PATH = os.environ.get("PIPELINE_OUT", "data/report.json")
LIMIT = int(os.environ.get("PIPELINE_LIMIT", "0"))  # 0 = every row
''',
 'pipeline/reader.py': '''import csv


def read_rows(path):
    with open(path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))
''',
 'pipeline/checks.py': '''STATUSES = ("paid", "refunded", "shipped")


def validate_row(row):
    """Return the reason this row is rejected, or None when it is clean."""
    if not row.get("city", "").strip():
        return "empty city"
    qty = row.get("qty", "")
    if not qty.lstrip("-").isdigit():
        return "qty not a number"
    if int(qty) <= 0:
        return "qty negative"
    if "," in row.get("price", ""):
        return "price comma"
    if row.get("status", "") not in STATUSES:
        return "status unknown"
    return None


def clean_rows(rows):
    clean, reasons, total = [], {}, 0.0
    for row in rows:
        why = validate_row(row)
        if why:
            reasons[why] = reasons.get(why, 0) + 1
            continue
        clean.append(row)
        total += int(row["qty"]) * float(row["price"])
    return clean, reasons, round(total, 2)
''',
 'pipeline/report.py': '''import json


def write_report(path, report):
    with open(path, "w", encoding="utf-8") as f:
        json.dump(report, f, ensure_ascii=False, indent=1)
        f.write("\\n")
    return path
''',
 'pipeline/__main__.py': '''from . import config
from .checks import clean_rows
from .reader import read_rows
from .report import write_report


def main():
    rows = read_rows(config.DATA_PATH)
    if config.LIMIT:
        rows = rows[:config.LIMIT]
    clean, reasons, total = clean_rows(rows)
    report = {"rows": len(rows), "clean": len(clean), "rejected": len(rows) - len(clean),
              "reasons": reasons, "total": total}
    write_report(config.OUT_PATH, report)
    print("rows %d | clean %d | rejected %d" % (report["rows"], report["clean"], report["rejected"]))
    print("reasons: " + ", ".join("%s=%d" % kv for kv in sorted(reasons.items())))
    print("total %.2f" % total)


if __name__ == "__main__":
    main()
''',
 'pipeline/demo_relative.py': '''from .checks import validate_row


def run():
    bad = {"city": "", "qty": "3", "price": "10.00", "status": "paid"}
    good = {"city": "giza", "qty": "3", "price": "10.00", "status": "paid"}
    print("bad row ->", validate_row(bad))
    print("good row ->", validate_row(good))


if __name__ == "__main__":
    run()
''',
 'demo_import.py': '''import pipeline
from pipeline.checks import validate_row

print("package version:", pipeline.__version__)
print("this file __name__ is:", __name__)
print("validate_row on a clean row:", validate_row({"city": "giza", "qty": "2", "price": "5.00", "status": "paid"}))
''',
 'demo_import_twice.py': '''import counter_mod
import counter_mod as second_name

print("module body ran", counter_mod.RUNS, "time(s)")
print("both names point to the same module:", counter_mod is second_name)
''',
 'counter_mod.py': '''print("counter_mod body is running")
RUNS = 1
''',
 'demo_syspath.py': '''import sys, os

print("sys.path[0]:", sys.path[0])
print("this file lives in:", os.path.dirname(os.path.abspath(__file__)))
print("python found the modules because that folder is on the path")
''',
 'demo_name_main.py': '''print("__name__ is:", __name__)


def main():
    print("main() called only when this file is the entry point")


if __name__ == "__main__":
    main()
''',
 'broken/circ_a.py': '''import circ_b


def a_name():
    return "a"
''',
 'broken/circ_b.py': '''from circ_a import a_name


def b_name():
    return "b"
''',
 'broken/circ_demo.py': '''try:
    import circ_a
except (ImportError, AttributeError) as exc:
    short = str(exc).split(" (most likely")[0]
    print("ImportError:", short)
    print("the loop stops because each module waits for the other to finish")
else:
    print("no error this time")
''',
 'demo_import_version.py': 'import pipeline\n\nprint("package version:", pipeline.__version__)\nprint("__name__ here:", __name__)\n',
 'demo_from_import.py': 'from pipeline.checks import validate_row\n\nbad = {"city": "", "qty": "1", "price": "2.00", "status": "paid"}\nprint("validate_row(bad):", validate_row(bad))\nprint("imported one function, not the whole package")\n',
 'demo_venv_paths.py': '''import os, sys

print("prefix:", sys.prefix)
site = [p for p in sys.path if "site-packages" in p]
print("site-packages:", os.path.relpath(site[0]) if site else "none")
''',
 'demo_report.py': '''import json

report = json.load(open("data/report.json", encoding="utf-8"))
expected = json.load(open("data/expected.json", encoding="utf-8"))
print("report  : rows %d | clean %d | rejected %d | total %.2f"
      % (report["rows"], report["clean"], report["rejected"], report["total"]))
print("expected: bad %d | clean %d" % (expected["bad"], expected["clean"]))
print("match   :", report["rejected"] == expected["bad"] and report["clean"] == expected["clean"])
''',
 'tests/test_checks.py': '''import os, sys, unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from pipeline.checks import clean_rows, validate_row


class ChecksTest(unittest.TestCase):
    def setUp(self):
        self.clean = {"city": "giza", "qty": "2", "price": "10.00", "status": "paid"}

    def test_clean_row_passes(self):
        self.assertIsNone(validate_row(self.clean))

    def test_empty_city_is_rejected(self):
        row = dict(self.clean, city=" ")
        self.assertEqual(validate_row(row), "empty city")

    def test_price_with_comma_is_rejected(self):
        row = dict(self.clean, price="1,200.00")
        self.assertEqual(validate_row(row), "price comma")

    def test_total_adds_qty_times_price(self):
        rows = [self.clean, dict(self.clean, qty="3")]
        clean, reasons, total = clean_rows(rows)
        self.assertEqual(len(clean), 2)
        self.assertEqual(reasons, {})
        self.assertAlmostEqual(total, 50.0)


if __name__ == "__main__":
    unittest.main()
''',
}
for rel, body in FILES.items():
    path = os.path.join('proj', rel)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    io.open(path, 'w', encoding='utf-8').write(body)
print('files written:', len(FILES))
