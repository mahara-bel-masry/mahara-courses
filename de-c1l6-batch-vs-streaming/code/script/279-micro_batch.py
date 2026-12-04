# Lesson 1.6: micro-batch. Cut the arrival order into batches of 100 events and run the batch code on each.
import json
from collections import defaultdict
from common import versions
versions()
events = [json.loads(l) for l in open("run/events.jsonl")]
state, size = defaultdict(int), 100
for b in range(0, len(events), size):
    for e in events[b:b + size]: state[e["event_time"] // 600] += e["qty"] * e["price"]
    if b // size in (0, 1, 29):
        print("after batch", b // size + 1, "of", len(events) // size, "| events so far", b + size,
              "| total so far", sum(state.values()))
print("micro-batch final total:", sum(state.values()), "| per window:", dict(sorted(state.items())))
