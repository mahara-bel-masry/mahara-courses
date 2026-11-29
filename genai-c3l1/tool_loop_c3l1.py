#!/usr/bin/env python3
"""C3 L1 lab: the tool-call loop, with a scripted stand-in model.

The model here is a SCRIPT (a list of canned assistant messages), not a real
model. What this proves is the loop around the model: send tools, read the
tool call, validate its arguments against the JSON schema, run the function,
send the result back, repeat, stop on a final answer or on a step cap.
It does not say anything about how well any real model picks tools.

Message shape: OpenAI Chat Completions style (assistant.tool_calls[],
role "tool" + tool_call_id), which the local llama.cpp server also speaks.
"""
import json
import sys
from jsonschema import Draft202012Validator

ORDERS = {"A-1001": {"status": "shipped", "items": 2},
          "A-1002": {"status": "preparing", "items": 1}}


def get_order_status(order_id: str) -> dict:
    if order_id not in ORDERS:
        raise KeyError(f"unknown order {order_id}")
    return {"order_id": order_id, **ORDERS[order_id]}


def add_numbers(a: int, b: int) -> dict:
    return {"sum": a + b}


REGISTRY = {
    "get_order_status": (get_order_status, {
        "type": "object",
        "properties": {"order_id": {"type": "string", "pattern": "^A-[0-9]{4}$"}},
        "required": ["order_id"], "additionalProperties": False}),
    "add_numbers": (add_numbers, {
        "type": "object",
        "properties": {"a": {"type": "integer"}, "b": {"type": "integer"}},
        "required": ["a", "b"], "additionalProperties": False}),
}
TOOLS = [{"type": "function", "function": {"name": n, "description": d, "parameters": s}}
         for (n, d), (_, s) in zip([("get_order_status", "Look up one order by id like A-1001."),
                                    ("add_numbers", "Add two integers.")],
                                   [REGISTRY["get_order_status"], REGISTRY["add_numbers"]])]

MAX_STEPS = 5


def call(i, name, args):
    return {"id": f"call_{i}", "type": "function",
            "function": {"name": name, "arguments": args if isinstance(args, str) else json.dumps(args)}}


def asst_tool(*calls):
    return {"role": "assistant", "content": None, "tool_calls": list(calls)}


def asst_final(text):
    return {"role": "assistant", "content": text}


def run_tool(tc):
    """Return (content_for_model, ok, note). Never raises: errors go back to the model."""
    name = tc["function"]["name"]
    if name not in REGISTRY:
        return json.dumps({"error": f"unknown tool {name}", "available": sorted(REGISTRY)}), False, "unknown_tool"
    fn, schema = REGISTRY[name]
    try:
        args = json.loads(tc["function"]["arguments"])
    except json.JSONDecodeError as e:
        return json.dumps({"error": f"arguments are not valid JSON: {e.msg}"}), False, "bad_json"
    errs = sorted(Draft202012Validator(schema).iter_errors(args), key=lambda e: list(e.path))
    if errs:
        return json.dumps({"error": "arguments do not match schema",
                           "details": [f"{'/'.join(map(str, e.path)) or '(root)'}: {e.message}" for e in errs]},
                          ensure_ascii=False), False, "schema_error"
    try:
        return json.dumps(fn(**args), ensure_ascii=False), True, "ok"
    except Exception as e:  # tool bug or bad input: report, do not crash the loop
        return json.dumps({"error": f"{type(e).__name__}: {e}"}), False, "tool_exception"


def loop(model, user, log):
    messages = [{"role": "system", "content": "Use the tools when needed."},
                {"role": "user", "content": user}]
    for step in range(1, MAX_STEPS + 1):
        reply = model(messages, TOOLS)
        messages.append(reply)
        calls = reply.get("tool_calls") or []
        if not calls:
            log(f"  step {step}: final answer: {reply['content']}")
            return "final", step
        for tc in calls:
            content, ok, note = run_tool(tc)
            log(f"  step {step}: call {tc['function']['name']}({tc['function']['arguments']}) -> {note}: {content}")
            messages.append({"role": "tool", "tool_call_id": tc["id"], "content": content})
    log(f"  stopped: step cap {MAX_STEPS} reached without a final answer")
    return "max_steps", MAX_STEPS


def scripted(replies):
    it = iter(replies)
    return lambda messages, tools: next(it)


SCENARIOS = [
    ("S1 one call then answer", "What is the status of order A-1001?",
     [asst_tool(call(1, "get_order_status", {"order_id": "A-1001"})),
      asst_final("Order A-1001 has shipped and has 2 items.")], "final"),
    ("S2 two calls in a row", "Add 17 and 25, then check order A-1002",
     [asst_tool(call(1, "add_numbers", {"a": 17, "b": 25})),
      asst_tool(call(2, "get_order_status", {"order_id": "A-1002"})),
      asst_final("The sum is 42, and order A-1002 is still being prepared.")], "final"),
    ("S3 wrong type, error fed back, model retries", "Add 3 and 4",
     [asst_tool(call(1, "add_numbers", {"a": "3", "b": 4})),
      asst_tool(call(2, "add_numbers", {"a": 3, "b": 4})),
      asst_final("The sum is 7.")], "final"),
    ("S4 unknown tool name", "What is the status of order A-1001?",
     [asst_tool(call(1, "get_order", {"order_id": "A-1001"})),
      asst_tool(call(2, "get_order_status", {"order_id": "A-1001"})),
      asst_final("Order A-1001 has shipped.")], "final"),
    ("S5 arguments are not valid JSON", "Add 1 and 2",
     [asst_tool(call(1, "add_numbers", '{"a": 1, "b": ')),
      asst_tool(call(2, "add_numbers", {"a": 1, "b": 2})),
      asst_final("The sum is 3.")], "final"),
    ("S6 tool raises (order does not exist)", "What is the status of order A-9999?",
     [asst_tool(call(1, "get_order_status", {"order_id": "A-9999"})),
      asst_final("There is no order A-9999.")], "final"),
    ("S7 id fails the pattern", "What is the status of order 1001?",
     [asst_tool(call(1, "get_order_status", {"order_id": "1001"})),
      asst_final("The order id must look like A- and four digits.")], "final"),
    ("S8 model never stops calling", "Add 1 and 1",
     [asst_tool(call(i, "add_numbers", {"a": 1, "b": 1})) for i in range(1, 9)], "max_steps"),
]

if __name__ == "__main__":
    out = open(sys.argv[1], "w", encoding="utf8") if len(sys.argv) > 1 else sys.stdout
    def log(s): out.write(s + "\n")
    import platform
    from importlib.metadata import version as _v
    log(f"C3 L1 tool loop lab | python {platform.python_version()} | jsonschema {_v("jsonschema")} | MAX_STEPS={MAX_STEPS}")
    log("model = scripted stand-in (canned replies), not a real model")
    passed = 0
    for name, user, replies, expect in SCENARIOS:
        log(f"{name}: user: {user}")
        status, steps = loop(scripted(replies), user, log)
        good = status == expect
        passed += good
        log(f"  result: {status} in {steps} step(s), expected {expect}: {'OK' if good else 'MISMATCH'}")
    log(f"RESULT {passed}/{len(SCENARIOS)} scenarios behaved as expected")
