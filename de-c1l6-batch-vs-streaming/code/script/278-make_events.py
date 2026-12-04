# Lesson 1.6: invent 3000 order events (one hour of a made-up shop): an event time and an arrival time each.
import json, os
from common import versions
versions()
N = 3000
PRODUCTS = [("BAG", 150), ("MOUSE", 250), ("LAMP", 180), ("NOTE", 35), ("PEN", 20)]
os.makedirs("run", exist_ok=True)
events = []
for i in range(1, N + 1):
    p, price = PRODUCTS[(i * 7) % 5]
    t = (i * 71) % 3600                      # event time: second inside the hour
    delay = 2 + (i * 13) % 9                 # normal delay 2 to 10 seconds
    if i % 100 == 0: delay = 120 + (i * 7) % 200   # every 100th event is late: 120 or 220 s
    q = 1 + (i * 3) % 4
    events.append({"id": i, "event_time": t, "arrival": t + delay, "product": p, "qty": q, "price": price})
events.sort(key=lambda e: (e["arrival"], e["id"]))   # the stream order is arrival order
with open("run/events.jsonl", "w") as f:
    for e in events: f.write(json.dumps(e) + "\n")
late = [e for e in events if e["arrival"] - e["event_time"] >= 120]
print("events:", len(events), "| late events (delay 120 s or more):", len(late))
print("first three in arrival order:", [(e["id"], e["event_time"], e["arrival"]) for e in events[:3]])
print("total revenue of all events:", sum(e["qty"] * e["price"] for e in events))
