# كود الدرس 4.9 (الجزء الأول)

التقطيع مش تفصيلة… هو اللي بيحدد الإجابة

الحزمة دي فيها كود الدرس ومخرجاته وتشغيله، زي ما الفيديو اتبنى منها بالظبط.

سطر التشغيل: `index: local bm25 | no network | no account`

## الكود
- `lab/chunk_c4l9.py` — Two chunkers, so the lesson can compare them instead of asserting that one is better.
- `lab/docs_c4l9.py` — A small corpus of invented support documents, and the questions used to measure retrieval.
- `lab/eval_c4l9.py` — Measures retrieval, not vibes: recall at one, recall at three, and mean reciprocal rank, for both
- `lab/index_c4l9.py` — The index. rank_bm25 does the scoring; the tokenizer here decides what a term is, and that choice
- `lab/run_c4l9.py` — Builds both chunkers, indexes them, and prints one row per question plus the counts the lesson
- `lab/scores_c4l9.py` — Why the one failing question flips between the two chunkers.

## المخرجات والتشغيل
- `lab/logs/run_c4l9.json` (1871 بايت)
- `lab/logs/run_c4l9.log` (1146 بايت)
- `lab/logs/scores_c4l9.log` (1591 بايت)

## ملفات الأرقام والمصادر
- `genai-c4l9-sources.txt` (2540 بايت)
- `numcheck.txt` (16880 بايت)
- `genai-c4l9-run-commands.txt` (568 بايت)

## نص الدرس
- `lesson-script.txt` (34007 بايت) — نفس النص اللي اتسجل منه الصوت

## إزاي تشغّل

من جوّه المجلد:

```
python3 -m venv .venv && . .venv/bin/activate
# ثم شغّل ملف التشغيل اللي في lab/ بالترتيب المكتوب في run-commands.txt
```

مفيش شبكة ومفيش مفاتيح: كل حاجة محلية على جهاز واحد.

كل رقم في الدرس مطبوع في `lab/logs/`، و`numcheck.txt` هو الفحص الميكانيكي للأرقام.
