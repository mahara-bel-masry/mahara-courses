import os, platform, sqlite3
import duckdb
import pandas as pd

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, "data")
SQLITE_FILE = os.path.join(DATA, "store.db")
DUCK_FILE = os.path.join(DATA, "store.duckdb")


def versions():
    print("python %s · sqlite %s · duckdb %s · pandas %s"
          % (platform.python_version(), sqlite3.sqlite_version,
             duckdb.__version__, pd.__version__))


def rule(title):
    print("== " + title)


def sqlite_con():
    con = sqlite3.connect(SQLITE_FILE)
    con.row_factory = sqlite3.Row
    return con


def duck_con():
    return duckdb.connect(DUCK_FILE)


def reset():
    for path in (SQLITE_FILE, DUCK_FILE):
        if os.path.exists(path):
            os.remove(path)
    os.makedirs(DATA, exist_ok=True)
