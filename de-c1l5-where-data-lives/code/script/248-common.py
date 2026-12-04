import sys, sqlite3
def versions():
    print("python", sys.version.split()[0], "| sqlite", sqlite3.sqlite_version)
    import duckdb
    print("duckdb", duckdb.__version__)
