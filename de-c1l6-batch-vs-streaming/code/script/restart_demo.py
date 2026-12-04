# Lesson 1.6: a streaming job that stops and starts again. Without a saved position it reads everything again.
import json
from common import versions
versions()
events = [json.loads(l) for l in open("run/events.jsonl")]
def run(events, start):
    return sum(e["qty"] * e["price"] for e in events[start:]), len(events[start:])
CRASH = 1200
first, n1 = run(events[:CRASH], 0)
print("first run read", n1, "events, total", first, "then stopped")
a, na = run(events, 0)
print("restart from the beginning: reads", na, "events, adds to the old total ->", first + a,
      "(real total is 952500)")
b, nb = run(events, CRASH)
print("restart from saved position", CRASH, ": reads", nb, "events, adds ->", first + b)
ids = {e["id"] for e in events}
print("distinct ids:", len(ids), "| events counted twice in the restart-from-beginning case:", CRASH)
