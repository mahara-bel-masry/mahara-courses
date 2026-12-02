"""Arithmetic only. Multipliers are copied from two documentation pages opened 1 Dec 2026 (see the fetch files):
write 1.25x (5-minute or 30-minute lifetime), write 2x (Claude 1-hour option), read 0.1x.
Cost is in units of the ordinary input cost of the shared prefix. No prices, no billing, no output tokens."""
import sys
READ = 0.1
def no_cache(k): return float(k)
def cached(k, write): return write + READ * (k - 1)
def breakeven(write):
    k = 1
    while cached(k, write) >= no_cache(k): k += 1
    return k
def hits(gaps_min, lifetime_min):
    """first request writes; every next request is a hit only if the gap since the previous request is within the lifetime (each use refreshes it)"""
    return sum(1 for g in gaps_min if g <= lifetime_min)
def main():
    out = open(sys.argv[1], "w", encoding="utf8")
    def log(s=""): out.write(s + "\n"); print(s)
    log(f"read multiplier {READ} | unit = ordinary input cost of the shared prefix")
    for w in (1.25, 2.0):
        log(f"write multiplier {w}: first k where the cache is cheaper = {breakeven(w)}")
        for k in (1, 2, 3, 5, 10, 50, 100):
            log(f"  k={k}: no cache {no_cache(k):.2f} | with cache {cached(k, w):.2f} | saving {no_cache(k) - cached(k, w):+.2f}")
    log("limit as k grows: cost per request tends to the read multiplier")
    for w in (1.25, 2.0):
        log(f"  write {w}: k=1000 gives {cached(1000, w) / 1000:.4f} per request")
    log("prefix that changes every request (a timestamp at the start): every request writes, no read")
    for k in (1, 10, 100):
        log(f"  k={k}: no cache {no_cache(k):.2f} | with cache and changing prefix {1.25 * k:.2f} | extra cost {1.25 * k - no_cache(k):.2f}")
    log("gaps between requests, in minutes, against a lifetime of 5 minutes (refreshed on each use)")
    cases = {"steady, every 2 min": [2] * 9, "every 4 min": [4] * 9, "every 6 min": [6] * 9, "two bursts of 5 with a 20 min pause": [1, 1, 1, 1, 20, 1, 1, 1, 1]}
    for name, gaps in cases.items():
        h = hits(gaps, 5); k = len(gaps) + 1; w = k - h
        cost = w * 1.25 + h * READ
        log(f"  {name}: {k} requests | writes {w} | reads {h} | cost {cost:.2f} vs no cache {no_cache(k):.2f}")
main()
