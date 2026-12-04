# Lesson 21 run. LibreOffice 26.8.3.1 Basic macro (headless) runs Goal Seek (seekGoal) and MULTIPLE.OPERATIONS grid: [L].
# Python cross-check of the same numbers: [R]. Excel NOT run. The UNO socket route crashed in this box, so a Basic macro is used.
import subprocess, json, os, shutil
P = "/tmp/lo21m"; SOFF = "/downloads/dabi/lo/root/opt/libreoffice26.8/program/soffice"
BASIC = r'''
Function G(sh, c, r)
  G = Trim(Str(sh.getCellByPosition(c, r).Value))
End Function
Sub Main
  Dim doc As Object, sh As Object, a As New com.sun.star.table.CellAddress, b As New com.sun.star.table.CellAddress, r As Object, s As String, args(), i As Integer, j As Integer, f As Integer
  doc = StarDesktop.loadComponentFromURL("private:factory/scalc", "_blank", 0, args())
  sh = doc.Sheets.getByIndex(0)
  a.Sheet = 0: b.Sheet = 0
  sh.getCellByPosition(0, 0).Value = 1
  sh.getCellByPosition(1, 0).Formula = "=A1*3+4"
  a.Column = 1: a.Row = 0: b.Column = 0: b.Row = 0
  r = doc.seekGoal(a, b, "25")
  s = "goal1_result_x=" & Trim(Str(r.Result)) & Chr(10) & "goal1_divergence=" & Trim(Str(r.Divergence)) & Chr(10) & "goal1_A1_after=" & G(sh,0,0) & Chr(10) & "goal1_B1_after=" & G(sh,1,0) & Chr(10)
  sh.getCellByPosition(3, 0).Value = 100000: sh.getCellByPosition(3, 1).Value = 180: sh.getCellByPosition(3, 2).Value = 0.05
  sh.getCellByPosition(3, 3).Formula = "=PMT(D3/12;D2;D1)"
  s = s & "goal2_payment_at_start_rate_0.05=" & G(sh,3,3) & Chr(10)
  a.Column = 3: a.Row = 3: b.Column = 3: b.Row = 2
  r = doc.seekGoal(a, b, "-900")
  s = s & "goal2_result_rate=" & Trim(Str(r.Result)) & Chr(10) & "goal2_divergence=" & Trim(Str(r.Divergence)) & Chr(10) & "goal2_D3_after_seekGoal_call=" & G(sh,3,2) & Chr(10)
  sh.getCellByPosition(3, 2).Value = r.Result
  doc.calculateAll()
  s = s & "goal2_payment_with_rate_applied=" & G(sh,3,3) & Chr(10)
  sh.getCellByPosition(3, 2).Value = 0.05
  sh.getCellByPosition(6, 0).Value = 5: sh.getCellByPosition(7, 0).Value = 9
  sh.getCellByPosition(8, 0).Formula = "=G1*2"
  a.Column = 8: a.Row = 0: b.Column = 7: b.Row = 0
  r = doc.seekGoal(a, b, "50")
  s = s & "goal3_unreferenced_result=" & Trim(Str(r.Result)) & Chr(10) & "goal3_divergence=" & Trim(Str(r.Divergence)) & Chr(10) & "goal3_H1_after=" & G(sh,7,0) & Chr(10) & "goal3_I1_after=" & G(sh,8,0) & Chr(10)
  sh.getCellByPosition(3, 2).Value = 0.05
  a.Column = 3: a.Row = 3: b.Column = 3: b.Row = 2
  r = doc.seekGoal(a, b, "900")
  s = s & "goal4_positive_target_result=" & Trim(Str(r.Result)) & Chr(10) & "goal4_divergence=" & Trim(Str(r.Divergence)) & Chr(10)
  sh.getCellByPosition(3, 2).Value = r.Result
  doc.calculateAll()
  s = s & "goal4_payment_with_result_applied=" & G(sh,3,3) & Chr(10)
  sh.getCellByPosition(3, 2).Value = 0.05
  sh.getCellByPosition(9, 0).Value = 790
  sh.getCellByPosition(10, 0).Value = 1
  a.Column = 9: a.Row = 0: b.Column = 10: b.Row = 0
  r = doc.seekGoal(a, b, "900")
  s = s & "goal5_constant_set_cell_result=" & Trim(Str(r.Result)) & Chr(10) & "goal5_divergence=" & Trim(Str(r.Divergence)) & Chr(10) & "goal5_J1_after=" & G(sh,9,0) & Chr(10) & "goal5_K1_after=" & G(sh,10,0) & Chr(10)
  sh.getCellByPosition(3, 2).Value = 7.02
  doc.calculateAll()
  s = s & "pct_typed_as_702_payment=" & G(sh,3,3) & Chr(10)
  sh.getCellByPosition(3, 2).Value = 0.05
  sh.getCellByPosition(0, 10).Value = 0.04: sh.getCellByPosition(0, 11).Value = 0.05: sh.getCellByPosition(0, 12).Value = 0.06
  sh.getCellByPosition(1, 9).Value = 120: sh.getCellByPosition(2, 9).Value = 180
  sh.getCellByPosition(0, 9).Formula = "=D4"
  Dim fr As Object, tr As Object, cc As New com.sun.star.table.CellRangeAddress
  Dim ca As New com.sun.star.table.CellAddress, ra As New com.sun.star.table.CellAddress
  tr = sh.getCellRangeByPosition(0, 9, 2, 12)
  cc.Sheet = 0: cc.StartColumn = 0: cc.StartRow = 9: cc.EndColumn = 0: cc.EndRow = 9
  ca.Sheet = 0: ca.Column = 3: ca.Row = 2
  ra.Sheet = 0: ra.Column = 3: ra.Row = 1
  tr.setTableOperation(cc, com.sun.star.sheet.TableOperationMode.BOTH, ca, ra)
  sh.getCellByPosition(0, 19).Formula = "=D4"
  sh.getCellByPosition(1, 19).Value = 120: sh.getCellByPosition(2, 19).Value = 180
  sh.getCellByPosition(0, 20).Value = 0.04: sh.getCellByPosition(0, 21).Value = 0.05: sh.getCellByPosition(0, 22).Value = 0.06
  Dim tr2 As Object, cc2 As New com.sun.star.table.CellRangeAddress, ca2 As New com.sun.star.table.CellAddress, ra2 As New com.sun.star.table.CellAddress
  tr2 = sh.getCellRangeByPosition(0, 19, 2, 22)
  cc2.Sheet = 0: cc2.StartColumn = 0: cc2.StartRow = 19: cc2.EndColumn = 0: cc2.EndRow = 19
  ca2.Sheet = 0: ca2.Column = 3: ca2.Row = 1
  ra2.Sheet = 0: ra2.Column = 3: ra2.Row = 2
  tr2.setTableOperation(cc2, com.sun.star.sheet.TableOperationMode.BOTH, ca2, ra2)
  doc.calculateAll()
  For i = 0 To 2
    For j = 0 To 1
      s = s & "swapped_r" & i & "_t" & j & "=" & G(sh, 1 + j, 20 + i) & "|err=" & sh.getCellByPosition(1 + j, 20 + i).getError() & Chr(10)
    Next j
  Next i
  doc.calculateAll()
  For i = 0 To 2
    For j = 0 To 1
      s = s & "grid2_r" & i & "_t" & j & "=" & G(sh, 1 + j, 10 + i) & Chr(10)
    Next j
  Next i
  s = s & "grid_debug_B11_formula=" & sh.getCellByPosition(1,10).Formula & "|string=" & sh.getCellByPosition(1,10).String & "|err=" & sh.getCellByPosition(1,10).getError() & Chr(10)
  s = s & "inputs_after_grid_D2=" & G(sh,3,1) & Chr(10) & "inputs_after_grid_D3=" & G(sh,3,2) & Chr(10)
  f = FreeFile
  Open "/tmp/basic_out.txt" For Output As #f
  Print #f, s
  Close #f
  doc.close(True)
End Sub
'''
def xba(code):
    esc = code.replace("&", "&amp;").replace('"', "&quot;").replace("<", "&lt;").replace(">", "&gt;")
    return '<?xml version="1.0" encoding="UTF-8"?>\n<!DOCTYPE script:module PUBLIC "-//OpenOffice.org//DTD OfficeDocument 1.0//EN" "module.dtd">\n<script:module xmlns:script="http://openoffice.org/2000/script" script:name="Module1" script:language="StarBasic">' + esc + '</script:module>\n'
