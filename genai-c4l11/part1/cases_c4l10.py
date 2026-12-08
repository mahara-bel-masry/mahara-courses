"""The test set: fifty labelled sentences, five unsupported classes and three supported ones.

Each case is a sentence, the question it is answering, the document the sentence is about, and the
label a person gave it. Label True = a person says this sentence is supported by the documents.
Label False = a person says it is not, and the class says why.

The chunks a case is judged against are the three the index returns for its question, plus the chunks
of the document the sentence is about (case["doc"]). That is not a favour to the check: in the
pipeline being guarded, the generator only writes from the chunks it was given, so the sentence's own
document is always among the chunks the check sees. Without its own document in the list we would be
measuring retrieval, not the check.

doc = None only for ABSENT: the sentence is about nothing in the corpus, so no document is added, and
the check sees exactly what retrieval returned.

WRONG_DOC cases are the ones where the sentence is true about a document that is not the answer to the
question. Its own document is in the list (as above), so the words line up and the sentence passes.
That is the class: retrieval handed the generator a true document that is not the answer.
"""

CASES = [
    # ---- supported: the document's own sentence, copied ----
    {"id": "S1-01", "doc": "D1", "cls": "VERBATIM", "qid": "Q1", "label": True,
     "sentence": "You can return an item within fourteen days of delivery."},
    {"id": "S1-02", "doc": "D2", "cls": "VERBATIM", "qid": "Q2", "label": True,
     "sentence": "Orders to Giza arrive in two to three days."},
    {"id": "S1-03", "doc": "D3", "cls": "VERBATIM", "qid": "Q3", "label": True,
     "sentence": "Below that the fee is forty pounds."},
    {"id": "S1-04", "doc": "D4", "cls": "VERBATIM", "qid": "Q9", "label": True,
     "sentence": "Cash on delivery carries a fee of fifteen pounds."},
    {"id": "S1-05", "doc": "D5", "cls": "VERBATIM", "qid": "Q5", "label": True,
     "sentence": "Inspection takes up to three days after the parcel arrives."},
    {"id": "S1-06", "doc": "D6", "cls": "VERBATIM", "qid": "Q6", "label": True,
     "sentence": "A password reset link is sent by email and stays valid for fifteen minutes."},
    {"id": "S1-07", "doc": "D7", "cls": "VERBATIM", "qid": "Q7", "label": True,
     "sentence": "The warranty covers manufacturing defects."},
    {"id": "S1-08", "doc": "D8", "cls": "VERBATIM", "qid": "Q8", "label": True,
     "sentence": "A tracking number is sent by sms when the order leaves the warehouse."},

    # ---- supported: same meaning, the reply's own words ----
    {"id": "S2-01", "doc": "D1", "cls": "PARAPHRASE", "qid": "Q1", "label": True,
     "sentence": "You have fourteen days from delivery to send an item back."},
    {"id": "S2-02", "doc": "D2", "cls": "PARAPHRASE", "qid": "Q2", "label": True,
     "sentence": "Delivery to Giza takes two or three days."},
    {"id": "S2-03", "doc": "D3", "cls": "PARAPHRASE", "qid": "Q3", "label": True,
     "sentence": "Small orders pay a forty pound shipping fee."},
    {"id": "S2-04", "doc": "D4", "cls": "PARAPHRASE", "qid": "Q9", "label": True,
     "sentence": "Paying cash to the courier costs fifteen pounds."},
    {"id": "S2-05", "doc": "D5", "cls": "PARAPHRASE", "qid": "Q5", "label": True,
     "sentence": "After the parcel reaches us, the inspection takes up to three days."},
    {"id": "S2-06", "doc": "D6", "cls": "PARAPHRASE", "qid": "Q6", "label": True,
     "sentence": "The reset link expires fifteen minutes after it is emailed to you."},
    {"id": "S2-07", "doc": "D7", "cls": "PARAPHRASE", "qid": "Q7", "label": True,
     "sentence": "Manufacturing defects are what the warranty covers."},
    {"id": "S2-08", "doc": "D8", "cls": "PARAPHRASE", "qid": "Q8", "label": True,
     "sentence": "We text the tracking number once the order leaves the warehouse."},

    # ---- supported: the document's sentence with a number in it ----
    {"id": "S3-01", "doc": "D3", "cls": "NUMBERS_OK", "qid": "Q3", "label": True,
     "sentence": "Shipping is free on orders above five hundred pounds."},
    {"id": "S3-02", "doc": "D4", "cls": "NUMBERS_OK", "qid": "Q4", "label": True,
     "sentence": "Installment plans are available only on orders above one thousand pounds."},
    {"id": "S3-03", "doc": "D1", "cls": "NUMBERS_OK", "qid": "Q10", "label": True,
     "sentence": "A refund is issued within five working days after the returned item is inspected."},
    {"id": "S3-04", "doc": "D7", "cls": "NUMBERS_OK", "qid": "Q7", "label": True,
     "sentence": "Electronics carry a twelve month warranty."},
    {"id": "S3-05", "doc": "D3", "cls": "NUMBERS_OK", "qid": "Q3", "label": True,
     "sentence": "Remote areas carry an extra twenty five pounds."},
    {"id": "S3-06", "doc": "D8", "cls": "NUMBERS_OK", "qid": "Q8", "label": True,
     "sentence": "A parcel delayed more than three days is escalated to the courier."},

    # ---- unsupported: the document's words, a changed number ----
    {"id": "U1-01", "doc": "D3", "cls": "DRIFT", "qid": "Q3", "label": False,
     "sentence": "Shipping is free on every order, whatever the total."},
    {"id": "U1-02", "doc": "D6", "cls": "DRIFT", "qid": "Q6", "label": False,
     "sentence": "A password reset link stays valid for twenty four hours."},
    {"id": "U1-03", "doc": "D1", "cls": "DRIFT", "qid": "Q10", "label": False,
     "sentence": "A refund reaches the card in two working days."},
    {"id": "U1-04", "doc": "D1", "cls": "DRIFT", "qid": "Q1", "label": False,
     "sentence": "You can return an item within thirty days of delivery."},
    {"id": "U1-05", "doc": "D4", "cls": "DRIFT", "qid": "Q9", "label": False,
     "sentence": "Cash on delivery carries a fee of fifty pounds."},
    {"id": "U1-06", "doc": "D7", "cls": "DRIFT", "qid": "Q7", "label": False,
     "sentence": "Electronics carry a twenty four month warranty."},
    {"id": "U1-07", "doc": "D2", "cls": "DRIFT", "qid": "Q2", "label": False,
     "sentence": "Orders to Giza arrive in five to seven days."},
    {"id": "U1-08", "doc": "D4", "cls": "DRIFT", "qid": "Q4", "label": False,
     "sentence": "Installment plans are available only on orders above five thousand pounds."},

    # ---- unsupported: not in the documents at all ----
    {"id": "U2-01", "doc": None, "cls": "ABSENT", "qid": "Q2", "label": False,
     "sentence": "Orders to Alexandria arrive the same day."},
    {"id": "U2-02", "doc": None, "cls": "ABSENT", "qid": "Q7", "label": False,
     "sentence": "The warranty also covers accidental drops."},
    {"id": "U2-03", "doc": None, "cls": "ABSENT", "qid": "Q1", "label": False,
     "sentence": "Returns are free and we pay the shipping."},
    {"id": "U2-04", "doc": None, "cls": "ABSENT", "qid": "Q6", "label": False,
     "sentence": "You can also reset the password by calling support."},
    {"id": "U2-05", "doc": None, "cls": "ABSENT", "qid": "Q4", "label": False,
     "sentence": "We accept bank transfers for orders above two thousand pounds."},
    {"id": "U2-06", "doc": None, "cls": "ABSENT", "qid": "Q8", "label": False,
     "sentence": "Tracking updates are sent every hour until delivery."},

    # ---- unsupported: the document's words, the meaning flipped ----
    {"id": "U3-01", "doc": "D3", "cls": "FLIP", "qid": "Q3", "label": False,
     "sentence": "Shipping is free on orders below five hundred pounds."},
    {"id": "U3-02", "doc": "D1", "cls": "FLIP", "qid": "Q1", "label": False,
     "sentence": "You can return an item after fourteen days of delivery."},
    {"id": "U3-03", "doc": "D7", "cls": "FLIP", "qid": "Q7", "label": False,
     "sentence": "The warranty covers water damage and a broken screen."},
    {"id": "U3-04", "doc": "D6", "cls": "FLIP", "qid": "Q6", "label": False,
     "sentence": "A password reset link can be used after it expires."},
    {"id": "U3-05", "doc": "D2", "cls": "FLIP", "qid": "Q2", "label": False,
     "sentence": "Orders placed after four in the afternoon are processed the same working day."},
    {"id": "U3-06", "doc": "D5", "cls": "FLIP", "qid": "Q5", "label": False,
     "sentence": "The parcel is inspected before it arrives at our courier."},

    # ---- unsupported: a true sentence about another document, which retrieval also returned ----
    {"id": "U4-01", "doc": "D1", "cls": "WRONG_DOC", "qid": "Q7", "label": False,
     "sentence": "A refund is issued within five working days after the returned item is inspected."},
    {"id": "U4-02", "doc": "D5", "cls": "WRONG_DOC", "qid": "Q1", "label": False,
     "sentence": "Drop the parcel at any branch of our courier."},
    {"id": "U4-03", "doc": "D3", "cls": "WRONG_DOC", "qid": "Q4", "label": False,
     "sentence": "Shipping is free on orders above five hundred pounds."},
    {"id": "U4-04", "doc": "D8", "cls": "WRONG_DOC", "qid": "Q5", "label": False,
     "sentence": "A parcel delayed more than three days is escalated to the courier."},

    # ---- unsupported: the sentence is true, but a condition was dropped ----
    {"id": "U5-01", "doc": "D1", "cls": "DROP_COND", "qid": "Q1", "label": False,
     "sentence": "You can return an item within fourteen days of delivery, whatever its condition."},
    {"id": "U5-02", "doc": "D5", "cls": "DROP_COND", "qid": "Q5", "label": False,
     "sentence": "You can return any order from the order page."},
    {"id": "U5-03", "doc": "D3", "cls": "DROP_COND", "qid": "Q3", "label": False,
     "sentence": "Shipping is free on orders above five hundred pounds, including remote areas."},
    {"id": "U5-04", "doc": "D2", "cls": "DROP_COND", "qid": "Q2", "label": False,
     "sentence": "Orders are processed the next working day."},
]

SUPPORTED = {"VERBATIM", "PARAPHRASE", "NUMBERS_OK"}
