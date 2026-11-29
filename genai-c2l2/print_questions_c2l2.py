# C2 L2: print the 8 questions with the right document, as quoted in the lesson.
# Reads QUESTIONS from ingest_pipeline_c2l2.py source (no model import needed).
import ast
src = open("ingest_pipeline_c2l2.py", encoding="utf-8").read()
for node in ast.parse(src).body:
    if isinstance(node, ast.Assign) and node.targets[0].id == "QUESTIONS":
        QUESTIONS = ast.literal_eval(node.value)
for k, (q, g) in enumerate(QUESTIONS, 1):
    print("س%d: %s | المستند الصح: %s" % (k, q, g))
