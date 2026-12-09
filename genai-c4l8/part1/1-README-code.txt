# كود الدرس 4.8 (الجزء الأول)

Tools and function calling: الموديل بيطلب، والكود بيقرر

الحزمة دي فيها كود الدرس ومخرجاته وتشغيله، زي ما الفيديو اتبنى منها بالظبط.

سطر التشغيل: `provider: local simulated | no account | no network`

## الكود
- `lab/provider_c4l8.py` — The provider seam. Everything the app says to a model goes through one object with the same shape
- `lab/pydantic_version_c4l8.py` — The same schema in pydantic. This file is NOT run in the lab: pydantic is not installed here and the
- `lab/router_c4l8.py` — The local provider's planner: it reads the last user message and proposes one tool call, the way a
- `lab/run_c4l8.py` — Runs a request list through the provider seam, validates every tool call against the schema, and
- `lab/schema_c4l8.py` — Tool schemas, and the validator that checks the model's arguments against them before anything

## المخرجات والتشغيل
- `lab/logs/run_c4l8.json` (2096 بايت)
- `lab/logs/run_c4l8.log` (1432 بايت)

## ملفات الأرقام والمصادر
- `genai-c4l8-sources.txt` (806 بايت)
- `genai-c4l8-run-commands.txt` (391 بايت)

## نص الدرس
- `lesson-script.txt` (37698 بايت) — نفس النص اللي اتسجل منه الصوت

## إزاي تشغّل

من جوّه المجلد:

```
python3 -m venv .venv && . .venv/bin/activate
# ثم شغّل ملف التشغيل اللي في lab/ بالترتيب المكتوب في run-commands.txt
```

مفيش شبكة ومفيش مفاتيح: كل حاجة محلية على جهاز واحد.

كل رقم في الدرس مطبوع في `lab/logs/`.
