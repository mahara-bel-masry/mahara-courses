"""Timing only, measured on this machine. [R] real calls to the local model; numbers differ between runs, both runs are kept.
Part 1 and part 2 can be run one after the other (argument 1 or 2), the log file is the same. Part 1: prompt length against cold and warm time. Cold = the prompt starts with a different number each call. Warm = same prefix, only the last question changes.
Part 2: where the change sits in the prompt (start, middle, just before the question, only the question), prompt of the same length."""
import sys, time, statistics, platform
from importlib.metadata import version
from llama_cpp import Llama
UNIT = ("The Kelpie Bakery opens at 6 AM and closes at 4 PM. It is closed on Tuesdays. "
        "The Zafir Library has 3 floors. The reading room is on floor 2 and holds 40 seats. "
        "The Orchid Line tram runs every 12 minutes. A single ticket costs 15 coins. ")
QUESTIONS = ["When does the Kelpie Bakery open?", "How many floors does the Zafir Library have?",
             "How often does the Orchid Line tram run?", "How much is a single ticket?",
             "On which day is the bakery closed?", "How many seats does the reading room hold?"]
def main():
    PART = sys.argv[2] if len(sys.argv) > 2 else "12"
    out = open(sys.argv[1], "w" if PART.startswith("1") else "a", encoding="utf8")
    def log(s=""): out.write(s + "\n"); out.flush(); print(s)
    llm = Llama(model_path="models/SmolLM2-135M-Instruct-Q8_0.gguf", n_ctx=2048, seed=0, verbose=False, n_threads=1)
    if "1" in PART: log(f"python {platform.python_version()} | llama_cpp {version('llama_cpp_python')} | [L] SmolLM2-135M-Instruct-Q8_0 | max_tokens 1 | n_threads 1")
    def call(prompt):
        t0 = time.perf_counter()
        llm.create_completion(prompt, max_tokens=1, temperature=0)
        return (time.perf_counter() - t0) * 1000
    def ntok(p): return len(llm.tokenize(p.encode("utf8")))
    call("warm-up " + UNIT)
    if "1" in PART: log("part 1: length")
    for reps in (2, 4, 8, 16) if "1" in PART else ():
        pre = UNIT * reps
        mk = lambda i, q: f"Ticket {i}\n{pre}\nQuestion: {q}\nAnswer:"
        cold = [call(mk(100 + i, q)) for i, q in enumerate(QUESTIONS[:4])]
        llm.reset(); call(mk(200, QUESTIONS[0]))
        warm = [call(mk(200, q)) for q in QUESTIONS[1:]]
        log(f"{ntok(mk(1, QUESTIONS[0]))} tokens | cold median {statistics.median(cold):.0f} ms (n=4) | warm median {statistics.median(warm):.0f} ms (n=5)")
    if "2" in PART: log("part 2: where the change sits, prompt of about 590 tokens")
    reps = 8; half = (UNIT * reps).split(". ")
    base = UNIT * reps
    def variants(where, i, q):
        if where == "start": return f"Ticket {i}\n{base}\nQuestion: {q}\nAnswer:"
        if where == "middle":
            s = base.split(". "); s[len(s) // 2] = s[len(s) // 2] + f" Note {i}"; return "Ticket 0\n" + ". ".join(s) + f"\nQuestion: {q}\nAnswer:"
        if where == "before the question": return f"Ticket 0\n{base}\nNote {i}\nQuestion: {q}\nAnswer:"
        return f"Ticket 0\n{base}\nQuestion: {q}\nAnswer:"
    for where in ("only the question", "before the question", "middle", "start") if "2" in PART else ():
        llm.reset(); call(variants(where, 0, QUESTIONS[0]))
        t = [call(variants(where, i, QUESTIONS[i % 6])) for i in range(1, 6)]
        log(f"change at: {where} | median {statistics.median(t):.0f} ms | min {min(t):.0f} | max {max(t):.0f} | n=5")
main()
