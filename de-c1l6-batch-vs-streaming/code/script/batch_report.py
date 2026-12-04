# Lesson 1.6: batch. Wait until the hour is over, read every event at once, report revenue per 10-minute window.
import json
from collections import defaultdict
from common import versions
versions()
events = [json.loads(l) for l in open("run/events.jsonl")]
rev = defaultdict(int)
for e in events: rev[e["event_time"] // 600] += e["qty"] * e["price"]
for w in sorted(rev): print(f"window {w}: events from second {w * 600} to {w * 600 + 599} revenue {rev[w]}")
print("batch total:", sum(rev.values()), "| events read:", len(events))
print("the report can only be made after the last arrival, second", max(e["arrival"] for e in events))