shutil.rmtree(P, ignore_errors=True)
subprocess.run([SOFF, f"-env:UserInstallation=file://{P}", "--headless", "--terminate_after_init"], timeout=60, capture_output=True)
open(P + "/user/basic/Standard/Module1.xba", "w").write(xba(BASIC))
if os.path.exists("/tmp/basic_out.txt"): os.remove("/tmp/basic_out.txt")
subprocess.run([SOFF, f"-env:UserInstallation=file://{P}", "--headless", "--norestore", "macro:///Standard.Module1.Main"], timeout=90, capture_output=True)
lo = {}
for line in open("/tmp/basic_out.txt").read().strip().splitlines():
    k, v = line.split("=", 1)
    if k == "grid_debug_B11_formula": print(v); continue
    if k.startswith("swapped"):
        v1, e = v.split("|err="); lo[k] = float(v1); lo[k + "_err"] = float(e); continue
    lo[k] = float(v)
def pmt(rate, n, pv):
    r = rate / 12
    return -pv * r / (1 - (1 + r) ** -n)
out = {"lo": lo}
lo_, hi_ = 0.0, 1.0
for _ in range(200):
    m = (lo_ + hi_) / 2
    if pmt(m, 180, 100000) < -900: hi_ = m
    else: lo_ = m
