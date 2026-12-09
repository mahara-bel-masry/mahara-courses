"""The local provider's planner: it reads the last user message and proposes one tool call, the way a
model would. It is deliberately simple and deliberately declared as a stand-in."""


def propose(text, tools):
    from provider_c4l8 import ToolCall
    low = text.lower()
    names = [t["name"] for t in tools]
    if "refund" in low and "issue_refund" in names:
        return ToolCall("issue_refund", {"order_id": "4482", "amount": 90, "approval": "APR-1"})
    if "policy" in low and "search_policy" in names:
        return ToolCall("search_policy", {"query": "delivery window", "top_k": 2})
    if "order" in low and "get_order" in names:
        return ToolCall("get_order", {"order_id": "4471"})
    return None
