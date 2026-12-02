# Lesson 19: invent 3 raw CSV files (seeded), then check the Power Query operations with pandas (our R check only; Power Query was NOT run, no Excel).
import random, os, json, glob, io
HERE = os.path.dirname(os.path.abspath(__file__))
import pandas as pd
random.seed(19)
D = os.path.join(HERE, "raw"); os.makedirs(D, exist_ok=True)
for f in glob.glob(D + "/*.csv"): os.remove(f)
prods = {"Pens": 15, "Paper": 60, "Ink": 120}
custs = ["C1", "C2", "C3", "C4", "C5"]
def month(n, tag, start, extra_unknown=0):
    rows = []
    for i in range(n):
        p = random.choice(list(prods)); rows.append({"OrderID": start + i, "CustomerID": random.choice(custs), "Product": p, "Qty": random.randint(1, 12), "Price": prods[p]})
    for j in range(extra_unknown):
        rows[j]["CustomerID"] = "C9"
    return pd.DataFrame(rows)
jan = month(8, "01", 1001); feb = month(10, "02", 1101, extra_unknown=2); mar = month(7, "03", 1201)
jan.to_csv(D + "/sales_2026-01.csv", index=False); feb.to_csv(D + "/sales_2026-02.csv", index=False)
mar[["Price", "Qty", "Product", "CustomerID", "OrderID"]].to_csv(D + "/sales_2026-03.csv", index=False)   # same columns, different ORDER
customers = pd.DataFrame({"CustomerID": ["C1", "C2", "C3", "C4", "C5", "C6"], "Name": ["Ali", "Said", "Nabil", "Hassan", "Yara", "Samir"], "City": ["Cairo", "Giza", "Cairo", "Aswan", "Giza", "Alex"]})
customers.to_csv(D + "/customers.csv", index=False)
out = {}
files = sorted(glob.glob(D + "/sales_*.csv"))
out["files"] = [os.path.basename(f) for f in files]
parts = [pd.read_csv(f) for f in files]
out["rows_per_file"] = [len(p) for p in parts]; out["columns_per_file"] = [list(p.columns) for p in parts]
allr = pd.concat(parts, ignore_index=True)
out["append_rows"] = len(allr); out["append_columns"] = list(allr.columns)
allr["Amount"] = allr.Qty * allr.Price
out["total_amount"] = int(allr.Amount.sum()); out["total_qty"] = int(allr.Qty.sum())
out["amount_per_file"] = [int((p.Qty * p.Price).sum()) for p in parts]
# append by position vs by name: file 3 columns are in another order
pos = pd.concat([pd.DataFrame(p.values, columns=parts[0].columns) for p in parts[:1]] + [pd.DataFrame(parts[2].values, columns=parts[0].columns)], ignore_index=True)
out["wrong_positional_append_example_first_row_of_file3"] = parts[2].iloc[0].to_dict()
out["wrong_positional_example_after_mapping"] = pos.iloc[len(parts[0])].to_dict()
# append with a renamed column: Qty -> Quantity in file 2
f2 = parts[1].rename(columns={"Qty": "Quantity"})
ap = pd.concat([parts[0], f2], ignore_index=True)
out["renamed_col_append"] = {"columns": list(ap.columns), "rows": len(ap), "Qty_null": int(ap.Qty.isna().sum()), "Quantity_null": int(ap.Quantity.isna().sum())}
# merge kinds
inner = allr.merge(customers, on="CustomerID", how="inner")
left = allr.merge(customers, on="CustomerID", how="left")
out["inner_rows"] = len(inner); out["left_rows"] = len(left); out["left_rows_without_name"] = int(left.Name.isna().sum())
anti_left = allr[~allr.CustomerID.isin(customers.CustomerID)]
out["left_anti_rows"] = len(anti_left); out["left_anti_ids"] = sorted(anti_left.CustomerID.unique().tolist())
anti_right = customers[~customers.CustomerID.isin(allr.CustomerID)]
out["right_anti_customers"] = anti_right.Name.tolist()
full = allr.merge(customers, on="CustomerID", how="outer")
out["full_outer_rows"] = len(full)
out["right_outer_rows"] = len(allr.merge(customers, on="CustomerID", how="right"))
cross = allr.assign(k=1).merge(customers.assign(k=1), on="k")
out["cross_rows"] = len(cross)
# duplicate key in the lookup table
cd = pd.concat([customers, customers[customers.CustomerID == "C3"]], ignore_index=True)
dup = allr.merge(cd, on="CustomerID", how="left")
out["dup_key_left_rows"] = len(dup); out["dup_key_extra_rows"] = len(dup) - len(left)
out["dup_key_total_amount"] = int(dup.Amount.sum()); out["dup_key_overcount"] = int(dup.Amount.sum() - allr.Amount.sum())
# amount per city after left merge
out["amount_by_city"] = {k: int(v) for k, v in left.groupby("City", dropna=False).Amount.sum().items() if isinstance(k, str)}
out["amount_unknown_customer"] = int(left[left.Name.isna()].Amount.sum())
# text key with a trailing space
c2 = customers.copy(); c2.loc[c2.CustomerID == "C2", "CustomerID"] = "C2 "
sp = allr.merge(c2, on="CustomerID", how="left")
out["space_key_unmatched_rows"] = int(sp.Name.isna().sum()); out["space_key_unmatched_C2_rows"] = int((allr.CustomerID == "C2").sum())
# repeatable refresh: a new file arrives
apr = month(5, "04", 1301); apr.to_csv(D + "/sales_2026-04.csv", index=False)
files2 = sorted(glob.glob(D + "/sales_*.csv")); all2 = pd.concat([pd.read_csv(f) for f in files2], ignore_index=True)
out["after_refresh_files"] = len(files2); out["after_refresh_rows"] = len(all2); out["after_refresh_amount"] = int((all2.Qty * all2.Price).sum())
out["april_rows"] = len(apr); out["april_amount"] = int((apr.Qty * apr.Price).sum())
# extra file in the folder (a notes file) would be included: simulate by reading every csv in the folder
every = sorted(glob.glob(D + "/*.csv")); out["all_csv_in_folder_including_customers"] = len(every)
try:
    bad = pd.concat([pd.read_csv(f) for f in every], ignore_index=True); out["extra_file_rows_if_included"] = len(bad); out["extra_file_columns_if_included"] = list(bad.columns)
