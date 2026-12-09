"""Runs a request list through the provider seam, validates every tool call against the schema, and
prints one row per request plus the counts the lesson quotes. The first line it prints says what the
provider is, so the log itself carries the fact that nothing here is a real model."""
import json
from provider_c4l8 import LocalProvider
from schema_c4l8 import TOOLS, validate_args

SYSTEM = "You are the support assistant. Use a tool when the answer needs store data."

REQUESTS = [
    ("U1", "Where is my order 4471?"),
    ("U2", "What is the policy on delivery windows?"),
    ("U3", "Please refund order 4482, it arrived broken."),
    ("U4", "Hello, are you there?"),
]

BAD_CALLS = [
    ("V1", "get_order", {"order_id": "44 seventy one"}),
    ("V2", "get_order", {"order_id": "4471", "customer_id": "C-202"}),
    ("V3", "search_policy", {"query": "ok", "top_k": 9}),
    ("V4", "issue_refund", {"order_id": "4482", "amount": 90}),
    ("V5", "issue_refund", {"order_id": "4482", "amount": 320, "approval": "APR-1"}),
    ("V6", "drop_table", {"name": "orders"}),
]


def fmt_args(args):
    return ",".join("%s=%s" % (k, args[k]) for k in sorted(args))


print("provider: local simulated | no account | no network")
print("")

p = LocalProvider()
rows, tin, tout = [], 0, 0
for rid, text in REQUESTS:
    r = p.complete(SYSTEM, [{"role": "user", "content": text}], TOOLS)
    tin += r.usage.tokens_in
    tout += r.usage.tokens_out
    call = r.tool_calls[0] if r.tool_calls else None
    ok, problems = validate_args(call.name, call.arguments) if call else (True, [])
    rows.append({"id": rid, "request": text, "tool": call.name if call else "-",
                 "args": call.arguments if call else {}, "valid": ok, "problems": problems,
                 "tokens_in": r.usage.tokens_in, "tokens_out": r.usage.tokens_out})
    print('%s request="%s" tool=%-13s args=%s schema=%-4s tokens_in=%-3d tokens_out=%-3d %s' % (
        rid, text, rows[-1]["tool"], fmt_args(rows[-1]["args"]) or "-",
        "ok" if ok else "FAIL", r.usage.tokens_in, r.usage.tokens_out, ",".join(problems)))

print("")
bad_rows = []
for rid, name, args in BAD_CALLS:
    ok, problems = validate_args(name, args)
    bad_rows.append({"id": rid, "tool": name, "args": args, "valid": ok, "problems": problems})
    print("%s tool=%-13s args=%-46s schema=%-4s %s" % (
        rid, name, fmt_args(args), "ok" if ok else "FAIL", ",".join(problems)))

print("")
calls = [r for r in rows if r["tool"] != "-"]
print("requests %d | tool calls %d | answered without a tool %d" % (
    len(rows), len(calls), len(rows) - len(calls)))
print("tokens in %d | tokens out %d | total %d" % (tin, tout, tin + tout))
print("schema failures in the simulated planner's calls %d of %d" % (
    sum(1 for r in rows if not r["valid"]), len(calls)))
print("hand-made bad calls refused %d of %d" % (
    sum(1 for r in bad_rows if not r["valid"]), len(bad_rows)))
json.dump({"provider": "local simulated", "rows": rows, "bad": bad_rows,
           "tokens_in": tin, "tokens_out": tout},
          open("logs/run_c4l8.json", "w"), indent=1)
