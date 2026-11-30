import sys, platform, re
from importlib.metadata import version
from llama_cpp import Llama

PASSAGES = {
 "P1": "The Kelpie Bakery opens at 6 AM and closes at 4 PM. It is closed on Tuesdays.",
 "P2": "The Zafir Library has 3 floors. The reading room is on floor 2 and holds 40 seats.",
 "P3": "The Orchid Line tram runs every 12 minutes. A single ticket costs 15 coins.",
 "P4": "At the Mount Teral station the first snow of the year fell on 3 November. The highest wind recorded was 70 km/h.",
 "P5": "Brindle Farm grows 5 kinds of apples. The sweetest kind is called Marlo.",
 "P6": "The Quill Museum was founded in 1987 by Dana Reyes. Entry is free on Fridays.",
}
# (first question, invented short answer, follow-up, hand-written rewrite, passage that holds the answer)
CONVS = [
 ("When does the Kelpie Bakery open?", "It opens at 6 AM.", "When does it close?", "When does the Kelpie Bakery close?", "P1"),
 ("How many floors does the Zafir Library have?", "It has 3 floors.", "How many seats does it have?", "How many seats does the Zafir Library have?", "P2"),
 ("How often does the Orchid Line tram run?", "Every 12 minutes.", "How much does it cost?", "How much does a ticket on the Orchid Line tram cost?", "P3"),
 ("When did the first snow fall at the Mount Teral station?", "On 3 November.", "How strong was the wind there?", "How strong was the wind at the Mount Teral station?", "P4"),
 ("How many kinds of apples does Brindle Farm grow?", "It grows 5 kinds.", "Which one is the sweetest?", "Which kind of apple at Brindle Farm is the sweetest?", "P5"),
 ("How many floors does the Zafir Library have?", "It has 3 floors.", "How many kinds of rooms does it have?", "How many kinds of rooms does the Zafir Library have?", "P2"),
 ("How often does the Orchid Line tram run?", "Every 12 minutes.", "When is it closed on weekends?", "When is the Orchid Line tram closed on weekends?", "P3"),
 ("Who founded the Quill Museum?", "Dana Reyes.", "Is it free to enter?", "Is the Quill Museum free to enter?", "P6"),
]
STOP = set("the a an of is at on in to does do how what when who which many much for it and".split())
def words(s): return {w for w in re.findall(r"[a-z0-9]+", s.lower()) if w not in STOP}
def retrieve(q):
    qw = words(q)
    scored = sorted(((len(qw & words(t)), -int(k[1:]), k) for k, t in PASSAGES.items()), reverse=True)
    return scored[0][2] if scored[0][0] > 0 else "none"
SYS_R = "Rewrite the last question so it can be understood without the chat. Reply with the question only."
def ask(llm, q1, a1, f):
    user = f"Chat:\nUser: {q1}\nAssistant: {a1}\nLast question: {f}"
    r = llm.create_chat_completion(messages=[{"role": "system", "content": SYS_R}, {"role": "user", "content": user}],
                                   temperature=0, max_tokens=60)
    return r["choices"][0]["message"]["content"].strip().replace("\n", " ")
def main():
    out = open(sys.argv[1], "w", encoding="utf8")
    def log(s=""): out.write(s + "\n"); print(s)
    log(f"python {platform.python_version()} | llama_cpp {version('llama_cpp_python')}")
    log("[L] SmolLM2-135M-Instruct-Q8_0, temperature 0, max_tokens 60, one run per question")
    log(f"{len(PASSAGES)} invented passages | {len(CONVS)} conversations, each with one follow-up question")
    log("retrieval = word overlap top 1 (no embeddings); no overlap at all = none. hit = the retrieved passage is the one that holds the answer")
    llm = Llama(model_path="models/SmolLM2-135M-Instruct-Q8_0.gguf", n_ctx=2048, seed=0, verbose=False)
    names = ("raw follow-up", "history question + follow-up", "[L] model rewrite", "hand-written rewrite")
    hits = [0, 0, 0, 0]
    for i, (q1, a1, f, hand, pid) in enumerate(CONVS, 1):
        model = ask(llm, q1, a1, f)
        qs = (f, q1 + " " + f, model, hand)
        rs = [retrieve(q) for q in qs]
        for j, r in enumerate(rs): hits[j] += (r == pid)
        log(f"CONV {i} | answer is in {pid}")
        log(f"  history: {q1} / {a1}")
        for nm, q, r in zip(names, qs, rs):
            log(f"  {nm}: {q} -> {r} {'HIT' if r == pid else 'MISS'}")
    log("SUMMARY")
    for nm, h in zip(names, hits):
        log(f"{nm}: retrieval hit {h} of {len(CONVS)}")
main()
