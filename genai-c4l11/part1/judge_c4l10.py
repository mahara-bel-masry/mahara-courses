"""The automatic verdict: one call per case, the same check the previous lesson shipped.

Nothing here is new logic. That is the point: the test set is a ruler, and a ruler you change while
measuring is not a ruler. The check is imported from the same three functions it had in part 2
(word support, numbers in a text, numbers on the best chunk), and the only thing this file adds is
turning their output into a single verdict per case: supported or not.

Three variants are measured, because the previous lesson ended with a choice between them:

  A  words only, at the threshold.                      what part 2 started with
  B  words, and the numbers must appear in the chunk
     the sentence was matched against.                  what part 2 shipped first
  C  words, and the numbers must appear in any chunk
     retrieval returned.                                what part 2 fixed it to
"""

import re

STOP = {"the", "a", "an", "is", "are", "do", "does", "i", "my", "to", "of", "in", "on", "for", "and",
        "it", "at", "when", "how", "what", "can", "with", "be", "you", "your", "we", "our"}

NUM_WORDS = {
    "one": 1, "two": 2, "three": 3, "four": 4, "five": 5, "six": 6, "seven": 7, "eight": 8, "nine": 9,
    "ten": 10, "eleven": 11, "twelve": 12, "thirteen": 13, "fourteen": 14, "fifteen": 15, "sixteen": 16,
    "seventeen": 17, "eighteen": 18, "nineteen": 19, "twenty": 20, "thirty": 30, "forty": 40,
    "fifty": 50, "sixty": 60, "seventy": 70, "eighty": 80, "ninety": 90, "hundred": 100,
}

TENS = {"twenty", "thirty", "forty", "fifty", "sixty", "seventy", "eighty", "ninety"}
UNITS = {"one", "two", "three", "four", "five", "six", "seven", "eight", "nine"}


def tokenize(text):
    return [w for w in re.findall(r"[a-z0-9]+", text.lower()) if w not in STOP]


def support(sentence, chunk_text):
    s = set(tokenize(sentence))
    if not s:
        return 0.0
    return len(s & set(tokenize(chunk_text))) / float(len(s))


def best_support(sentence, chunks):
    """The chunk that shares the most of the sentence's content words: (score, doc_id, chunk_text)."""
    best = (0.0, None, "")
    for doc_id, text in chunks:
        sc = support(sentence, text)
        if sc > best[0]:
            best = (sc, doc_id, text)
    return best


def numbers_in(text):
    words = re.findall(r"[a-z0-9]+", text.lower())
    out, i = [], 0
    while i < len(words):
        w = words[i]
        if w.isdigit():
            out.append(int(w))
        elif w in TENS and i + 1 < len(words) and words[i + 1] in UNITS:
            out.append(NUM_WORDS[w] + NUM_WORDS[words[i + 1]])
            i += 1
        elif w in NUM_WORDS:
            out.append(NUM_WORDS[w])
        i += 1
    return out


def numbers_ok(sentence, text):
    have = set(numbers_in(text))
    return all(n in have for n in numbers_in(sentence))


def judge(sentence, chunks, threshold=0.6):
    """One row per case: the support it got, and the three verdicts."""
    sc, doc, best_text = best_support(sentence, chunks)
    words_ok = sc >= threshold
    nums_best = numbers_ok(sentence, best_text)
    nums_any = any(numbers_ok(sentence, t) for _, t in chunks)
    return {
        "support": round(sc, 4),
        "doc": doc,
        "nums_best": nums_best,
        "nums_any": nums_any,
        "A": words_ok,
        "B": words_ok and nums_best,
        "C": words_ok and nums_any,
    }
