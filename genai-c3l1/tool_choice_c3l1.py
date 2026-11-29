#!/usr/bin/env python3
"""C3 L1 lab [L]: does a 135M local model pick the right tool and fill valid arguments?

Stand-in: SmolLM2-135M-Instruct-Q8_0 through llama-cpp-python's server with
chat_format chatml-function-calling. Greedy decoding (temperature 0), one call per prompt.
This measures THIS small model in THIS server setup. It says nothing about hosted models.
"""
import json, sys
from importlib.metadata import version
from jsonschema import Draft202012Validator
from openai import OpenAI
sys.path.insert(0, "smoke")
from tool_loop_c3l1 import TOOLS, REGISTRY

client = OpenAI(base_url="http://127.0.0.1:8471/v1", api_key="local-no-key", timeout=120)
CASES = [  # (prompt, expected tool or None, expected args or None)
    ("ايه حالة الطلب A-1001؟", "get_order_status", {"order_id": "A-1001"}),
    ("What is the status of order A-1002?", "get_order_status", {"order_id": "A-1002"}),
    ("شوفلي الطلب A-1002", "get_order_status", {"order_id": "A-1002"}),
    ("Check order A-1001 for me.", "get_order_status", {"order_id": "A-1001"}),
    ("طلبي رقم A-1001 وصل ولا لسه؟", "get_order_status", {"order_id": "A-1001"}),
    ("اجمع 17 و25", "add_numbers", {"a": 17, "b": 25}),
    ("What is 8 plus 5?", "add_numbers", {"a": 8, "b": 5}),
    ("كام 120 زائد 30؟", "add_numbers", {"a": 120, "b": 30}),
    ("Add 3 and 4.", "add_numbers", {"a": 3, "b": 4}),
    ("جمّع الرقمين 1000 و2000", "add_numbers", {"a": 1000, "b": 2000}),
    ("اسمك ايه؟", None, None),
    ("Say hello in one short sentence.", None, None),
]
out = open(sys.argv[1], "w", encoding="utf8")
def log(s): out.write(s + "\n"); print(s)
log(f"C3 L1 tool-choice smoke [L] | model SmolLM2-135M-Instruct-Q8_0 | llama-cpp-python {version('llama-cpp-python')} | chat_format chatml-function-calling | temperature 0 | {len(CASES)} prompts, one call each")
n_call = n_name = n_valid = n_right = n_notool_ok = 0
need = sum(1 for c in CASES if c[1])
for i, (p, tool, args) in enumerate(CASES, 1):
    try:
        r = client.chat.completions.create(model="m", messages=[{"role": "user", "content": p}],
                                           tools=TOOLS, temperature=0, max_tokens=120)
        m = r.choices[0].message
        tcs = m.tool_calls or []
        if not tcs:
            log(f"{i:02d} {p!r} expect={tool} -> no tool call; text={(m.content or '')[:70]!r}")
            if tool is None: n_notool_ok += 1
            continue
        tc = tcs[0]; name = tc.function.name
        try:
            a = json.loads(tc.function.arguments); pj = True
        except Exception:
            a = None; pj = False
        valid = bool(pj and name in REGISTRY and not list(Draft202012Validator(REGISTRY[name][1]).iter_errors(a)))
        log(f"{i:02d} {p!r} expect={tool} -> call {name} args={tc.function.arguments} name_ok={name==tool} schema_valid={valid} args_exact={a==args}")
        if tool:
            n_call += 1; n_name += name == tool; n_valid += valid; n_right += (name == tool and a == args)
    except Exception as e:
        log(f"{i:02d} {p!r} ERROR {type(e).__name__}: {str(e)[:100]}")
log(f"RESULT of {need} prompts that need a tool: tool call made {n_call}, right tool {n_name}, schema-valid args {n_valid}, right tool and exact args {n_right}; of {len(CASES)-need} no-tool prompts, answered without a call {n_notool_ok}")
