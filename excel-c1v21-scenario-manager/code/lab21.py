# Lesson 21 Part 1 lab run. LibreOffice 26.8.3.1 Basic macro (headless): Goal Seek on a 250000 / 240-month loan
# and a 3x3 MULTIPLE.OPERATIONS grid (rates 5/6/7 %, terms 180/240/300). Python cross-check of the same numbers.
# Excel is NOT run. [L] for LibreOffice, [R] for the Python check.
import subprocess, json, os, shutil
P = "/tmp/lo21lab"
SOFF = "/downloads/dabi/lo/root/opt/libreoffice26.8/program/soffice"
BASIC = r'''
Function G(sh, c, r)
  G = Trim(Str(sh.getCellByPosition(c, r).Value))
End Function
Sub Main
  Dim doc As Object, sh As Object, a As New com.sun.star.table.CellAddress, b As New com.sun.star.table.CellAddress, r As Object, s As String, args(), i As Integer, j As Integer, f As Integer
  doc = StarDesktop.loadComponentFromURL("private:factory/scalc", "_blank", 0, args())
  sh = doc.Sheets.getByIndex(0)
  a.Sheet = 0: b.Sheet = 0
  ' lab loan: B1 amount, B2 months, B3 rate, B4 payment
  sh.getCellByPosition(1, 0).Value = 250000
  sh.getCellByPosition(1, 1).Value = 240
  sh.getCellByPosition(1, 2).Value = 0.05
  sh.getCellByPosition(1, 3).Formula = "=PMT(B3/12;B2;B1)"
  s = "lab_payment_at_0.05=" & G(sh,1,3) & Chr(10)
  a.Column = 1: a.Row = 3: b.Column = 1: b.Row = 2
  r = doc.seekGoal(a, b, "-2000")
  s = s & "lab_goal_rate=" & Trim(Str(r.Result)) & Chr(10) & "lab_goal_divergence=" & Trim(Str(r.Divergence)) & Chr(10)
  s = s & "lab_B3_after_call=" & G(sh,1,2) & Chr(10)
  sh.getCellByPosition(1, 2).Value = r.Result
  doc.calculateAll()
  s = s & "lab_payment_at_goal_rate=" & G(sh,1,3) & Chr(10)
  sh.getCellByPosition(1, 2).Value = 0.05
  ' 3x3 grid: column D5:D7 rates, row E4:G4 terms, formula D4 = B4
  sh.getCellByPosition(3, 3).Formula = "=B4"
  sh.getCellByPosition(4, 3).Value = 180
  sh.getCellByPosition(5, 3).Value = 240
  sh.getCellByPosition(6, 3).Value = 300
  sh.getCellByPosition(3, 4).Value = 0.05
  sh.getCellByPosition(3, 5).Value = 0.06
  sh.getCellByPosition(3, 6).Value = 0.07
  Dim tr As Object, cc As New com.sun.star.table.CellRangeAddress
  Dim ca As New com.sun.star.table.CellAddress, ra As New com.sun.star.table.CellAddress
  tr = sh.getCellRangeByPosition(3, 3, 6, 6)
  cc.Sheet = 0: cc.StartColumn = 3: cc.StartRow = 3: cc.EndColumn = 3: cc.EndRow = 3
  ca.Sheet = 0: ca.Column = 1: ca.Row = 2
  ra.Sheet = 0: ra.Column = 1: ra.Row = 1
  tr.setTableOperation(cc, com.sun.star.sheet.TableOperationMode.BOTH, ca, ra)
  doc.calculateAll()
  For i = 0 To 2
    For j = 0 To 2
      s = s & "lab_grid_r" & i & "_t" & j & "=" & G(sh, 4 + j, 4 + i) & Chr(10)
    Next j
  Next i
  s = s & "lab_inputs_after_grid_B2=" & G(sh,1,1) & Chr(10) & "lab_inputs_after_grid_B3=" & G(sh,1,2) & Chr(10)
  f = FreeFile
  Open "/tmp/lab21_out.txt" For Output As #f
  Print #f, s
  Close #f
  doc.close(True)
End Sub
'''
def xba(code):
    esc = code.replace("&", "&amp;").replace('"', "&quot;").replace("<", "&lt;").replace(">", "&gt;")
    return '<?xml version="1.0" encoding="UTF-8"?>\n<!DOCTYPE script:module PUBLIC "-//OpenOffice.org//DTD OfficeDocument 1.0//EN" "module.dtd">\n<script:module xmlns:script="http://openoffice.org/2000/script" script:name="Module1" script:language="StarBasic">' + esc + '</script:module>\n'
shutil.rmtree(P, ignore_errors=True)
subprocess.run([SOFF, f"-env:UserInstallation=file://{P}", "--headless", "--terminate_after_init"], timeout=90, capture_output=True)
open(P + "/user/basic/Standard/Module1.xba", "w").write(xba(BASIC))
if os.path.exists("/tmp/lab21_out.txt"): os.remove("/tmp/lab21_out.txt")
subprocess.run([SOFF, f"-env:UserInstallation=file://{P}", "--headless", "--norestore", "macro:///Standard.Module1.Main"], timeout=120, capture_output=True)
ver = subprocess.run([SOFF, "--version"], capture_output=True, text=True).stdout.strip()
lo = {}
for line in open("/tmp/lab21_out.txt").read().strip().splitlines():
    k, v = line.split("=", 1)
    lo[k] = float(v)
def pmt(rate, n, pv):
    r = rate / 12
    return -pv * r / (1 - (1 + r) ** -n)
grid = {}
for i, rt in enumerate([0.05, 0.06, 0.07]):
    for j, n in enumerate([180, 240, 300]):
        grid[f"{rt}|{n}"] = {"lo": lo[f"lab_grid_r{i}_t{j}"], "py": pmt(rt, n, 250000)}
lo_, hi_ = 0.0, 1.0
for _ in range(300):
    m = (lo_ + hi_) / 2
    if pmt(m, 240, 250000) < -2000: hi_ = m
    else: lo_ = m
out = {"lo": lo, "lo_version": ver,
       "py_payment_at_0.05": pmt(0.05, 240, 250000),
       "py_rate_for_2000": lo_,
       "grid": grid,
       "grid_max_abs_diff": max(abs(v["lo"] - v["py"]) for v in grid.values()),
       "rounded": {"payment_at_0.05_2dp": round(lo["lab_payment_at_0.05"], 2),
                   "goal_rate_percent_4dp": round(lo["lab_goal_rate"] * 100, 4),
                   "goal_rate_percent_2dp": round(lo["lab_goal_rate"] * 100, 2),
                   "payment_at_goal_2dp": round(lo["lab_payment_at_goal_rate"], 2),
                   "py_rate_percent_2dp": round(lo_ * 100, 2),
                   "grid_2dp": {k: round(v["lo"], 2) for k, v in grid.items()}}}
json.dump(out, open("/downloads/dabi/x21s/run/lab21.json", "w"), indent=1)
print(json.dumps(out["rounded"], indent=1))
print("lo_version", ver, "max_diff", out["grid_max_abs_diff"])
