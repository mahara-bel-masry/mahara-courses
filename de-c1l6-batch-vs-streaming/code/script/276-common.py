import sys, sqlite3
def versions():
    print("python", sys.version.split()[0], "| sqlite", sqlite3.sqlite_version)
