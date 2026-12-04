# Lesson 1.8: print the map, check that every edge points at a known node, and write it as a Mermaid file.
from common import versions
from flowdef import NODES, EDGES
versions()
print("nodes:", len(NODES), "| edges:", len(EDGES))
bad = [e for e in EDGES if e[0] not in NODES or e[1] not in NODES]
print("edges that point at an unknown node:", len(bad))
for kind in ("source", "raw table", "clean table", "served table", "reader"):
    print(f"{kind:12}:", ", ".join(n for n, k in NODES.items() if k == kind))
for step in ("load_raw", "clean", "serve", "read"):
    print(f"step {step}:")
    for a, b, s in EDGES:
        if s == step: print(f"  {a} -> {b}")
nodes_without_input = [n for n in NODES if NODES[n] != "source" and not any(b == n for a, b, s in EDGES)]
nodes_without_output = [n for n in NODES if NODES[n] not in ("reader",) and not any(a == n for a, b, s in EDGES)]
print("non-source nodes with no incoming edge:", nodes_without_input)
print("nodes with no outgoing edge, other than the reader:", nodes_without_output)
with open("run/flow.mmd", "w") as f:
    f.write("flowchart LR\n")
    for a, b, s in EDGES: f.write(f"  {a.replace('.', '_')} -->|{s}| {b.replace('.', '_')}\n")
print("wrote run/flow.mmd with", len(EDGES) + 1, "lines")
