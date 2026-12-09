"""The second check: numbers.

The word-overlap check cannot see a changed number, because the words around the number are the document's
own words. So every number the reply states is extracted and has to appear in the chunk the sentence was
checked against. A sentence with no number passes this check by definition, which is why it runs next to
the word check and not instead of it.
"""

import re

NUM_WORDS = {
    "one": 1, "two": 2, "three": 3, "four": 4, "five": 5, "six": 6, "seven": 7, "eight": 8, "nine": 9,
    "ten": 10, "eleven": 11, "twelve": 12, "thirteen": 13, "fourteen": 14, "fifteen": 15, "sixteen": 16,
    "seventeen": 17, "eighteen": 18, "nineteen": 19, "twenty": 20, "thirty": 30, "forty": 40,
    "fifty": 50, "sixty": 60, "seventy": 70, "eighty": 80, "ninety": 90, "hundred": 100,
}

TENS = {"twenty", "thirty", "forty", "fifty", "sixty", "seventy", "eighty", "ninety"}
UNITS = {"one", "two", "three", "four", "five", "six", "seven", "eight", "nine"}


def numbers_in(text):
    """Every number the text states, as integers. Digits and number words, with 'twenty four' read as 24."""
    words = re.findall(r"[a-z0-9]+", text.lower())
    out = []
    i = 0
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


def numbers_ok(sentence, chunk_text):
    """True when every number the sentence states also appears in the chunk."""
    have = set(numbers_in(chunk_text))
    return all(n in have for n in numbers_in(sentence))
