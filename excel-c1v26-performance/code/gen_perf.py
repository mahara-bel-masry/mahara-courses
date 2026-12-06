# Lesson 26: LibreOffice Basic (hand-written, NOT VBA) headless. Excel NOT run.
# Measures LO's own recalculation behaviour: volatile vs non-volatile formulas, manual mode, iteration.
# Timing is adaptive: recalcs repeat until the coarse Basic Timer has advanced 3 s, so per-recalc cost is measurable.
import subprocess, shutil, os, json
P="/tmp/lo26m"; SOFF="/downloads/dabi/lo/root/opt/libreoffice26.8/program/soffice"
BAS='''
Sub FillData(sh As Object)
  Dim i As Long
  For i = 0 To 19999
    sh.getCellByPosition(0, i).Value = i + 1
    sh.getCellByPosition(1, i).Value = (i Mod 7) + 1
  Next i
  sh.getCellRangeByName("D1").Formula = "=SUM(A1:A20000)"
End Sub
Sub FillNonVol(sh As Object)
  Dim i As Long
  For i = 0 To 2999
    sh.getCellByPosition(0, i).Formula = "=Data.A" & Trim(Str(i + 1)) & "+Data.B" & Trim(Str(i + 1))
  Next i
End Sub
Sub FillVol(sh As Object)
  Dim i As Long
  For i = 0 To 749
    sh.getCellByPosition(0, i).Formula = "=RAND()"
    sh.getCellByPosition(1, i).Formula = "=NOW()"
    sh.getCellByPosition(2, i).Formula = "=OFFSET(Data.$A$1;0;0)"
    sh.getCellByPosition(3, i).Formula = "=INDIRECT(""Data.A1"")"
  Next i
End Sub
Sub Main
  Dim docA As Object, docB As Object, docC As Object, args()
  Dim shDataA As Object, shDataB As Object, shC As Object, shNV As Object, shV As Object
  Dim s As String, f As Integer, k As Long
  Dim t0 As Single, t1 As Single, tn As Single, tv As Single, tf As Single
  Dim v1 As Double, v2 As Double, rb As Double, ra As Double, nvb As Double, nva As Double
  Dim ie As Variant
  On Error GoTo Oops
  docA = StarDesktop.loadComponentFromURL("private:factory/scalc", "_blank", 0, args())
  shDataA = docA.Sheets.getByIndex(0)
  shDataA.Name = "Data"
  FillData(shDataA)
  s = s & "data_rows|20000" & Chr(10)
  s = s & "sumA_initial|" & Trim(Str(shDataA.getCellRangeByName("D1").Value)) & Chr(10)
  docA.Sheets.insertNewByName("NonVol", 1)
  shNV = docA.Sheets.getByName("NonVol")
  FillNonVol(shNV)
  s = s & "nonvol_cells|3000" & Chr(10)
  s = s & "nonvol_type|" & Trim(Str(shNV.getCellByPosition(0, 0).getType())) & Chr(10)
  s = s & "nonvol_formula|" & shNV.getCellByPosition(0, 0).getFormula() & Chr(10)
  docA.calculateAll()
  t0 = Timer
  k = 0
  Do While (Timer - t0) < 3 And k < 200000
    docA.calculateAll()
    k = k + 1
  Loop
  t1 = Timer
  tn = t1 - t0
  s = s & "nonvol_iters|" & Trim(Str(k)) & Chr(10)
  s = s & "nonvol_total_s|" & Trim(Str(tn)) & Chr(10)
  nvb = shNV.getCellByPosition(0, 0).Value
  docA.calculateAll()
  nva = shNV.getCellByPosition(0, 0).Value
  s = s & "nonvol_before|" & Trim(Str(nvb)) & Chr(10)
  s = s & "nonvol_after|" & Trim(Str(nva)) & Chr(10)
  docB = StarDesktop.loadComponentFromURL("private:factory/scalc", "_blank", 0, args())
  shDataB = docB.Sheets.getByIndex(0)
  shDataB.Name = "Data"
  t0 = Timer
  FillData(shDataB)
  t1 = Timer
  tf = t1 - t0
  s = s & "fill_40000_cells_s|" & Trim(Str(tf)) & Chr(10)
  docB.Sheets.insertNewByName("Vol", 1)
  shV = docB.Sheets.getByName("Vol")
  FillVol(shV)
  s = s & "vol_cells|3000" & Chr(10)
  s = s & "vol_type_rand|" & Trim(Str(shV.getCellByPosition(0, 0).getType())) & Chr(10)
  s = s & "vol_type_now|" & Trim(Str(shV.getCellByPosition(1, 0).getType())) & Chr(10)
  s = s & "vol_type_offset|" & Trim(Str(shV.getCellByPosition(2, 0).getType())) & Chr(10)
  s = s & "vol_type_indirect|" & Trim(Str(shV.getCellByPosition(3, 0).getType())) & Chr(10)
  s = s & "vol_formula_offset|" & shV.getCellByPosition(2, 0).getFormula() & Chr(10)
  s = s & "vol_formula_indirect|" & shV.getCellByPosition(3, 0).getFormula() & Chr(10)
  s = s & "vol_err_offset|" & Trim(Str(shV.getCellByPosition(2, 0).getError())) & Chr(10)
  s = s & "vol_err_indirect|" & Trim(Str(shV.getCellByPosition(3, 0).getError())) & Chr(10)
  docB.calculateAll()
  rb = shV.getCellByPosition(0, 0).Value
  t0 = Timer
  k = 0
  Do While (Timer - t0) < 3 And k < 20000
    docB.calculateAll()
    k = k + 1
  Loop
  t1 = Timer
  tv = t1 - t0
  ra = shV.getCellByPosition(0, 0).Value
  s = s & "vol_iters|" & Trim(Str(k)) & Chr(10)
  s = s & "vol_total_s|" & Trim(Str(tv)) & Chr(10)
  s = s & "rand_before|" & Trim(Str(rb)) & Chr(10)
  s = s & "rand_after|" & Trim(Str(ra)) & Chr(10)
  docA.enableAutomaticCalculation(False)
  s = s & "auto_off|" & Trim(Str(docA.isAutomaticCalculationEnabled())) & Chr(10)
  shDataA.getCellByPosition(0, 0).Value = 999999
  v1 = shDataA.getCellRangeByName("D1").Value
  docA.calculateAll()
  v2 = shDataA.getCellRangeByName("D1").Value
  docA.enableAutomaticCalculation(True)
  s = s & "manual_before_calc|" & Trim(Str(v1)) & Chr(10)
  s = s & "manual_after_calc|" & Trim(Str(v2)) & Chr(10)
  docC = StarDesktop.loadComponentFromURL("private:factory/scalc", "_blank", 0, args())
  shC = docC.Sheets.getByIndex(0)
  shC.getCellByPosition(0, 0).Formula = "=A1+1"
  docC.calculateAll()
  s = s & "circ_noiter_err|" & Trim(Str(shC.getCellByPosition(0, 0).getError())) & Chr(10)
  docC.setPropertyValue("IsIterationEnabled", True)
  docC.setPropertyValue("IterationCount", 100)
  docC.setPropertyValue("IterationEpsilon", 0.001)
  ie = docC.getPropertyValue("IsIterationEnabled")
  s = s & "iter_enabled|" & Trim(Str(ie)) & Chr(10)
  s = s & "iter_count|" & Trim(Str(docC.getPropertyValue("IterationCount"))) & Chr(10)
  docC.calculateAll()
  docC.calculateAll()
  s = s & "circ_iter_err|" & Trim(Str(shC.getCellByPosition(0, 0).getError())) & Chr(10)
  s = s & "circ_iter_value|" & Trim(Str(shC.getCellByPosition(0, 0).Value)) & Chr(10)
  shC.getCellByPosition(1, 0).Value = 0
  docC.setPropertyValue("IterationCount", 5)
  shC.getCellByPosition(1, 0).Formula = "=B1*0.5+10"
  docC.calculateAll()
  s = s & "conv5_err|" & Trim(Str(shC.getCellByPosition(1, 0).getError())) & Chr(10)
  s = s & "conv5_value|" & Trim(Str(shC.getCellByPosition(1, 0).Value)) & Chr(10)
  shC.getCellByPosition(1, 0).Value = 0
  docC.setPropertyValue("IterationCount", 100)
  shC.getCellByPosition(1, 0).Formula = "=B1*0.5+10"
  docC.calculateAll()
  s = s & "conv100_err|" & Trim(Str(shC.getCellByPosition(1, 0).getError())) & Chr(10)
  s = s & "conv100_value|" & Trim(Str(shC.getCellByPosition(1, 0).Value)) & Chr(10)
  s = s & "conv_formula|" & shC.getCellByPosition(1, 0).getFormula() & Chr(10)
  f = FreeFile
  Open "/tmp/basic_out26.txt" For Output As #f
  Print #f, s
  Close #f
  docA.close(True)
  docB.close(True)
  docC.close(True)
  Exit Sub
Oops:
  f = FreeFile
  Open "/tmp/basic_out26.txt" For Output As #f
  Print #f, s & "ERROR|" & Err & "|" & Error$ & "|line " & Erl
  Close #f
End Sub
'''
esc=BAS.replace("&","&amp;").replace('"',"&quot;").replace("<","&lt;").replace(">","&gt;")
x='<?xml version="1.0" encoding="UTF-8"?>\n<!DOCTYPE script:module PUBLIC "-//OpenOffice.org//DTD OfficeDocument 1.0//EN" "module.dtd">\n<script:module xmlns:script="http://openoffice.org/2000/script" script:name="Module1" script:language="StarBasic">'+esc+'</script:module>\n'
shutil.rmtree(P,ignore_errors=True)
subprocess.run([SOFF,f"-env:UserInstallation=file://{P}","--headless","--terminate_after_init"],timeout=90,capture_output=True)
open(P+"/user/basic/Standard/Module1.xba","w").write(x)
if os.path.exists("/tmp/basic_out26.txt"): os.remove("/tmp/basic_out26.txt")
r=subprocess.run([SOFF,f"-env:UserInstallation=file://{P}","--headless","--norestore","macro:///Standard.Module1.Main"],timeout=300,capture_output=True,text=True)
print("STDERR:",r.stderr[-300:])
txt=open("/tmp/basic_out26.txt").read() if os.path.exists("/tmp/basic_out26.txt") else "NO OUTPUT"
print(txt)
if txt!="NO OUTPUT":
    shutil.copy("/tmp/basic_out26.txt","/downloads/dabi/x26/run/basic_out26.txt")
    json.dump({l.split("|")[0]:l.split("|")[1:] for l in txt.strip().splitlines()},open("/downloads/dabi/x26/run/perf26.json","w"),indent=1,ensure_ascii=False)
