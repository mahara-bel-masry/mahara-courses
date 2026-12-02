"""Token counts with this model's own tokenizer (SmolLM2-135M-Instruct, llama_cpp), no model call.
Before = a long instruction block repeated in every request. After = the same facts, shorter wording.
Counts are for this tokenizer only; another model counts differently. Costs are in input-token units, no prices."""
import sys, platform
from importlib.metadata import version
from llama_cpp import Llama
BEFORE = ("You are a helpful assistant for the Orchid Line tram service. Please read the facts below very carefully and then answer the question "
          "that the user asks. Only use the facts below. If the facts do not contain the answer, please say that you do not know. "
          "Facts: The Orchid Line tram runs every 12 minutes. A single ticket costs 15 coins. The Kelpie Bakery opens at 6 AM and closes at 4 PM. ")
AFTER = ("Answer only from these facts, else say you do not know. "
         "Facts: The Orchid Line tram runs every 12 minutes. A single ticket costs 15 coins. The Kelpie Bakery opens at 6 AM and closes at 4 PM. ")
QUESTION = "Question: How much is a single ticket?\nAnswer:"
def main():
    out = open(sys.argv[1], "w", encoding="utf8")
    def log(s=""): out.write(s + "\n"); print(s)
    llm = Llama(model_path="models/SmolLM2-135M-Instruct-Q8_0.gguf", n_ctx=512, verbose=False)
    n = lambda s: len(llm.tokenize(s.encode("utf8"), add_bos=False))
    log(f"python {platform.python_version()} | llama_cpp {version('llama_cpp_python')} | tokenizer of SmolLM2-135M-Instruct-Q8_0")
    b, a, q = n(BEFORE), n(AFTER), n(QUESTION)
    log(f"before: instruction+facts {b} tokens | after: {a} tokens | question {q} tokens")
    log(f"tokens removed from every request: {b - a} ({100 * (b - a) / b:.1f} percent of the repeated block)")
    for k in (1, 100, 1000):
        log(f"k={k} requests: input tokens before {k * (b + q)} | after {k * (a + q)} | difference {k * (b - a)}")
    log("with a cache (write 1.25, read 0.1 on the repeated block, question tokens at 1.0), k=100:")
    for name, blk in (("before", b), ("after", a)):
        c = 1.25 * blk + 0.1 * blk * 99 + 100 * q
        u = 100 * (blk + q)
        log(f"  {name}: {c:.1f} units with cache vs {u} units without")
    log("answer check: the shortened block still contains the ticket fact: " + str("single ticket costs 15 coins" in AFTER))
main()
