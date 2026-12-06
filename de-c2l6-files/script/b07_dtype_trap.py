"""المصيدة الكبيرة: عمود فيه قيمة مش رقم، وفلوس بالـfloat."""
from decimal import Decimal
import pandas as pd
from pathlib import Path

DATA = Path(__file__).resolve().parent.parent / "data"
dirty = DATA / "orders_dirty.csv"

naive = pd.read_csv(dirty)
print("naive_rows:", len(naive))
print("naive_qty_dtype:", naive["qty"].dtype)
print("naive_price_dtype:", naive["price"].dtype)
print("naive_created_at_dtype:", naive["created_at"].dtype)
print("naive_bad_qty_rows:", int(pd.to_numeric(naive["qty"], errors="coerce").isna().sum()))

fixed = pd.read_csv(dirty, na_values=["N/A", "", "abc"], dtype={"store_code": str})
print("fixed_qty_dtype:", fixed["qty"].dtype)
print("fixed_price_dtype:", fixed["price"].dtype)
print("fixed_null_qty_rows:", int(fixed["qty"].isna().sum()))
print("fixed_null_price_rows:", int(fixed["price"].isna().sum()))

print("float_trap:", 0.1 + 0.2)
total = 0.0
for _ in range(10):
    total += 0.1
print("loop_sum_of_ten:", total)
print("decimal_sum_of_ten:", sum([Decimal("0.1")] * 10))
print("round_2_675:", round(2.675, 2))
print("price_float_sum:", round(float(pd.to_numeric(fixed["price"], errors="coerce").sum()), 2))
