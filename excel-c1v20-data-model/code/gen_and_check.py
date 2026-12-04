# Lesson 20 (Data Model and relationships): invent raw CSV tables (seeded), then check the joins, keys and measures with pandas.
# This is OUR check of numbers only. Excel and its Data Model were NOT run.
import random, os, sys, json
import pandas as pd
HERE = os.path.dirname(os.path.abspath(__file__)); RAW = os.path.join(HERE, "raw"); os.makedirs(RAW, exist_ok=True)
random.seed(20)
LOG = []
def kv(k, v): LOG.append(f"{len(LOG)+1:03d} {k} = {json.dumps(v, ensure_ascii=False)}")
kv("python_version", sys.version.split()[0]); kv("pandas_version", pd.__version__)
customers = pd.DataFrame({"CustomerID": ["C1","C2","C3","C4","C5","C6"], "Name": ["Ali","Said","Nabil","Hassan","Yara","Samir"], "City": ["Cairo","Giza","Cairo","Aswan","Giza","Alex"]})
products = pd.DataFrame({"Product": ["Pens","Paper","Ink"], "Category": ["Stationery","Stationery","Supplies"], "Cost": [10,45,90], "Price": [15,60,120]})
buyers = ["C1","C2","C3","C4","C5"]   # C6 never buys
orders = pd.DataFrame({"OrderID": range(1001, 1021), "CustomerID": [random.choice(buyers) for _ in range(20)], "Product": [random.choice(list(products.Product)) for _ in range(20)], "Qty": [random.randint(1, 12) for _ in range(20)]})
customers.to_csv(RAW + "/customers.csv", index=False); products.to_csv(RAW + "/products.csv", index=False); orders.to_csv(RAW + "/orders.csv", index=False)
kv("rows", {"customers": len(customers), "products": len(products), "orders": len(orders)})
# 1) the flat table (what VLOOKUP builds) and its redundancy
flat = orders.merge(customers, on="CustomerID", how="left").merge(products, on="Product", how="left")
flat["Amount"] = flat.Qty * flat.Price
ow = flat[["OrderID","CustomerID","Product","Qty","Amount"]].copy(); ow["Margin"] = flat.Qty * (flat.Price - flat.Cost)
ow.to_csv(RAW + "/orders_with_amount_margin.csv", index=False)
kv("orders_with_amount_margin_columns", list(ow.columns)); kv("orders_with_amount_margin_sum", [int(ow.Amount.sum()), int(ow.Margin.sum())])
kv("flat_rows", len(flat)); kv("flat_columns", list(flat.columns)); kv("flat_cells", int(flat.shape[0] * flat.shape[1]))
kv("orders_per_customer", {k: int(v) for k, v in orders.CustomerID.value_counts().sort_index().items()})
kv("total_revenue", int(flat.Amount.sum())); kv("total_qty", int(flat.Qty.sum()))
kv("revenue_by_city", {k: int(v) for k, v in flat.groupby("City").Amount.sum().sort_index().items()})
kv("revenue_by_category", {k: int(v) for k, v in flat.groupby("Category").Amount.sum().sort_index().items()})
kv("orders_per_product", {k: int(v) for k, v in orders.Product.value_counts().sort_index().items()})
kv("flat_rows_with_text_Supplies", int((flat.Category == "Supplies").sum()))
kv("customers_not_buying", sorted(set(customers.CustomerID) - set(orders.CustomerID)))
# city change: Nabil (C3) moves to Giza -> rows to edit in flat table vs rows in customers table
n_c3 = int((flat.CustomerID == "C3").sum()); kv("move_C3_flat_rows_to_edit", n_c3); kv("move_C3_customers_rows_to_edit", 1)
c2 = customers.copy(); c2.loc[c2.CustomerID == "C3", "City"] = "Giza"
f2 = orders.merge(c2, on="CustomerID").merge(products, on="Product"); f2["Amount"] = f2.Qty * f2.Price
kv("revenue_by_city_after_move", {k: int(v) for k, v in f2.groupby("City").Amount.sum().sort_index().items()})
# three of four rows edited (the fourth C3 row is missed)
c3rows = list(orders.index[orders.CustomerID == "C3"]); kv("C3_order_ids", [int(orders.OrderID[i]) for i in c3rows])
f3 = flat.copy(); keep = int(orders.OrderID[c3rows[-1]]); f3["City"] = f3.City.where(~((f3.CustomerID == "C3") & (f3.OrderID != keep)), "Giza")
kv("missed_order_id", keep); kv("revenue_by_city_three_of_four_edited", {k: int(v) for k, v in f3.groupby("City").Amount.sum().sort_index().items()}); kv("total_after_three_of_four", int(f3.Amount.sum()))
kv("customer_C3_has_two_cities_in_flat", sorted(set(f3.loc[f3.CustomerID == "C3", "City"])))
# 2) trap A: duplicate key in the lookup table
dup = pd.concat([customers, pd.DataFrame({"CustomerID": ["C3"], "Name": ["Nabil"], "City": ["Cairo"]})], ignore_index=True)
kv("dup_key_count_C3", int((dup.CustomerID == "C3").sum())); kv("dup_is_unique", bool(dup.CustomerID.is_unique))
m = orders.merge(dup, on="CustomerID").merge(products, on="Product"); m["Amount"] = m.Qty * m.Price
kv("dup_merge_rows", len(m)); kv("dup_merge_revenue", int(m.Amount.sum())); kv("dup_extra_rows", len(m) - len(orders)); kv("dup_extra_revenue", int(m.Amount.sum() - flat.Amount.sum()))
first = dup.drop_duplicates("CustomerID", keep="first"); mf = orders.merge(first, on="CustomerID").merge(products, on="Product"); mf["Amount"] = mf.Qty * mf.Price
kv("first_match_rows", len(mf)); kv("first_match_revenue", int(mf.Amount.sum()))
# 3) trap B: orphan key (order whose customer is not in the customers table)
orph = orders.copy(); orph.loc[orph.OrderID.isin([1003, 1007]), "CustomerID"] = "C9"
orph["Amount"] = orph.Qty * orph.merge(products, on="Product").Price
kv("orphan_order_ids", [1003, 1007]); kv("orphan_original_codes", [str(orders.CustomerID[orders.OrderID == i].iloc[0]) for i in (1003, 1007)])
kv("orphan_orders", int((~orph.CustomerID.isin(customers.CustomerID)).sum())); kv("orphan_amount", int(orph.loc[~orph.CustomerID.isin(customers.CustomerID), "Amount"].sum()))
inner = orph.merge(customers, on="CustomerID"); left = orph.merge(customers, on="CustomerID", how="left")
kv("orphan_inner_rows", len(inner)); kv("orphan_inner_revenue", int(inner.Amount.sum()))
kv("orphan_left_rows", len(left)); kv("orphan_left_rows_blank_city", int(left.City.isna().sum())); kv("orphan_left_revenue", int(left.Amount.sum()))
kv("orphan_pivot_by_city_with_blank", {("(Blank)" if pd.isna(k) else k): int(v) for k, v in left.groupby("City", dropna=False).Amount.sum().items()})
# 4) trap C: key stored with a trailing space (text that looks the same)
sp = orders.copy(); sp["CustomerID"] = sp.CustomerID.astype(str); sp.loc[sp.OrderID.isin([1002, 1005, 1009]), "CustomerID"] += " "
ms = sp.merge(customers, on="CustomerID", how="left")
kv("space_key_original_codes", [str(orders.CustomerID[orders.OrderID == i].iloc[0]) for i in (1002, 1005, 1009)])
kv("space_key_rows_unmatched", int(ms.City.isna().sum())); kv("space_key_orders", [int(x) for x in sp.loc[sp.CustomerID.str.endswith(" "), "OrderID"]])
kv("space_key_len_C1", [len("C1"), len("C1 ")]); kv("orders_with_code_C1", [int(x) for x in orders.OrderID[orders.CustomerID == "C1"]])
# type mismatch: a number key against a text key
a = pd.DataFrame({"K": [1, 2, 3]}); b = pd.DataFrame({"K": ["1", "2", "3"], "V": ["x", "y", "z"]})
try: a.merge(b, on="K"); kv("type_mismatch_merge", "ok")
except Exception as e: kv("type_mismatch_merge_error", type(e).__name__)
# 5) trap D: many-to-many (join on a column that is not unique on either side)
targets = pd.DataFrame({"City": ["Cairo","Cairo","Giza","Giza","Giza"], "TargetOwner": ["T1","T2","T3","T4","T5"]})
targets.to_csv(RAW + "/targets.csv", index=False)
mm = customers.merge(targets, on="City")
kv("cust_per_city", {k: int(v) for k, v in customers.City.value_counts().sort_index().items()}); kv("targets_per_city", {k: int(v) for k, v in targets.City.value_counts().sort_index().items()})
kv("many_to_many_rows", len(mm)); kv("many_to_many_customers_input", int(customers.City.isin(["Cairo","Giza"]).sum())); kv("many_to_many_rows_by_city", {k: int(v) for k, v in mm.City.value_counts().sort_index().items()})
# 6) measures: average of a row ratio vs ratio of sums
flat["Margin"] = flat.Qty * (flat.Price - flat.Cost); flat["MarginPct"] = flat.Margin / flat.Amount
kv("total_margin", int(flat.Margin.sum())); kv("margin_pct_ratio_of_sums", round(flat.Margin.sum() / flat.Amount.sum(), 4)); kv("margin_pct_avg_of_rows", round(flat.MarginPct.mean(), 4))
g = flat.groupby("Category"); kv("margin_pct_by_category_ratio_of_sums", {k: round(v, 4) for k, v in (g.Margin.sum() / g.Amount.sum()).items()}); kv("margin_pct_by_category_avg_of_rows", {k: round(v, 4) for k, v in g.MarginPct.mean().items()})
kv("margin_pct_by_product", {k: round(v, 4) for k, v in flat.groupby("Product").MarginPct.mean().items()})
# 7) measure in context: share of total revenue by city, and one measure used with different row fields
sh = flat.groupby("City").Amount.sum() / flat.Amount.sum(); kv("share_by_city", {k: round(v, 4) for k, v in sh.items()})
kv("revenue_city_x_category", {f"{c}|{k}": int(v) for (c, k), v in flat.groupby(["City", "Category"]).Amount.sum().items()})
kv("distinct_customers_buying", int(flat.CustomerID.nunique())); kv("rows_count_vs_distinct_customers", [len(flat), int(flat.CustomerID.nunique())])
# 8) calculated column vs measure: the stored column is fixed per row, the measure follows the filter
kv("calc_column_Amount_first3", [int(x) for x in flat.Amount.head(3)])
kv("measure_revenue_cairo_stationery", int(flat[(flat.City == "Cairo") & (flat.Category == "Stationery")].Amount.sum()))
open(os.path.join(HERE, "run_log_kv.txt"), "w", encoding="utf-8").write("\n".join(LOG) + "\n")
print("\n".join(LOG))
