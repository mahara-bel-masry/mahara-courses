"""Arithmetic only. The usage example, the helper and the break-even formula are copied from the
    OpenAI Prompt caching page opened 1 Dec 2026.
Prices here are the page's own example prices (input $1 per million, cached input $0.10 per
    million), not a real price list."""
import sys
def input_cost(input_tokens, cached, written_30m, written_12h, price=1.0, read=0.1, w30=1.25,
    w12=2.5):
    ordinary = input_tokens - cached - written_30m - written_12h
    weighted = ordinary + cached * read + written_30m * w30 + written_12h * w12
    return ordinary, weighted * price / 1_000_000
def breakeven_length(M, N, w, r=0.1):
"""page formula: L = M * (r + (w - r) / N), the uncached prefix length that costs the same as a
    cached prefix padded to M tokens, reused N times"""
    return M * (r + (w - r) / N)
def main():
    out = open(sys.argv[1], "w", encoding="utf8")
    def log(s=""): out.write(s + "\n"); print(s)
    ordinary, cost = input_cost(12000, 4000, 3000, 4000)
    log(f"page usage example: input_tokens 12000 | cached 4000 | 30m writes 3000 | 12h writes 4000")
log(f"ordinary input tokens {ordinary} | weighted tokens {ordinary + 4000 * 0.1 + 3000 * 1.25 + 4000
    * 2.5:.0f} | input cost ${cost:.5f}")
    assert abs(cost - 0.01515) < 1e-12
    log("same request with no cache at all: 12000 tokens, cost $%.5f" % (12000 / 1_000_000))
    log("break-even number of requests for one shared prefix, read 0.1:")
    for w in (1.25, 2.0, 2.5):
        k = 1
        while w + 0.1 * (k - 1) >= k: k += 1
        log(f"  write {w}: cache is cheaper from k={k}")
    log("page formula, padded prefix M=1024, 30-minute write 1.25:")
    for N in (1, 2, 10, 100):
        log(f"  N={N}: break-even length {breakeven_length(1024, N, 1.25):.1f} tokens")
    log("check: 102.4 + 1177.6/N at N=10 gives %.1f" % (102.4 + 1177.6 / 10))
main()
