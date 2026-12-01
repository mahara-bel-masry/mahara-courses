import json, math, statistics as st, sys
rows = json.load(open('/downloads/dabi/x17/run/p15rows.json')); lo = json.load(open('/downloads/dabi/x17/run/lo17.json'))
A = sorted(r[4] for r in rows); n = len(A)
print("python", sys.version.split()[0], "n", n)
def q_inc(v, q):
    v = sorted(v); p = (len(v) - 1) * q / 4; i = int(p); f = p - i
    return v[i] + (v[min(i + 1, len(v) - 1)] - v[i]) * f
def q_exc(v, q):
    v = sorted(v); p = (len(v) + 1) * q / 4
    if p < 1 or p > len(v): return None
    i = int(p); f = p - i
    return v[i - 1] + (v[min(i, len(v) - 1)] - v[i - 1]) * f
print("STATS min %s max %s mean %s median %s stdev %.4f" % (A[0], A[-1], sum(A) / n, st.median(A), st.stdev(A)))
print("Q_INC", [q_inc(A, q) for q in (1, 2, 3)], "Q_EXC", [q_exc(A, q) for q in (1, 2, 3)])
print("MS_EXAMPLE exc", [q_exc([6,7,15,36,39,40,41,42,43,47,49], q) for q in (1, 3)])
def freq(edges):
    out = []; prev = None
    for e in edges: out.append(sum(1 for x in A if (prev is None or x > prev) and x <= e)); prev = e
    out.append(sum(1 for x in A if x > edges[-1])); return out
f200 = freq([200, 400, 600, 800, 1000]); f100 = freq(list(range(100, 1001, 100)))
print("FREQ200", f200, "sum", sum(f200)); print("FREQ100", f100, "sum", sum(f100))
f300 = freq([300, 600, 900, 1200]); print("FREQ300", f300, "sum", sum(f300))
lt200 = sum(1 for x in A if x < 200); le200 = sum(1 for x in A if x <= 200); print("EDGE value 200 count: below 200 = %d, up to 200 = %d, rows equal to 200 = %d" % (lt200, le200, A.count(200)))
for e in (200, 400, 600, 800, 1000): print("EDGE", e, "equal", A.count(e), "lt", sum(1 for x in A if x < e), "le", sum(1 for x in A if x <= e))
w = 3.49 * st.stdev(A) * n ** (-1 / 3); print("SCOTT width 3.49*s*n^(-1/3) = %.2f ; bins over range %.2f" % (w, (A[-1] - A[0]) / w))
print("MEAN vs MEDIAN", sum(A) / n, st.median(A))
reg = {}
for r in rows: reg.setdefault(r[1], []).append(r[4])
for k in sorted(reg):
    v = reg[k]; q1, q3 = q_inc(v, 1), q_inc(v, 3); iqr = q3 - q1
    out = [x for x in v if x < q1 - 1.5 * iqr or x > q3 + 1.5 * iqr]
    print("REGION", k, "n", len(v), "min", min(v), "q1", q1, "med", st.median(v), "q3", q3, "max", max(v), "mean %.4f" % (sum(v) / len(v)), "IQR", iqr, "outliers(1.5 IQR, my convention)", out, "EXC q1,q3", q_exc(v, 1), q_exc(v, 3))
q1, q3 = q_inc(A, 1), q_inc(A, 3); print("ALL fences inc", q1 - 1.5 * (q3 - q1), q3 + 1.5 * (q3 - q1), "outliers", [x for x in A if x < q1 - 1.5 * (q3 - q1) or x > q3 + 1.5 * (q3 - q1)])
B = sorted(A + [12000]); q1, q3 = q_inc(B, 1), q_inc(B, 3); print("INVENTED outlier 12000: n", len(B), "mean %.2f median %s q1 %s q3 %s fence hi %.2f flagged %s" % (sum(B) / len(B), st.median(B), q1, q3, q3 + 1.5 * (q3 - q1), [x for x in B if x > q3 + 1.5 * (q3 - q1)]))
print("INC vs EXC diff Q1 %.2f Q3 %.2f" % (q_inc(A, 1) - q_exc(A, 1), q_inc(A, 3) - q_exc(A, 3)))
d = 0
d += lo["q_inc"] != [q_inc(A, q) for q in (1, 2, 3)]; d += lo["q_exc"] != [q_exc(A, q) for q in (1, 2, 3)]; d += lo["freq200"] != f200; d += lo["freq100"] != f100
d += lo["ms_example_exc"] != [15.0, 43.0]
for k in reg: d += abs(lo["regions"][k]["mean"] - sum(reg[k]) / len(reg[k])) > 1e-3 or lo["regions"][k]["q1"] != q_inc(reg[k], 1) or lo["regions"][k]["q3"] != q_inc(reg[k], 3)
print("DIFFS", d)
print("S1 shares of rows by bin200: ", [round(100 * c / n, 1) for c in f200], "IQR all inc %.2f" % (q_inc(A, 3) - q_inc(A, 1)), "range", A[-1] - A[0], "rows above 1000:", sum(1 for x in A if x > 1000), "rows up to 400:", sum(1 for x in A if x <= 400))
for k in sorted(reg): print("S2", k, "range", max(reg[k]) - min(reg[k]), "median-mean %.2f" % (st.median(reg[k]) - sum(reg[k]) / len(reg[k])))
print("POS INC q1 pos %.2f q3 pos %.2f ; EXC q1 pos %.2f q3 pos %.2f ; sorted 7th..9th %s ; 22nd..24th %s" % ((n-1)/4+1, 3*(n-1)/4+1, (n+1)/4, 3*(n+1)/4, A[6:9], A[21:24]))
