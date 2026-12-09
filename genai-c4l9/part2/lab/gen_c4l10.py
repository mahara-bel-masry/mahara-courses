"""The generator for 4.10. This is a SIMULATION, declared: no model is called, no network, no account.

The point of the lesson is the check around the generator, not the generator itself, so the generator
sits behind one adapter with a single method. Anything that answers a question from a list of chunks can
take its place: a hosted model, a local model, or this.

SimGenerator is extractive on purpose: it takes real sentences out of the chunks it was given, so every
sentence it writes has a traceable source. For some questions it also adds one sentence that is nowhere
in the chunks, in two different ways, because the two ways fail the check differently:

NUMBER_DRIFT  reuses the document's own words and changes a number. The words are all in the chunk, so a
              word-overlap check waves it through. Only reading the sentence against the number catches it.
ABSENT        says something the corpus never says, in words the corpus never uses. A word-overlap check
              catches this one.
"""

import re

SENT = re.compile(r"(?<=[.!?])\s+")

NUMBER_DRIFT = {
    "Q3": "Shipping is free on every order, whatever the total.",
    "Q6": "A password reset link stays valid for twenty four hours.",
    "Q10": "A refund reaches the card in two working days.",
}

ABSENT = {
    "Q2": "Orders to Alexandria arrive the same day.",
    "Q7": "The warranty also covers accidental drops.",
}


def split_sentences(text):
    return [s.strip() for s in SENT.split(" ".join(text.split())) if s.strip()]


class SimGenerator:
    name = "simulated extractive generator (no model call, no network)"

    def generate(self, qid, question, chunks):
        """chunks: list of (doc_id, chunk_text) in the order the index returned them.

        Returns (sentences, sources) where sources[i] is the doc_id the sentence was taken from, or
        None for a sentence the simulation made up.
        """
        out, src = [], []
        for doc_id, text in chunks[:2]:
            for s in split_sentences(text):
                if s not in out:
                    out.append(s)
                    src.append(doc_id)
                if len(out) >= 2:
                    break
            if len(out) >= 2:
                break
        if qid in NUMBER_DRIFT:
            out.append(NUMBER_DRIFT[qid])
            src.append(None)
        elif qid in ABSENT:
            out.append(ABSENT[qid])
            src.append(None)
        return out, src
