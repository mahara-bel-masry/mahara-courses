# Lesson 10 mistakes: each one measured against the control total of the 24 invoices (open amount 93690)
import openpyxl, datetime
from common import calc
base = openpyxl.load_workbook("/downloads/dabi/x10/data/scenario10.xlsx")["invoices"]
wb = openpyxl.Workbook(); ws = wb.active; ws.title = "inv"
for i in range(1, 26):
    for j in range(1, 9):
        v = base.cell(i, j).value
        ws.cell(i, j, v)
# damage 1: three amounts stored as text in column B? no: damage open_amount via text paid in C
ws["C3"] = str(base["C3"].value); ws["C7"] = str(base["C7"].value)
# damage 2: trailing space in two action labels
ws["H4"] = str(base["H4"].value) + " "; ws["H9"] = str(base["H9"].value) + " "
tests = {
 "m1_overlap_buckets_sum": '=SUMIFS(D2:D25,G2:G25,">0")+SUMIFS(D2:D25,G2:G25,">30")+SUMIFS(D2:D25,G2:G25,">60")+SUMIFS(D2:D25,G2:G25,">90")+SUMIFS(D2:D25,G2:G25,0)',
 "m1_right_buckets_sum": '=SUMIFS(D2:D25,G2:G25,0)+SUMIFS(D2:D25,G2:G25,">0",G2:G25,"<=30")+SUMIFS(D2:D25,G2:G25,">30",G2:G25,"<=60")+SUMIFS(D2:D25,G2:G25,">60",G2:G25,"<=90")+SUMIFS(D2:D25,G2:G25,">90")',
 "m2_gap_buckets_sum": '=SUMIFS(D2:D25,G2:G25,0)+SUMIFS(D2:D25,G2:G25,">0",G2:G25,"<30")+SUMIFS(D2:D25,G2:G25,">30",G2:G25,"<60")+SUMIFS(D2:D25,G2:G25,">60",G2:G25,"<90")+SUMIFS(D2:D25,G2:G25,">90")',
 "m3_shifted_range": '=SUMIFS(D3:D26,H2:H25,"legal")',
 "m3_right_range": '=SUMIFS(D2:D25,H2:H25,"legal")',
 "m4_trailing_space_legal_count": '=COUNTIF(H2:H25,"legal")',
 "m4_trailing_space_all_five_count": '=COUNTIF(H2:H25,"legal")+COUNTIF(H2:H25,"escalate")+COUNTIF(H2:H25,"call")+COUNTIF(H2:H25,"reminder")+COUNTIF(H2:H25,"none")',
 "m4_wildcard_fix_all_five": '=COUNTIF(H2:H25,"legal*")+COUNTIF(H2:H25,"escalate*")+COUNTIF(H2:H25,"call*")+COUNTIF(H2:H25,"reminder*")+COUNTIF(H2:H25,"none*")',
 "m5_text_paid_in_C": '=SUM(C2:C25)',
 "m5_sumproduct_paid_with_text": '=SUMPRODUCT(C2:C25)',
 "m5_count_numbers_in_C": '=COUNT(C2:C25)',
 "m5_counta_in_C": '=COUNTA(C2:C25)',
 "m5_SUMIF_paid_by_VIP": '=SUMIF(E2:E25,"VIP",C2:C25)',
 "m6_averageif_nomatch": '=AVERAGEIF(H2:H25,"urgent",D2:D25)',
 "m6_maxifs_nomatch": '=_xlfn.MAXIFS(D2:D25,H2:H25,"urgent")',
 "m6_sumif_nomatch": '=SUMIF(H2:H25,"urgent",D2:D25)',
 "m7_countif_gt_text": '=COUNTIF(E2:E25,">V")',
 "m8_criteria_without_quotes_equal": '=SUMIF(G2:G25,">=61",D2:D25)',
}
for i, (k, f) in enumerate(tests.items(), 2):
    ws.cell(i, 12, k); ws.cell(i, 13, f)
p = "/downloads/dabi/x10/data/mistakes10.xlsx"; wb.save(p)
r = calc(p).active
for i, (k, f) in enumerate(tests.items(), 2):
    print(f"{k:38} {r.cell(i,13).value!r}")
print("control total open amount: 93690; count of rows 24; text cells in C: C3, C7; trailing spaces: H4, H9")
