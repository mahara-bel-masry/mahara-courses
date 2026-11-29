import importlib.metadata as md
import json
from typing import TypedDict
from langgraph.graph import StateGraph, START, END
from langgraph.checkpoint.memory import InMemorySaver
from langgraph.types import interrupt, Command

LIMIT = 100
LEDGER = []
AUDIT = []


def audit(case, event, **kw):
    AUDIT.append({"seq": len(AUDIT) + 1, "case": case, "event": event, **kw})


class State(TypedDict):
    case: str
    amount: int
    needs_approval: bool
    decision: dict
    outcome: str


def propose(state: State) -> dict:
    need = state["amount"] > LIMIT
    audit(state["case"], "proposed", action="refund", amount=state["amount"], needs_approval=need)
    return {"needs_approval": need}


def route(state: State) -> str:
    return "approval" if state["needs_approval"] else "execute"


def approval(state: State) -> dict:
    d = interrupt({"action": "refund", "amount": state["amount"], "question": "approve?"})
    return {"decision": d}


def after(state: State) -> str:
    return "execute" if state["decision"].get("approved") is True else "cancel"


def execute(state: State) -> dict:
    LEDGER.append({"case": state["case"], "refund": state["amount"]})
    by = state.get("decision", {}).get("by", "policy")
    audit(state["case"], "executed", amount=state["amount"], by=by)
    return {"outcome": "EXECUTED"}


def cancel(state: State) -> dict:
    d = state["decision"]
    audit(state["case"], "rejected", amount=state["amount"], by=d.get("by"), note=d.get("note"))
    return {"outcome": "BLOCKED"}


g = StateGraph(State)
for n, f in [("propose", propose), ("approval", approval), ("execute", execute), ("cancel", cancel)]:
    g.add_node(n, f)
g.add_edge(START, "propose")
g.add_conditional_edges("propose", route, {"approval": "approval", "execute": "execute"})
g.add_conditional_edges("approval", after, {"execute": "execute", "cancel": "cancel"})
g.add_edge("execute", END)
g.add_edge("cancel", END)
app = g.compile(checkpointer=InMemorySaver())


def run(case, amount, resume):
    cfg = {"configurable": {"thread_id": case}}
    r = app.invoke({"case": case, "amount": amount}, cfg)
    paused = "__interrupt__" in r
    line = f"{case}: amount {amount} paused={paused} ledger={len(LEDGER)}"
    if paused and resume is not None:
        r = app.invoke(Command(resume=resume), cfg)
        line += f" after resume ledger={len(LEDGER)}"
    out = r.get("outcome", "BLOCKED")
    if paused and resume is None:
        out = "BLOCKED (waiting for approval)"
    print(line + f" outcome={out}")


print("langgraph", md.version("langgraph"), "limit", LIMIT)
run("c1", 50, None)
run("c2", 250, {"approved": True, "by": "sara", "note": "ok"})
run("c3", 400, {"approved": False, "by": "sara", "note": "wrong customer"})
run("c4", 300, None)
print("ledger", json.dumps(LEDGER))
print("audit")
for a in AUDIT:
    print(json.dumps(a, ensure_ascii=False))
