"""The local provider's planner for a task that takes several steps. It reads the whole message list:
the task, and every tool result so far. It proposes one tool call per step, or nothing when it thinks
the task is done. It is a stand-in for a model, and it is deliberately simple."""
import re
from provider_c4l8 import ToolCall

VAGUE = ["delivery", "delivery window", "window policy", "policy text", "delivery policy", "window"]


def propose(messages, tools):
    names = [t["name"] for t in tools]
    task = messages[0]["content"].lower()
    results = [m["content"] for m in messages
               if m["role"] == "tool" and not m["content"].startswith("rejected")]
    n = len(results)
    found = re.search(r"\b(\d{4})\b", task)
    order_id = found.group(1) if found else "4482"
    if "refund" in task:
        amount = 320 if "320" in task else 90
        if n == 0 and "get_order" in names:
            return ToolCall("get_order", {"order_id": order_id})
        if n == 1 and "search_policy" in names:
            return ToolCall("search_policy", {"query": "refund window", "top_k": 2})
        if n == 2 and "issue_refund" in names:
            return ToolCall("issue_refund", {"order_id": order_id, "amount": amount,
                                             "approval": "APR-7"})
        return None
    if "unclear" in task and "search_policy" in names and n < len(VAGUE):
        return ToolCall("search_policy", {"query": VAGUE[n], "top_k": 2})
    return None
