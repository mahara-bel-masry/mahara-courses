"""Step 15: the same file, the 2.12 database, and the thirty rows in between."""
import sqlite3
from common import versions, money
from clean_lib import load, clean

def main():
    versions()
    df = clean(load())
    con = sqlite3.connect("data/shop.db")
    db = con.execute("SELECT order_id, city, qty, price, status FROM orders").fetchall()
    con.close()
    db_ids = {int(r[0]) for r in db}
    py_ids = set(int(x) for x in df["order_id"])
    print("database rows", len(db))
    print("pandas kept", len(df))
    print("in both", len(db_ids & py_ids))
    print("only in pandas", len(py_ids - db_ids))
    print("only in database", len(db_ids - py_ids))
    in_db = df[df["order_id"].isin(db_ids)]
    print("pandas money over the database rows", money(in_db["revenue"].sum()))
    db_money = sum(r[2] * r[3] for r in db)
    print("database money from the rows", money(db_money))
    print("match", money(in_db["revenue"].sum()) == money(db_money))
    print("pandas money over all kept rows", money(df["revenue"].sum()))
    print("difference", money(df["revenue"].sum() - in_db["revenue"].sum()))
    repaired = df[~df["order_id"].isin(db_ids)]
    print("repaired rows", len(repaired), "| their money", money(repaired["revenue"].sum()))
    print("repaired cities", ", ".join(sorted(repaired["city"].unique())))
    print("repaired statuses", ", ".join(sorted(repaired["status"].unique())))

main()
