# كود الدرس 4.9 (الجزء التاني)

الرد اللي شكله من المستند ومفيهوش ولا كلمة منه

الحزمة دي فيها كود الدرس ومخرجاته وتشغيله، زي ما الفيديو اتبنى منها بالظبط.

سطر التشغيل: `generator: simulated extractive generator (no model call, no network)`

## الكود
- `lab/chunk_c4l9.py` — Two chunkers, so the lesson can compare them instead of asserting that one is better.
- `lab/cites_c4l10.py` — The check that runs after the generator, before anything is shown to a person.
- `lab/docs_c4l9.py` — A small corpus of invented support documents, and the questions used to measure retrieval.
- `lab/eval_c4l9.py` — Measures retrieval, not vibes: recall at one, recall at three, and mean reciprocal rank, for both
- `lab/gen_c4l10.py` — The generator for 4.10. This is a SIMULATION, declared: no model is called, no network, no account.
- `lab/index_c4l9.py` — The index. rank_bm25 does the scoring; the tokenizer here decides what a term is, and that choice
- `lab/num_c4l10.py` — The second check: numbers.
- `lab/run_c4l10.py` — Runs the generation + citation check over the same ten questions and the same corpus as 4.9.
- `lab/run_c4l9.py` — Builds both chunkers, indexes them, and prints one row per question plus the counts the lesson
- `lab/scores_c4l10.py` — How much each check catches on its own, and what the two together do.
- `lab/scores_c4l9.py` — Why the one failing question flips between the two chunkers.

## المخرجات والتشغيل
- `lab/logs/run_c4l10.json` (2942 بايت)
- `lab/logs/run_c4l10.log` (1156 بايت)
- `lab/logs/run_c4l9.json` (1871 بايت)
- `lab/logs/run_c4l9.log` (1146 بايت)
- `lab/logs/scores_c4l10.json` (253 بايت)
- `lab/logs/scores_c4l10.log` (1336 بايت)
- `lab/logs/scores_c4l9.log` (1591 بايت)

## ملفات الأرقام والمصادر
- `genai-c4l9-part2-run-commands.txt` (996 بايت)
- `numcheck.txt` (17005 بايت)
- `genai-c4l9-part2-sources.txt` (3122 بايت)

## نص الدرس
- `lesson-script.txt` (33580 بايت) — نفس النص اللي اتسجل منه الصوت

## إزاي تشغّل

من جوّه المجلد:

```
python3 -m venv .venv && . .venv/bin/activate
# ثم شغّل ملف التشغيل اللي في lab/ بالترتيب المكتوب في run-commands.txt
```

مفيش شبكة ومفيش مفاتيح: كل حاجة محلية على جهاز واحد.

كل رقم في الدرس مطبوع في `lab/logs/`، و`numcheck.txt` هو الفحص الميكانيكي للأرقام.
