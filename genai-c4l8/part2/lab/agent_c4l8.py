"""The loop, and the only place that decides whether a tool call runs. Every rule that stops the run
lives here, in one list: the step cap, the call budget, the allow-list, the schema check, the duplicate
check, and the stop on a tool result that says the thing was not found."""
import json
from schema_c4l8 import validate_args
from tools_c4l8 import execute

SYSTEM = ("You are the support assistant. Use a tool when the answer needs store data. "
          "One tool call per step.")


class Agent:
    def __init__(self, provider, tools, max_steps=4, max_tool_calls=4, retries=1):
        self.provider = provider
        self.tools = tools
        self.max_steps = max_steps
        self.max_tool_calls = max_tool_calls
        self.retries = retries
        self.allowed = [t["name"] for t in tools]

    def run(self, task, tag=""):
        trail, messages = [], [{"role": "user", "content": task}]
        seen, model_calls, tool_calls, executed, used_retries = set(), 0, 0, 0, 0
        tokens_in = tokens_out = 0
        reason = "no_step"
        for step in range(1, self.max_steps + 1):
            r = self.provider.complete(SYSTEM, messages, self.tools)
            model_calls += 1
            tokens_in += r.usage.tokens_in
            tokens_out += r.usage.tokens_out
            if not r.tool_calls:
                trail.append([step, "-", "-", "no", "answered"])
                reason = "answered"
                break
            call = r.tool_calls[0]
            if call.name not in self.allowed:
                trail.append([step, call.name, "-", "no", "tool_not_allowed"])
                reason = "tool_not_allowed"
                break
            ok, problems = validate_args(call.name, call.arguments)
            if not ok:
                trail.append([step, call.name, "FAIL", "no", ",".join(problems)])
                if used_retries < self.retries:
                    used_retries += 1
                    messages.append({"role": "tool",
                                     "content": "rejected: " + "; ".join(problems)})
                    continue
                reason = "invalid_args"
                break
            key = call.name + json.dumps(call.arguments, sort_keys=True)
            if key in seen:
                trail.append([step, call.name, "ok", "no", "duplicate_call"])
                reason = "duplicate_call"
                break
            if tool_calls >= self.max_tool_calls:
                trail.append([step, call.name, "ok", "no", "tool_budget"])
                reason = "tool_budget"
                break
            result = execute(call.name, call.arguments)
            tool_calls += 1
            executed += 1
            seen.add(key)
            messages.append({"role": "tool", "content": json.dumps(result, sort_keys=True)})
            trail.append([step, call.name, "ok", "yes", result.get("status")])
            if result.get("status") == "not_found":
                reason = "tool_error"
                break
        else:
            reason = "max_steps"
        success = reason == "answered" and executed > 0
        return {"tag": tag, "task": task, "model_calls": model_calls, "tool_calls": tool_calls,
                "executed": executed, "retries_used": used_retries, "reason": reason,
                "success": success, "tokens_in": tokens_in, "tokens_out": tokens_out, "trail": trail}
