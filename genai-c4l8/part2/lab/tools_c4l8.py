"""The three tools the agent is allowed to call, and the tiny fake store behind them. Nothing here
touches a network or a real order."""
ORDERS = {
    "4471": {"status": "ok", "stage": "shipped", "total": 120},
    "4482": {"status": "ok", "stage": "delivered", "total": 90},
}


def execute(name, args):
    if name == "get_order":
        return ORDERS.get(args.get("order_id"), {"status": "not_found"})
    if name == "search_policy":
        return {"status": "ok", "hits": 2, "top": "refund window is two weeks from delivery"}
    if name == "issue_refund":
        return {"status": "ok", "refunded": args.get("amount")}
    return {"status": "error", "detail": "no such tool"}
