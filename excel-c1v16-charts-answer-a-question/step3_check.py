import json, math, collections, sys
rows = json.load(open('/downloads/dabi/x16/run/p15rows.json'))
print("python", sys.version.split()[0], "rows", len(rows))
reg = collections.OrderedDict(); mon = collections.OrderedDict(); qty = {}
for d, r, p, q, a in rows:
    reg[r] = reg.get(r, 0) + a; m = d[:7]; mon[m] = mon.get(m, 0) + a; qty[m] = qty.get(m, 0) + q
print("REGION", dict(sorted(reg.items())), "total", sum(reg.values()))
print("MONTH", dict(sorted(mon.items())))
ms = sorted(mon); amt = [mon[m] for m in ms]; price = [round(mon[m] / qty[m], 2) for m in ms]
print("AVG_PRICE", dict(zip(ms, price)))
hi, lo = amt[0], amt[-1]
print("RATIO axis0 %.3f" % (hi / lo), "RATIO axis3000 %.3f" % ((hi - 3000) / (lo - 3000)))
n = len(amt); mx = sum(amt) / n; my = sum(price) / n
r = sum((x - mx) * (y - my) for x, y in zip(amt, price)) / math.sqrt(sum((x - mx) ** 2 for x in amt) * sum((y - my) ** 2 for y in price))
print("PEARSON sales vs avg_price %.3f over %d points" % (r, n))
tot = sum(amt)
print("SHARES", {m: round(100 * mon[m] / tot, 1) for m in ms})
print("PIE slices 3; region shares", {k: round(100 * v / sum(reg.values()), 1) for k, v in sorted(reg.items())})
print("DROP Jan to Mar pct %.1f" % (100 * (hi - lo) / hi))
print("M1 truncated axis: bar ratio Jan/Mar axis0 %.3f, axis from 3000 %.3f" % (hi/lo, (hi-3000)/(lo-3000)))
print("M2 pie of months: shares sum", round(sum(round(100*mon[m]/tot,1) for m in ms),1), "of 100.0 after rounding to one decimal")
print("M4 one scale: Jan amount/price ratio %.1f ; price column height on 0-8000 axis %.2f pct of axis" % (amt[0]/price[0], 100*price[0]/8000))
print("M3 dual axis: Pearson %.3f from only %d points; Jan to Mar amount change %.1f pct, price change %.1f pct" % (r, n, 100*(amt[2]-amt[0])/amt[0], 100*(price[2]-price[0])/price[0]))
print("M5 categories: regions %d, months %d, products %d" % (len(reg), len(mon), len(set(x[2] for x in rows))))
print("M1b ratio of ratios %.2f" % (((hi-3000)/(lo-3000))/(hi/lo)))
print("S1 changes: Jan->Feb %d (%.1f pct), Feb->Mar %d (%.1f pct), Jan->Mar %d (%.1f pct)" % (amt[1]-amt[0], 100*(amt[1]-amt[0])/amt[0], amt[2]-amt[1], 100*(amt[2]-amt[1])/amt[1], amt[2]-amt[0], 100*(amt[2]-amt[0])/amt[0]))
print("S2 qty by month", {m: qty[m] for m in ms}, "total qty", sum(qty.values()))
bm = collections.OrderedDict()
for d, rg, p, q, a in rows: bm[(rg, d[:7])] = bm.get((rg, d[:7]), 0) + a
print("S3 region by month", {"%s %s" % k: v for k, v in sorted(bm.items())})
pr = collections.OrderedDict()
for d, rg, p, q, a in rows: pr[p] = pr.get(p, 0) + a
print("S4 product totals", dict(sorted(pr.items())), "shares", {k: round(100*v/tot,1) for k, v in sorted(pr.items())}, "rows per region", dict(collections.Counter(x[1] for x in rows)), "rows per product", dict(collections.Counter(x[2] for x in rows)))
