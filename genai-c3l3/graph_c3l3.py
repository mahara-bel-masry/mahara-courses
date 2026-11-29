import importlib.metadata as md
import sys
from typing import TypedDict
from langgraph.graph import StateGraph, START, END

MAX_TRIES = 3


class State(TypedDict):
    question: str
    route: str
    tries: int
    answer: str


def classify(state: State) -> dict:
    route = "math" if "add" in state["question"].lower() else "order"
    return {"route": route, "tries": 0}


def do_math(state: State) -> dict:
    return {"answer": "42", "tries": state["tries"] + 1}


def do_order(state: State) -> dict:
    return {"answer": "", "tries": state["tries"] + 1}


def pick(state: State) -> str:
    return state["route"]


def check(state: State) -> str:
    if state["answer"]:
        return "done"
    if state["tries"] >= MAX_TRIES:
        return "give_up"
    return "retry"


def give_up(state: State) -> dict:
    return {"answer": "stopped after %d tries" % state["tries"]}


g = StateGraph(State)
g.add_node("classify", classify)
g.add_node("math", do_math)
g.add_node("order", do_order)
g.add_node("give_up", give_up)
g.add_edge(START, "classify")
g.add_conditional_edges("classify", pick, {"math": "math", "order": "order"})
g.add_conditional_edges("math", check, {"done": END, "retry": "math", "give_up": "give_up"})
g.add_conditional_edges("order", check, {"done": END, "retry": "order", "give_up": "give_up"})
g.add_edge("give_up", END)
app = g.compile()

print("langgraph", md.version("langgraph"), "| python", sys.version.split()[0])
for q in ["Add 17 and 25", "Status of order A-1001"]:
    print("Q:", q)
    for step in app.stream({"question": q, "route": "", "tries": 0, "answer": ""}, stream_mode="updates"):
        print("  update:", step)
    print("  final:", app.invoke({"question": q, "route": "", "tries": 0, "answer": ""}))

# scenario 3: no stop condition, the recursion limit is the only brake
from langgraph.errors import GraphRecursionError

h = StateGraph(State)
h.add_node("order", do_order)
h.add_edge(START, "order")
h.add_edge("order", "order")
loop = h.compile()
print("Q: loop with no stop condition, recursion_limit 5")
try:
    loop.invoke({"question": "x", "route": "order", "tries": 0, "answer": ""}, {"recursion_limit": 5})
except GraphRecursionError as e:
    print("  raised GraphRecursionError:", str(e).split("\n")[0][:160])
