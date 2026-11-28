#!/usr/bin/env python3
"""C1 L4 lab: first correct API call (roles, streaming, retries).

Part A: roles and multi-turn against a real local model served by llama.cpp
        (llama-cpp-python's OpenAI-compatible server, port 8471).
Part B: streaming vs non-streaming on the same request.
Part C: retries/timeouts/errors against a controlled flaky HTTP server that
        runs in this same process on port 8472, plus a closed port 8473.

Every number printed here is measured at run time. No hosted API is called.
"""
import json
import threading
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

import openai
from openai import OpenAI

LOCAL = "http://127.0.0.1:8471/v1"
FLAKY = "http://127.0.0.1:8472"
CLOSED = "http://127.0.0.1:8473/v1"
MODEL = "models/SmolLM2-135M-Instruct-Q8_0.gguf"

hits = {}


def note(msg):
    print(msg, flush=True)


# ---------------------------------------------------------------- Part C server
class Flaky(BaseHTTPRequestHandler):
    protocol_version = "HTTP/1.1"

    def log_message(self, *a):
        pass

    def _mode(self):
        p = self.path.split("/")[1]
        if p.startswith("ok429x2"):
            return p
        return p if p in ("fail500", "fail400", "slow") else "ok"

    def do_POST(self):
        n = int(self.headers.get("Content-Length", 0))
        self.rfile.read(n)
        mode = self._mode()
        hits[mode] = hits.get(mode, 0) + 1
        if mode.startswith("ok429x2") and hits[mode] <= 2:
            body = b'{"error":{"message":"rate limited","type":"rate_limit_error"}}'
            self.send_response(429)
            self.send_header("Content-Type", "application/json")
            self.send_header("Retry-After", "2" if mode.endswith("c") else "1")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)
            return
        if mode == "fail500":
            body = b'{"error":{"message":"boom","type":"server_error"}}'
            self.send_response(500)
        elif mode == "fail400":
            body = b'{"error":{"message":"bad request","type":"invalid_request_error"}}'
            self.send_response(400)
        elif mode == "slow":
            time.sleep(1.5)
            body = b"{}"
            self.send_response(200)
        else:
            body = json.dumps({
                "id": "chatcmpl-flaky", "object": "chat.completion", "created": 0,
                "model": "flaky", "choices": [{"index": 0, "finish_reason": "stop",
                "message": {"role": "assistant", "content": "ok"}}],
                "usage": {"prompt_tokens": 1, "completion_tokens": 1, "total_tokens": 2},
            }).encode()
            self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        try:
            self.wfile.write(body)
        except (BrokenPipeError, ConnectionResetError):
            pass


srv = ThreadingHTTPServer(("127.0.0.1", 8472), Flaky)
threading.Thread(target=srv.serve_forever, daemon=True).start()

local = OpenAI(base_url=LOCAL, api_key="local-no-key", timeout=120, max_retries=0)
flaky = OpenAI(base_url=FLAKY, api_key="test", max_retries=2, timeout=30)

Q = "Name one reason to use streaming in a chat app. One short sentence."

# ---------------------------------------------------------------- Part A: roles
note("== Part A: roles and multi-turn (local model, temperature 0)")
user_only = local.chat.completions.create(
    model=MODEL, temperature=0, max_tokens=60,
    messages=[{"role": "user", "content": Q}])
note(f"A1 user only        prompt_tokens={user_only.usage.prompt_tokens} "
     f"completion_tokens={user_only.usage.completion_tokens} "
     f"finish={user_only.choices[0].finish_reason}")
note(f"A1 text: {user_only.choices[0].message.content.strip()!r}")

with_system = local.chat.completions.create(
    model=MODEL, temperature=0, max_tokens=60,
    messages=[{"role": "system", "content": "You answer in one short sentence, no lists."},
              {"role": "user", "content": Q}])
note(f"A2 system+user      prompt_tokens={with_system.usage.prompt_tokens} "
     f"(delta vs A1 = {with_system.usage.prompt_tokens - user_only.usage.prompt_tokens}) "
     f"completion_tokens={with_system.usage.completion_tokens}")
note(f"A2 text: {with_system.choices[0].message.content.strip()!r}")

