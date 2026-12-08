import sys, sqlite3, textwrap, builtins
_print = builtins.print
def _wrapped(*args, **kw):
    if kw.get("file") is not None or kw.get("end", "\n") != "\n":
        return _print(*args, **kw)
    text = kw.get("sep", " ").join(str(a) for a in args)
    for line in text.split("\n"):
        if len(line) <= 115:
            _print(line)
        else:
            lead = len(line) - len(line.lstrip())
            for part in textwrap.wrap(line, 115, subsequent_indent=" " * (lead + 4),
                                      break_long_words=False, break_on_hyphens=False):
                _print(part)
builtins.print = _wrapped

def versions():
    import pandas, openpyxl
    print("python", sys.version.split()[0], "| sqlite", sqlite3.sqlite_version,
          "| pandas", pandas.__version__, "| openpyxl", openpyxl.__version__)

def money(x):
    return "%.2f" % x
