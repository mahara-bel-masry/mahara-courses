# Lesson 1.6: streaming. Read events one at a time in arrival order. A 10-minute window closes when the clock
# passes its end plus 30 s of patience. An event arriving after its window closed is counted as dropped.
import json
from collections import defaultdict
from common import versions
versions()
WIN, PATIENCE = 600, 30
events = [json.loads(l) for l in open("run/events.jsonl")]
rev, closed, dropped, emitted = defaultdict(int), set(), [], []
for e in events:
    now = e["arrival"]                       # simulated clock = arrival time of the event being read
    w = e["event_time"] // WIN
    if w in closed: dropped.append(e["id"])
    else: rev[w] += e["qty"] * e["price"]
    for k in sorted(rev):
        if k not in closed and now >= (k + 1) * WIN + PATIENCE:
            closed.add(k); emitted.append(k); print(f"clock {now}: window {k} closed with revenue {rev[k]}")
for k in sorted(rev):
    if k not in closed: closed.add(k); print(f"end of input: window {k} closed with revenue {rev[k]}")
print("stream total:", sum(rev.values()), "| dropped as late:", len(dropped), "| first dropped ids:", dropped[:5])
print("dropped revenue:", sum(e["qty"] * e["price"] for e in events if e["id"] in set(dropped)))
byid = {e["id"]: e for e in events}
rows = [(i, byid[i]["event_time"], byid[i]["arrival"]) for i in dropped]
print("dropped events (id, event_time, arrival):", rows)
late = [e for e in events if e["arrival"] - e["event_time"] >= 120]
print("events with delay 120 s or more:", len(late), "| of them counted anyway:", len(late) - len(dropped))
