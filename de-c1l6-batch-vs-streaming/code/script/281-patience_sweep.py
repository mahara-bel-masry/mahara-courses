# Lesson 1.6: the trade-off. Same events, different patience before a window closes. Time is simulated seconds.
import json
from collections import defaultdict
from common import versions
versions()
WIN = 600
events = [json.loads(l) for l in open("run/events.jsonl")]
print("patience | dropped | revenue lost | seconds from window end to its result, windows 0 to 4")
for patience in (0, 30, 120, 220, 330):
    rev, closed, dropped, waits = defaultdict(int), set(), [], {}
    for e in events:
        now, w = e["arrival"], e["event_time"] // WIN
        if w in closed: dropped.append(e)
        else: rev[w] += e["qty"] * e["price"]
        for k in sorted(rev):
            if k not in closed and now >= (k + 1) * WIN + patience:
                closed.add(k); waits[k] = now - (k + 1) * WIN
    lost = sum(e["qty"] * e["price"] for e in dropped)
    print(f"{patience:8} | {len(dropped):7} | {lost:12} | {[waits[k] for k in range(5)]}")
