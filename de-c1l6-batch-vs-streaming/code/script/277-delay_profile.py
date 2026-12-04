# Lesson 1.6: how late are the events? Count the delays (arrival minus event time) in simulated seconds.
import json
from collections import Counter
from common import versions
versions()
events = [json.loads(l) for l in open("run/events.jsonl")]
delays = sorted(e["arrival"] - e["event_time"] for e in events)
print("events:", len(delays), "| smallest delay:", delays[0], "| largest delay:", delays[-1])
normal = [d for d in delays if d < 120]
print("delays under 120 s:", len(normal), "| largest of them:", normal[-1])
buckets = Counter()
for d in delays:
    buckets["under 11 s" if d < 11 else "120 to 219 s" if d < 220 else "220 to 319 s"] += 1
for name in ("under 11 s", "120 to 219 s", "220 to 319 s"):
    print(f"  {name}: {buckets[name]}")
for limit in (30, 120, 220, 330):
    print(f"events later than {limit} s: {sum(1 for d in delays if d > limit)}")
