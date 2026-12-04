# Lesson 1.6: the same events grouped by event time and by arrival time. 10-minute windows, simulated seconds.
import json
from collections import defaultdict
from common import versions
versions()
WIN = 600
events = [json.loads(l) for l in open("run/events.jsonl")]
by_event, by_arrival = defaultdict(int), defaultdict(int)
count_event, count_arrival = defaultdict(int), defaultdict(int)
for e in events:
    r = e["qty"] * e["price"]
    by_event[e["event_time"] // WIN] += r
    by_arrival[e["arrival"] // WIN] += r
    count_event[e["event_time"] // WIN] += 1
    count_arrival[e["arrival"] // WIN] += 1
print("window | events by event time | events by arrival | revenue by event time | revenue by arrival")
for k in range(7):
    print(f"{k:6} | {count_event[k]:20} | {count_arrival[k]:17} | {by_event[k]:21} | {by_arrival[k]:18}")
moved = sum(1 for e in events if e["event_time"] // WIN != e["arrival"] // WIN)
print("events that land in a different window by arrival:", moved)
print("totals:", sum(by_event.values()), sum(by_arrival.values()))