except Exception as e: out["extra_file_error"] = repr(e)
# filter and group steps as a repeatable recipe: Qty >= 5, group by Product
rec = all2[all2.Qty >= 5].groupby("Product").agg(rows=("OrderID", "count"), qty=("Qty", "sum")).reset_index()
out["recipe_qty_ge_5_by_product"] = rec.to_dict("records")
out["recipe_rows_qty_ge_5"] = int((all2.Qty >= 5).sum())
out["pandas_version"] = pd.__version__
json.dump(out, open(os.path.join(HERE, "pandas19.json"), "w"), ensure_ascii=False, indent=1, default=str)
print(json.dumps(out, ensure_ascii=False, default=str)[:3800])

# ---- extra runs (logged for review) ----
D2 = os.path.join(HERE, "raw")
fs = sorted(glob.glob(D2 + "/sales_*.csv")); P = [pd.read_csv(f) for f in fs]
cu = pd.read_csv(D2 + "/customers.csv")
a3 = pd.concat(P[:3], ignore_index=True); a3["Amount"] = a3.Qty * a3.Price
a4 = pd.concat(P, ignore_index=True); a4["Amount"] = a4.Qty * a4.Price
o = {}
o["prod25"] = a3.groupby("Product").agg(rows=("OrderID", "count"), qty=("Qty", "sum"), amt=("Amount", "sum")).reset_index().to_dict("records")
o["prod30"] = a4.groupby("Product").agg(rows=("OrderID", "count"), qty=("Qty", "sum"), amt=("Amount", "sum")).reset_index().to_dict("records")
o["cust25"] = a3.groupby("CustomerID").agg(rows=("OrderID", "count"), amt=("Amount", "sum")).reset_index().to_dict("records")
o["orderid_min_max_25"] = [int(a3.OrderID.min()), int(a3.OrderID.max())]; o["distinct_orderids_25"] = int(a3.OrderID.nunique())
o["max_amount_row"] = a3.loc[a3.Amount.idxmax()].to_dict()
c2 = cu.copy(); c2["CustomerID"] = range(1, 7)
try: a3.merge(c2, on="CustomerID"); o["type_mismatch"] = "no error"
except Exception as e: o["type_mismatch"] = type(e).__name__ + ": " + str(e)
dupf = pd.concat(P[:3] + [P[2]], ignore_index=True)
o["dupfile_rows"] = len(dupf); o["dupfile_amt"] = int((dupf.Qty * dupf.Price).sum()); o["distinct_orderids_dupfile"] = int(dupf.OrderID.nunique())
sk = pd.concat(P[:2], ignore_index=True); o["skip_rows"] = len(sk); o["skip_amt"] = int((sk.Qty * sk.Price).sum())
# (a)+(b) recipe: Qty>=5, amount by product, four files, run twice
def recipe():
    a = pd.concat([pd.read_csv(f) for f in sorted(glob.glob(D2 + "/sales_*.csv"))], ignore_index=True)
    a["Amount"] = a.Qty * a.Price
    return a[a.Qty >= 5].groupby("Product").Amount.sum().reset_index()
r1 = recipe(); r2 = recipe()
o["recipe_amount_by_product_qty_ge_5_four_files"] = r1.to_dict("records")
o["recipe_run_twice_equal"] = bool(r1.equals(r2))
# (c) reverse-order append
rv = pd.concat(P[:3][::-1], ignore_index=True); fw = pd.concat(P[:3], ignore_index=True)
o["reverse_append"] = {"rows": len(rv), "sum": int((rv.Qty * rv.Price).sum()), "first_OrderID": int(rv.OrderID.iloc[0]), "last_OrderID": int(rv.OrderID.iloc[-1]), "forward_rows": len(fw), "forward_sum": int((fw.Qty * fw.Price).sum()), "forward_first": int(fw.OrderID.iloc[0]), "forward_last": int(fw.OrderID.iloc[-1])}
json.dump(o, open(os.path.join(HERE, "pandas19_extra.json"), "w"), ensure_ascii=False, indent=1, default=str)
print("EXTRA", json.dumps(o, ensure_ascii=False, default=str)[:1500])

# full key = value log, one line per key, in a fixed order (run log delivered with the lesson)
import sys as _s
o["python_version"] = _s.version.split()[0]
_all = dict(out); _all.update(o)
with open(os.path.join(HERE, "run_log_kv.txt"), "w", encoding="utf-8") as _f:
    for _i, (_k, _v) in enumerate(_all.items(), 1):
        _f.write("%03d %s = %s\n" % (_i, _k, json.dumps(_v, ensure_ascii=False, default=str)))
