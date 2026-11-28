#!/usr/bin/env python3
"""C1 L3 lab: compute a full context budget BEFORE the answer.

Counts every component of a real request with tiktoken, prints a budget table,
then shows an overflow case and the cut that makes it fit.

Run:  venv312/bin/python smoke/context_budget_l3.py | tee logs/smoke-context-budget-l3.log
"""
import json
import sys

import tiktoken

WINDOW = 8192          # small local model window (SmolLM2 135M), tokens
RESERVE_ANSWER = 700   # tokens kept for the answer
SAFETY = 0.10          # 10% of window kept as a safety margin

SYSTEM = (
    "انت مساعد دعم فني لمتجر مصري. جاوب بالمصري في اقل من 120 كلمة. "
    "لو المعلومة مش في المستندات قول مش متأكد واسأل سؤال واحد. "
    "ممنوع تخترع ارقام او مواعيد. استخدم الادوات لما تحتاج بيانات حساب."
)

TOOLS = json.dumps(
    {
        "name": "get_order",
        "description": "get one order by id",
        "parameters": {
            "type": "object",
            "properties": {"order_id": {"type": "string"}},
            "required": ["order_id"],
        },
    },
    ensure_ascii=False,
)

HISTORY = [
    ("user", "عايز اعرف الشحن وصل فين"),
    ("assistant", "ابعتلي رقم الاوردر وانا اشوف"),
    ("user", "الاوردر رقم A-1042"),
    ("assistant", "الاوردر A-1042 اتشحن امبارح من المخزن"),
    ("user", "وهيوصل امتى"),
    ("assistant", "المدة المتوقعة من يوم لثلاثة ايام عمل"),
]

DOC = (
    "سياسة الاستبدال: تقدر تستبدل المنتج في خلال 14 يوم من الاستلام بشرط ان العلبة "
    "مفتوحة والمنتج بحالته. الاستبدال بيتم في اقرب فرع او بمناديب الشحن. "
    "الشحن المجاني للاوردرات فوق 750 جنيه، وغير كده 45 جنيه. "
    "الارجاع بياخد من 5 لـ 7 ايام عمل بعد وصول المنتج للمخزن."
)

QUESTION = "لو استلمت المنتج النهاردة ومش عاجبني، اخر يوم اقدر استبدله امتى؟"


def count(enc, text):
    return len(enc.encode(text))


def build_docs(n):
    return [f"[doc {i + 1}] {DOC}" for i in range(n)]


def budget(enc, n_docs, history_turns):
    docs = build_docs(n_docs)
    parts = {
        "system": count(enc, SYSTEM),
        "tools": count(enc, TOOLS),
        "history": sum(count(enc, t) for _, t in history_turns),
        "docs": sum(count(enc, d) for d in docs),
        "question": count(enc, QUESTION),
    }
    used = sum(parts.values())
    margin = int(WINDOW * SAFETY)
    left = WINDOW - used - RESERVE_ANSWER - margin
    return parts, used, margin, left


def show(name, parts, used, margin, left):
    print(f"== {name} ==")
    for k, v in parts.items():
        print(f"{k:>10}: {v:>6} tokens")
    print(f"{'used':>10}: {used:>6} tokens")
    print(f"{'reserve':>10}: {RESERVE_ANSWER:>6} tokens (answer)")
    print(f"{'margin':>10}: {margin:>6} tokens ({int(SAFETY * 100)}% of {WINDOW})")
    print(f"{'left':>10}: {left:>6} tokens")
    print("verdict:", "FITS" if left >= 0 else "OVERFLOW by " + str(-left))
    print()


def main():
    print("tiktoken", tiktoken.__version__, "| python", sys.version.split()[0])
    for enc_name in ("o200k_base", "cl100k_base"):
        enc = tiktoken.get_encoding(enc_name)
        print(f"--- encoding {enc_name} ---")
        show("A: 10 docs, 6 history turns", *budget(enc, 10, HISTORY))
        parts, used, margin, left = budget(enc, 40, HISTORY)
        show("B: 40 docs (overflow case)", parts, used, margin, left)
        trimmed = HISTORY[-2:]
        parts2, used2, margin2, left2 = budget(enc, 10, trimmed)
        show("C: 40 docs cut to top 10 + last 2 turns", parts2, used2, margin2, left2)
    print("NOTE: counts are tiktoken encodings of the exact strings in this file;")
    print("the window number 8192 belongs to the local small model, not to a hosted one.")


if __name__ == "__main__":
    main()
