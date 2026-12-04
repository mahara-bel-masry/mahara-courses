# Lesson 1.3: seven things json does that surprise people. Each line is a real call.
import json, decimal
from common import versions
versions()
print("1 int key becomes str:", json.dumps({1: "a"}), "-> back:", json.loads(json.dumps({1: "a"})))
print("2 tuple becomes list:", json.loads(json.dumps((1, 2))))
print("3 arabic escaped by default:", json.dumps({"name": "نايل"}), "| ensure_ascii=False:",
    json.dumps({"name": "نايل"}, ensure_ascii=False))
print("4 float and Decimal:", json.loads("1.10"), repr(json.loads("1.10", parse_float=decimal.Decimal)))
print("5 NaN is written by default:", json.dumps(float("nan")))
try: json.dumps(float("nan"), allow_nan=False)
except ValueError as e: print("   allow_nan=False raises ValueError:", e)
try: json.loads('{"a": 1,}')
except json.JSONDecodeError as e: print("6 trailing comma:", e.msg, "at line", e.lineno, "column", e.colno)
print("7 loads accepts NaN too:", json.loads("NaN"))
