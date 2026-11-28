#!/usr/bin/env python3
"""C1 L6 lab: force valid JSON out of a model, and handle the invalid answers.

Local llama.cpp OpenAI-compatible server (SmolLM2-135M-Instruct-Q8_0).
The model is a stand-in: what it proves is the pipeline (schema + repair loop),
not how often a production model returns valid JSON.

Configs:
  A  instruction only, no response_format
  B  instruction + response_format json_object
  C  B + the schema spelled out + one example

Usage: json_schema_l6.py A B C     run configs, append run lines to the log
       json_schema_l6.py --summarize   append per-config summaries and RESULT
"""
import json
import re
import sys
from typing import Literal

from openai import OpenAI
from pydantic import BaseModel, Field, ValidationError

LOG = "logs/smoke-json-l6.log"
MODEL = "models/SmolLM2-135M-Instruct-Q8_0.gguf"
RUNS = 10
MAX_ATTEMPTS = 2

PRODUCT = ("شاحن سريع 65 واط، سعره 850 جنيه مصري، متوفر في المخزن، "
           "مناسب للموبايل واللابتوب، وضمان سنة.")


class Product(BaseModel):
    name: str = Field(min_length=2, max_length=80)
    price: float = Field(gt=0)
    currency: Literal["EGP", "USD"]
    in_stock: bool
    tags: list[str] = Field(min_length=1, max_length=5)


KEYS = "name (نص), price (رقم أكبر من صفر), currency (EGP أو USD), in_stock (true/false), tags (لستة نصوص)"
BASE = f"حوّل بيانات المنتج دي لـ JSON بالمفاتيح: {KEYS}.\nالمنتج: {PRODUCT}"
STRICT = BASE + "\nرجّع JSON صحيح بس، من غير أي كلام قبله أو بعده."
EXAMPLE = ('\nمثال للشكل المطلوب:\n{"name": "كابل USB-C", "price": 120, "currency": "EGP", '
           '"in_stock": true, "tags": ["كابل", "شحن"]}')

PROMPTS = {"A": BASE, "B": STRICT, "C": STRICT + EXAMPLE}
USE_FORMAT = {"A": False, "B": True, "C": True}

client = OpenAI(base_url="http://127.0.0.1:8471/v1", api_key="local-no-key",
                timeout=60, max_retries=0)


def ask(prompt, json_mode):
    kw = {"response_format": {"type": "json_object"}} if json_mode else {}
    r = client.chat.completions.create(model=MODEL, temperature=1.0, max_tokens=90,
                                       messages=[{"role": "user", "content": prompt}], **kw)
    return r.choices[0].message.content or ""


def validate(text):
    """Return (ok, error). Error is a short, single-line reason."""
    try:
        obj = json.loads(text)
    except json.JSONDecodeError as e:
        return False, f"parse: {e.msg} at {e.pos}"
    try:
        Product.model_validate(obj)
    except ValidationError as e:
        first = e.errors()[0]
        return False, f"schema: {'.'.join(str(x) for x in first['loc'])} {first['type']}"
    return True, ""


def content_ok(text):
    """Does a schema-valid answer say what the source says? (price 850, EGP, in stock)"""
    try:
        o = json.loads(text)
        return o["price"] == 850 and o["currency"] == "EGP" and o["in_stock"] is True
    except Exception:
        return False


def run_one(cfg, i, out):
    prompt = PROMPTS[cfg]
    attempts, ok, err, text = 0, False, "", ""
    while attempts < MAX_ATTEMPTS and not ok:
        attempts += 1
        text = ask(prompt, USE_FORMAT[cfg])
        ok, err = validate(text)
        if not ok:
            prompt = (PROMPTS[cfg] + "\nالرد اللي رجعته مش مطابق. الخطأ: " + err +
                      "\nرجّع JSON صحيح بس.")
    out.write(f"{cfg} run {i:02d}: parse={'ok' if ok or err.startswith('schema') else 'fail'} "
              f"schema={'ok' if ok else 'fail'} tries={attempts} final={'ok' if ok else 'fail'} "
              f"content={'ok' if ok and content_ok(text) else 'fail'}"
              + ("" if ok else f" err={err[:40]}") + "\n"
              + f"    text: {' '.join(text.split())[:78]!r}\n")
    out.flush()
    return ok, attempts


if sys.argv[1:2] == ["--summarize"]:
    rows = [l for l in open(LOG, encoding="utf8") if re.match(r"^[ABC] run \d\d:", l)]
    with open(LOG, "a", encoding="utf8") as out:
        total_runs = total_final = total_content = 0
        for cfg in "ABC":
            mine = [l for l in rows if l.startswith(cfg + " ")]
            if not mine:
                continue
            runs = len(mine)
            first = sum(1 for l in mine if "tries=1" in l)
            final = sum(1 for l in mine if "final=ok" in l)
            total_runs += runs
            total_final += final
            content = sum(1 for l in mine if "content=ok" in l)
            total_content += content
            out.write(f"{cfg} summary: runs={runs} first_try={first} final={final} "
                      f"retried={runs - first} content_ok={content}\n")
        out.write(f"RESULT: valid objects {total_final}/{total_runs}, content matches source {total_content}/{total_runs}\n")
        out.write("PASS: lab finished\n")
    print("summarized", flush=True)
    sys.exit(0)

with open(LOG, "a", encoding="utf8") as out:
    for cfg in sys.argv[1:]:
        for i in range(1, RUNS + 1):
            run_one(cfg, i, out)
print("configs done", sys.argv[1:], flush=True)
