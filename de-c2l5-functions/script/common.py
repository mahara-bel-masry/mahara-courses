import platform, sqlite3
def version_line():
    return f"python {platform.python_version()} | sqlite {sqlite3.sqlite_version}"
