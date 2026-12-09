# كود الدرس 4.8 (الجزء التاني)

الأداة سهلة والدورة هي اللي بتصعّب

الحزمة دي فيها كود الدرس ومخرجاته وتشغيله، زي ما الفيديو اتبنى منها بالظبط.

سطر التشغيل: `provider: local simulated | no account | no network`

## الكود
- `lab/agent_c4l8.py` — The loop, and the only place that decides whether a tool call runs. Every rule that stops the run
- `lab/planner_c4l8.py` — The local provider's planner for a task that takes several steps. It reads the whole message list:
- `lab/provider_c4l8.py` — The provider seam. Everything the app says to a model goes through one object with the same shape
- `lab/run_c4l8b.py` — Runs four tasks through the loop and prints one row per step plus the counts the lesson quotes.
- `lab/schema_c4l8.py` — Tool schemas, and the validator that checks the model's arguments against them before anything
- `lab/tools_c4l8.py` — The three tools the agent is allowed to call, and the tiny fake store behind them. Nothing here

## المخرجات والتشغيل
- `lab/logs/run_c4l8b.json` (2241 بايت)
- `lab/logs/run_c4l8b.log` (1550 بايت)

## ملفات الأرقام والمصادر
- `genai-c4l8-sources.txt` (874 بايت)
- `numcheck.txt` (6267 بايت)
- `genai-c4l8-run-commands.txt` (324 بايت)

## نص الدرس
- `lesson-script.txt` (37146 بايت) — نفس النص اللي اتسجل منه الصوت

## إزاي تشغّل

من جوّه المجلد:

```
python3 -m venv .venv && . .venv/bin/activate
# ثم شغّل ملف التشغيل اللي في lab/ بالترتيب المكتوب في run-commands.txt
```

مفيش شبكة ومفيش مفاتيح: كل حاجة محلية على جهاز واحد.

كل رقم في الدرس مطبوع في `lab/logs/`، و`numcheck.txt` هو الفحص الميكانيكي للأرقام.
