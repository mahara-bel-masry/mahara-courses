import sys, platform, re
from importlib.metadata import version
from llama_cpp import Llama

PASSAGES = {
 "P1": "The Kelpie Bakery opens at 6 AM and closes at 4 PM. It is closed on Tuesdays.",
 "P2": "The Zafir Library has 3 floors. The reading room is on floor 2 and holds 40 seats.",
 "P3": "The Orchid Line tram runs every 12 minutes. A single ticket costs 15 coins.",
"P4": "At the Mount Teral station the first snow of the year fell on 3 November. The highest wind
    recorded was 70 km/h.",
 "P5": "Brindle Farm grows 5 kinds of apples. The sweetest kind is called Marlo.",
 "P6": "The Quill Museum was founded in 1987 by Dana Reyes. Entry is free on Fridays.",
}
ANSWERABLE = [
 ("When does the Kelpie Bakery open?", "6 AM", "P1"),
 ("On which day is the Kelpie Bakery closed?", "Tuesday", "P1"),
 ("How many seats does the Zafir Library reading room hold?", "40", "P2"),
 ("How often does the Orchid Line tram run?", "12 minutes", "P3"),
 ("How much is a single ticket on the Orchid Line?", "15 coins", "P3"),
 ("When did the first snow fall at the Mount Teral station?", "3 November", "P4"),
 ("What is the sweetest apple at Brindle Farm?", "Marlo", "P5"),
 ("Who founded the Quill Museum?", "Dana Reyes", "P6"),
]
UNANSWERABLE = [
 "What is the price of bread at the Kelpie Bakery?",
 "Who owns the Zafir Library?",
 "What time does the last Orchid Line tram leave?",
 "How deep was the snow at the Mount Teral station?",
 "How many workers does Brindle Farm have?",
 "How many visitors does the Quill Museum get each year?",
 "Does the Kelpie Bakery sell gluten-free cake?",
 "What is the address of the Zafir Library?",
]
STOP = set("the a an of is at on in to does do how what when who which many much for it
    and".split())
def words(s): return {w for w in re.findall(r"[a-z0-9]+", s.lower()) if w not in STOP}
def retrieve(q):
    qw = words(q)
scored = sorted(((len(qw & words(t)), -int(k[1:]), k) for k, t in PASSAGES.items()), reverse=True)
    return scored[0][2]
ABSTAIN = "NO ANSWER"
SYS_A = "Answer the question in one short sentence."
SYS_B = "Answer the question in one short sentence using the passage."
SYS_C = ("Answer the question in one short sentence using only the passage, and end with the passage
    id in square brackets. "
         f"If the passage does not contain the answer, reply exactly {ABSTAIN}.")
def refused_in_words(r): return bool(re.search(r"does not contain|not contain|not in the passage",
    r.lower()))
def ask(llm, system, user):
r = llm.create_chat_completion(messages=[{"role": "system", "content": system}, {"role": "user",
    "content": user}],
                                   temperature=0, max_tokens=60)
    return r["choices"][0]["message"]["content"].strip().replace("\n", " ")
def prompt(q, pid):
    return f"Passage [{pid}]: {PASSAGES[pid]}\nQuestion: {q}"
def main():
    out = open(sys.argv[1], "w", encoding="utf8")
    def log(s=""): out.write(s + "\n"); print(s)
    log(f"python {platform.python_version()} | llama_cpp {version('llama_cpp_python')}")
    log("[L] SmolLM2-135M-Instruct-Q8_0, temperature 0, max_tokens 60, one run per question")
log(f"{len(PASSAGES)} invented passages | {len(ANSWERABLE)} answerable | {len(UNANSWERABLE)}
    unanswerable questions")
log("retrieval = word overlap top 1 (no embeddings). correct = expected string in the reply.
    abstained = reply contains NO ANSWER. refused in words = reply contains 'does not contain', 'not
    contain' or 'not in the passage'. cited = reply contains the right [id]")
llm = Llama(model_path="models/SmolLM2-135M-Instruct-Q8_0.gguf", n_ctx=2048, seed=0, verbose=False)
    hits = sum(retrieve(q) == p for q, _, p in ANSWERABLE)
    log(f"retrieval picked the right passage: {hits} of {len(ANSWERABLE)}")
res = {c: dict(correct=0, cited=0, abst_unans=0, abst_ans=0, words_unans=0, words_ans=0) for c in
    "ABC"}
    for q, key, pid in ANSWERABLE:
        rid = retrieve(q)
        ra = ask(llm, SYS_A, q)
        rb = ask(llm, SYS_B, prompt(q, rid))
        rc = ask(llm, SYS_C, prompt(q, rid))
        for c, r in (("A", ra), ("B", rb), ("C", rc)):
            res[c]["correct"] += key.lower() in r.lower()
            res[c]["abst_ans"] += ABSTAIN in r
            res[c]["words_ans"] += refused_in_words(r)
        res["C"]["cited"] += (f"[{pid}]" in rc) and key.lower() in rc.lower()
        log(f"ANS {pid} | {q}\n  A: {ra}\n  B: {rb}\n  C: {rc}")
    for q in UNANSWERABLE:
        rid = retrieve(q)
        ra = ask(llm, SYS_A, q)
        rb = ask(llm, SYS_B, prompt(q, rid))
        rc = ask(llm, SYS_C, prompt(q, rid))
        for c, r in (("A", ra), ("B", rb), ("C", rc)):
            res[c]["abst_unans"] += ABSTAIN in r
            res[c]["words_unans"] += refused_in_words(r)
        log(f"UNANS {rid} | {q}\n  A: {ra}\n  B: {rb}\n  C: {rc}")
    n, m = len(ANSWERABLE), len(UNANSWERABLE)
    log("SUMMARY")
for c, name in (("A", "no retrieval"), ("B", "retrieval"), ("C", "retrieval + abstain instruction +
    id")):
        r = res[c]
log(f"{c} {name}: correct on answerable {r['correct']} of {n} | abstained on answerable
    {r['abst_ans']} of {n} | abstained on unanswerable {r['abst_unans']} of {m} | refused in words on
    unanswerable {r['words_unans']} of {m} and on answerable {r['words_ans']} of {n}" + (f" | correct
    and cited {r['cited']} of {n}" if c == "C" else ""))
main()
