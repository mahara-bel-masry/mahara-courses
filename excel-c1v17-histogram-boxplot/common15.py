# Lesson 15 helper: start LibreOffice 26.8.3 through UNO, load a workbook, build DataPilot tables (the LibreOffice name for PivotTable). Excel not run.
import uno, subprocess, time, os
from com.sun.star.beans import PropertyValue
from com.sun.star.table import CellRangeAddress, CellAddress
LO = "/downloads/dabi/lo/root/opt/libreoffice26.8/program/soffice"
def pv(n, v):
    x = PropertyValue(); x.Name = n; x.Value = v; return x
CTX = None
def start(port=2015):
    global CTX
    pr = subprocess.Popen([LO, "-env:UserInstallation=file:///tmp/lo15d", "--headless", "--invisible", "--norestore", f"--accept=socket,host=localhost,port={port};urp;"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, stdin=subprocess.DEVNULL, start_new_session=True, env={k: v for k, v in os.environ.items() if not k.startswith(("PYTHON", "UNO", "URE"))})
    for _ in range(60):
        try:
            local = uno.getComponentContext()
            res = local.ServiceManager.createInstanceWithContext("com.sun.star.bridge.UnoUrlResolver", local)
            ctx = res.resolve(f"uno:socket,host=localhost,port={port};urp;StarOffice.ComponentContext"); break
        except Exception as e: err = e; time.sleep(1)
    if "ctx" not in dir(): raise RuntimeError(repr(err))
    CTX = ctx
    desk = ctx.ServiceManager.createInstanceWithContext("com.sun.star.frame.Desktop", ctx)
    return pr, desk
def stop(pr, desk):
    try: desk.terminate()
    except Exception: pass
    try: pr.wait(timeout=20)
    except Exception: pr.kill()
def load(desk, path):
    return desk.loadComponentFromURL("file://" + path, "_blank", 0, (pv("Hidden", True),))
def make_pivot(sh, name, ncols, nrows, dest_col, dest_row, rows=(), cols=(), data=(), pages=()):
    from com.sun.star.sheet.DataPilotFieldOrientation import ROW, COLUMN, DATA, PAGE
    rng = CellRangeAddress(); rng.Sheet = 0; rng.StartColumn = 0; rng.StartRow = 0; rng.EndColumn = ncols - 1; rng.EndRow = nrows
    dps = sh.getDataPilotTables(); d = dps.createDataPilotDescriptor(); d.setSourceRange(rng)
    f = d.getDataPilotFields()
    for n in rows: f.getByName(n).Orientation = ROW
    for n in cols: f.getByName(n).Orientation = COLUMN
    for n in pages: f.getByName(n).Orientation = PAGE
    for n, fn in data:
        x = f.getByName(n); x.Orientation = DATA; x.Function = fn
    dest = CellAddress(); dest.Sheet = 0; dest.Column = dest_col; dest.Row = dest_row
    dps.insertNewByName(name, dest, d)
    return dps.getByName(name)
def grid(sh, c0, r0, c1, r1):
    return [[sh.getCellByPosition(c, r).String for c in range(c0, c1 + 1)] for r in range(r0, r1 + 1)]
