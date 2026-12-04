# Lesson 1.6: which events are dropped for each patience, and where each one sits inside its window.
import json
from collections import defaultdict
from common import versions
versions()
WIN = 600
events = [json.loads(l) for l in open("run/events.jsonl")]
for patience in (30, 120, 220, 221):
    rev, closed, dropped = defaultdict(int), set(), []
    for e in events:
        now, w = e["arrival"], e["event_time"] // WIN
        if w in closed: dropped.append(e)
        else: rev[w] += e["qty"] * e["price"]
        for k in sorted(rev):
            if k not in closed and now >= (k + 1) * WIN + patience: closed.add(k)
    print(f"patience {patience}: dropped {len(dropped)}")
    for e in dropped[:6]:
        print(f"   id {e['id']} window {e['event_time'] // WIN} second in window {e['event_time'] % WIN}"
              f" delay {e['arrival'] - e['event_time']}")
print("all events with delay 220 under patience 120: id, window, second in window, dropped?")
rev, closed, dropped_ids = defaultdict(int), set(), set()
for e in events:
    now, w = e["arrival"], e["event_time"] // WIN
    if w in closed: dropped_ids.add(e["id"])
    else: rev[w] += e["qty"] * e["price"]
    for k in sorted(rev):
        if k not in closed and now >= (k + 1) * WIN + 120: closed.add(k)
for e in sorted((e for e in events if e["arrival"] - e["event_time"] == 220), key=lambda e: e["event_time"]):
    w, sec = e["event_time"] // WIN, e["event_time"] % WIN
    print(f"   id {e['id']:4} window {w} second {sec:3} dropped {e['id'] in dropped_ids}")
