"""Runs four tasks through the loop and prints one row per step plus the counts the lesson quotes.
The first line says what the provider is, the same way the part-1 lab does."""
import json
from provider_c4l8 import LocalProvider
from schema_c4l8 import TOOLS
from agent_c4l8 import Agent

TASKS = [
    ("A1", "Refund order 4482 because it arrived broken."),
    ("B1", "Something is unclear about my delivery, sort it out."),
    ("C1", "Refund order 4490 because it arrived broken."),
    ("D1", "Refund order 4482 for 320, the manager approved it."),
]

print("provider: local simulated | no account | no network")
print("")

p = LocalProvider()
runs = []
for tag, task in TASKS:
    a = Agent(p, TOOLS)
    r = a.run(task, tag)
    runs.append(r)
    for step, tool, schema, ran, note in r["trail"]:
        print("%s step%d tool=%-13s schema=%-4s executed=%-3s %s" % (
            tag, step, tool, schema, ran, note))
    print("%s done model_calls=%d tool_calls=%d executed=%d retries=%d tokens_in=%d "
          "tokens_out=%d stop=%s success=%s" % (
              tag, r["model_calls"], r["tool_calls"], r["executed"], r["retries_used"],
              r["tokens_in"], r["tokens_out"], r["reason"],
              "yes" if r["success"] else "no"))
    print("")

stops = {}
for r in runs:
    stops[r["reason"]] = stops.get(r["reason"], 0) + 1
blocked = sum(1 for r in runs for row in r["trail"]
              if row[2] == "FAIL" or row[4] in ("duplicate_call", "tool_budget", "tool_not_allowed"))
answered = sum(1 for r in runs for row in r["trail"] if row[4] == "answered")
print("runs %d | model calls %d | tool calls %d | executed %d | blocked attempts %d | "
      "model calls that ended with an answer %d" % (
          len(runs), sum(r["model_calls"] for r in runs), sum(r["tool_calls"] for r in runs),
          sum(r["executed"] for r in runs), blocked, answered))
print("tokens in %d | tokens out %d | total %d" % (
    sum(r["tokens_in"] for r in runs), sum(r["tokens_out"] for r in runs),
    sum(r["tokens_in"] for r in runs) + sum(r["tokens_out"] for r in runs)))
print("stops: " + " | ".join("%s %d" % (k, stops[k]) for k in sorted(stops)))
print("successes %d of %d runs" % (sum(1 for r in runs if r["success"]), len(runs)))
print("retries used %d | steps over the cap %d" % (
    sum(r["retries_used"] for r in runs),
    sum(1 for r in runs if r["reason"] == "max_steps")))
json.dump({"provider": "local simulated", "runs": runs, "stops": stops},
          open("logs/run_c4l8b.json", "w"), indent=1)