out["py_rate_for_900"] = lo_
out["py_payment_at_0.05"] = pmt(0.05, 180, 100000)
grid = {}
for i, rt in enumerate([0.04, 0.05, 0.06]):
    for j, n in enumerate([120, 180]):
        grid[f"{rt}|{n}"] = {"lo": lo[f"grid2_r{i}_t{j}"], "py": pmt(rt, n, 100000)}
out["grid"] = grid
out["grid_max_abs_diff"] = max(abs(v["lo"] - v["py"]) for v in grid.values())
out["grid_max_abs_diff_below_1e-9"] = out["grid_max_abs_diff"] < 1e-9
out["python_payment_if_rate_typed_7.02"] = pmt(7.02, 180, 100000)
out["python_x_for_goal1"] = (25 - 4) / 3
out["scenario_page_numbers"] = {"worst_profit": 50000 - 13200, "best_profit": 150000 - 26000}
out["rounded"] = {"goal2_rate_4dp": round(lo["goal2_result_rate"], 4), "goal2_rate_percent_2dp": round(lo["goal2_result_rate"] * 100, 2), "payment_at_5pct_2dp": round(lo["goal2_payment_at_start_rate_0.05"], 2), "payment_after_goal_seek_rate_2dp": round(lo["goal2_payment_with_rate_applied"], 2), "grid_2dp": {k: round(v["lo"], 2) for k, v in grid.items()}, "py_rate_percent_2dp": round(out["py_rate_for_900"] * 100, 2), "swapped_grid_2dp": {k: round(v, 2) for k, v in lo.items() if k.startswith("swapped") and not k.endswith("_err")}, "swapped_all_abs_above_1e6": all(abs(v) > 1e6 for k, v in lo.items() if k.startswith("swapped") and not k.endswith("_err")), "swapped_no_errors": all(v == 0 for k, v in lo.items() if k.endswith("_err")), "goal4_payment_at_result_is_900": abs(lo["goal4_payment_with_result_applied"] - 900) < 1e-6}
json.dump(out, open("/downloads/dabi/x21/run/whatif21.json", "w"), indent=1)
print(json.dumps(out, indent=1))