msgs = [{"role": "user", "content": "My lab machine is a laptop with 16 GB of RAM. Just acknowledge."}]
r1 = local.chat.completions.create(model=MODEL, temperature=0, max_tokens=40, messages=msgs)
msgs.append({"role": "assistant", "content": r1.choices[0].message.content})
msgs.append({"role": "user", "content": "How much RAM did I say? One short sentence."})
r2 = local.chat.completions.create(model=MODEL, temperature=0, max_tokens=40, messages=msgs)
note(f"A3 turn 1 prompt_tokens={r1.usage.prompt_tokens}  turn 2 prompt_tokens={r2.usage.prompt_tokens} "
     f"(delta = {r2.usage.prompt_tokens - r1.usage.prompt_tokens} tokens carried in history)")
note(f"A3 reply to 'how much RAM': {r2.choices[0].message.content.strip()!r}")

cut = local.chat.completions.create(
    model=MODEL, temperature=0, max_tokens=8,
    messages=[{"role": "user", "content": "List the seven days of the week, one per line, nothing else."}])
note(f"A4 max_tokens=8      finish_reason={cut.choices[0].finish_reason!r} "
     f"completion_tokens={cut.usage.completion_tokens}")
note(f"A4 text (truncated on purpose): {cut.choices[0].message.content.strip()!r}")

stopd = local.chat.completions.create(
    model=MODEL, temperature=0, max_tokens=60, stop=["\n"],
    messages=[{"role": "user", "content": "Write a shopping list of three items, one per line, nothing else."}])
note(f"A5 stop=['\\n']      finish_reason={stopd.choices[0].finish_reason!r} "
     f"text={stopd.choices[0].message.content!r}")

su = local.chat.completions.create(
    model=MODEL, temperature=0, max_tokens=40, stream=True, stream_options={"include_usage": True},
    messages=[{"role": "user", "content": "Say hello in five words."}])
su_usage = None
for ch in su:
    if getattr(ch, "usage", None):
        su_usage = ch.usage
note(f"A5b streaming usage with stream_options include_usage: {su_usage}")

note("A6 temperature spread, 3 samples each on the same prompt")
for temp in (0.0, 1.0):
    outs = []
    for _ in range(3):
        r = local.chat.completions.create(
            model=MODEL, temperature=temp, max_tokens=25,
            messages=[{"role": "user", "content": "Give me a name for a pet turtle."}])
        outs.append(r.choices[0].message.content.strip())
    note(f"A6 temperature={temp} distinct={len(set(outs))}/3 samples={outs}")

# ---------------------------------------------------------------- Part B: stream
note("== Part B: streaming vs one-shot, same request")
t0 = time.perf_counter()
one = local.chat.completions.create(
    model=MODEL, temperature=0, max_tokens=120,
    messages=[{"role": "user", "content": "Explain in three sentences why batching requests saves money."}])
t_one = time.perf_counter() - t0
one_text = one.choices[0].message.content

t0 = time.perf_counter()
stream = local.chat.completions.create(
    model=MODEL, temperature=0, max_tokens=120, stream=True,
    messages=[{"role": "user", "content": "Explain in three sentences why batching requests saves money."}])
first = None
chunks, pieces = 0, []
for ch in stream:
    chunks += 1
    if ch.choices and ch.choices[0].delta.content:
        if first is None:
            first = time.perf_counter() - t0
        pieces.append(ch.choices[0].delta.content)
t_stream = time.perf_counter() - t0
stream_text = "".join(pieces)
note(f"B1 one-shot   total={t_one:.3f}s chars={len(one_text)}")
note(f"B2 streaming  first_token={first:.3f}s total={t_stream:.3f}s chunks={chunks} chars={len(stream_text)}")
note(f"B3 same text after joining deltas: {stream_text.strip() == one_text.strip()}")
note(f"B4 streaming shows first words {first:.3f}s in, i.e. {(1 - first / t_one) * 100:.1f}% "
     f"of the one-shot wait saved before the user sees anything")

# ---------------------------------------------------------------- Part C: retries
note("== Part C: retries, timeouts, error classes (controlled flaky server)")


rows = []


