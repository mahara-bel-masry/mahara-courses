# Performance budgets في CI

دبلومة Advanced JavaScript — الدرس 125، كورس 5.

## إيه اللي بيتشغّل

`budget.cjs` بيقارن القياسات بـ`budgets.json` ويطلع نجاح أو فشل، و`tasks.json` فيها القياسات. التجارب بتغطي النجاح، والفشل، والبوابة، والسماحية (tolerance)، والتقرير.

## التشغيل

من جوه الفولدر:

```bash
bash runfinal.sh
```

أو تجربة لوحدها:

```bash
node ex_gate.cjs
```

## الملفات

- `budget.cjs`
- `budgets.json`
- `ex_fail.cjs`
- `ex_gate.cjs`
- `ex_pass.cjs`
- `ex_report.cjs`
- `ex_tolerance.cjs`
- `runfinal.sh`
- `tasks.json`
