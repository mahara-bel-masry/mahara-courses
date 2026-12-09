# بوابات الجودة: Lint وType Check وTest وE2E قبل الدمج

دبلومة Advanced JavaScript — الدرس 105، كورس 4.

## إيه اللي بيتشغّل

أربع بوابات على كود في `src/`: `lint.cjs` و`typecheck.cjs` و`test.cjs` و`e2e.cjs`، و`run_all.cjs` بيشغّلهم كلهم ويجمع النتيجة. `workflow.yml` نموذج لتشغيل نفس البوابات على GitHub Actions، و`ex_fail.cjs` بيشغّل حالة فشل.

## التشغيل

من جوه الفولدر:

```bash
node run_all.cjs
```

أو تجربة لوحدها:

```bash
node ex_fail.cjs
```

## الملفات

- `e2e.cjs`
- `ex_fail.cjs`
- `lint.cjs`
- `run_all.cjs`
- `test.cjs`
- `typecheck.cjs`
- `workflow.yml`
- `src/cart.cjs`
- `src/legacy.cjs`
- `src/money.cjs`