def attempt(label, fn, key):
    t0 = time.perf_counter()
    before = hits.get(key, 0)
    try:
        r = fn()
        el = time.perf_counter() - t0
        note(f"{label}: success after {el:.2f}s "
             f"server_hits={ {k: v for k, v in hits.items()} } text={r.choices[0].message.content!r}")
        rows.append((key, hits.get(key, 0) - before, el, "ok"))
    except openai.APIStatusError as e:
        el = time.perf_counter() - t0
        note(f"{label}: {type(e).__name__} status={e.status_code} "
             f"after {el:.2f}s server_hits={hits}")
        rows.append((key, hits.get(key, 0) - before, el, type(e).__name__))
    except openai.APITimeoutError as e:
        el = time.perf_counter() - t0
        note(f"{label}: APITimeoutError after {el:.2f}s server_hits={hits} ({e})")
        rows.append((key, hits.get(key, 0) - before, el, "APITimeoutError"))
    except openai.APIConnectionError as e:
        el = time.perf_counter() - t0
        note(f"{label}: APIConnectionError after {el:.2f}s cause={type(e.__cause__).__name__}")
        rows.append((key, -1, el, "APIConnectionError"))


def call(base, **kw):
    return lambda: OpenAI(base_url=base, api_key="test", **kw).chat.completions.create(
        model="m", messages=[{"role": "user", "content": "hi"}], max_tokens=5)


attempt("C1 429 twice then OK, max_retries=2", call(FLAKY + "/ok429x2/v1", max_retries=2, timeout=30), "ok429x2")
attempt("C1b 429 twice then OK, Retry-After 2s, max_retries=2", call(FLAKY + "/ok429x2c/v1", max_retries=2, timeout=30), "ok429x2c")
attempt("C2 429 twice then OK, max_retries=0", call(FLAKY + "/ok429x2b/v1", max_retries=0, timeout=30), "ok429x2b")
attempt("C3 always 500, max_retries=2", call(FLAKY + "/fail500/v1", max_retries=2, timeout=30), "fail500")
attempt("C4 400 bad request, max_retries=2", call(FLAKY + "/fail400/v1", max_retries=2, timeout=30), "fail400")
attempt("C5 nothing listening on 8473, max_retries=2", call(CLOSED, max_retries=2, timeout=30), "closed")
attempt("C6 server takes 1.5s, client timeout 0.4s, max_retries=0", call(FLAKY + "/slow/v1", max_retries=0, timeout=0.4), "slow")
note(f"C7 total server hits by mode: {hits}")
note("")
note("C8 summary of the error cases")
note(f"{'case':<6}{'http_hits':>10}{'elapsed':>10}  result")
for key, h, el, res in rows:
    shown = "-" if h < 0 else str(h)
    note(f"{key:<6}{shown:>10}{el:>9.2f}s  {res}")
note("")

# ---------------------------------------------------------------- Part D: wrapper
note("== Part D: one production-shaped wrapper")


def ask(prompt, system=None, stream=False, retries=2, timeout=60):
    """Return (text, usage, attempts) or raise a typed error."""
    msgs = ([{"role": "system", "content": system}] if system else []) + [
        {"role": "user", "content": prompt}]
    client = local.with_options(max_retries=retries, timeout=timeout)
    try:
        if not stream:
            r = client.chat.completions.create(model=MODEL, temperature=0, max_tokens=80, messages=msgs)
            return r.choices[0].message.content.strip(), r.usage.total_tokens, 1
        pieces, usage = [], None
        with client.chat.completions.create(model=MODEL, temperature=0, max_tokens=80,
                                            messages=msgs, stream=True) as s:
            for ch in s:
                if ch.choices and ch.choices[0].delta.content:
                    pieces.append(ch.choices[0].delta.content)
                if getattr(ch, "usage", None):
                    usage = ch.usage
        return "".join(pieces).strip(), (usage.total_tokens if usage else None), 1
    except openai.RateLimitError:
        return None, None, "rate_limited"
    except openai.APITimeoutError:
        return None, None, "timeout"
    except openai.APIConnectionError:
        return None, None, "connection"
    except openai.APIStatusError as e:
        return None, None, f"http_{e.status_code}"


txt, used, att = ask("In one short sentence: what is a token?", system="Answer in one short sentence.")
note(f"D1 non-stream -> text={txt!r} total_tokens={used} attempts={att}")
txt2, used2, att2 = ask("In one short sentence: what is a token?", system="Answer in one short sentence.", stream=True)
note(f"D2 stream     -> text={txt2!r} total_tokens={used2} attempts={att2}")
note(f"D3 same answer both ways: {txt == txt2}")
note("PASS: lab finished")
