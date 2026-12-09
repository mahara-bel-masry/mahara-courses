# تنقية المحتوى ومنع تلاعب الصفحة

دبلومة Advanced JavaScript — الدرس 138، كورس 6.

## إيه اللي بيتشغّل

`sanitize.cjs` بتنقية المحتوى، و`clobber.cjs` لتلاعب الصفحة، و`check.cjs` للفحص مقابل `allowlist.json`، والحالات في `cases.json`. التجارب بتغطي الفحص، والتلاعب، والـURL، والنص، والتقرير.

## التشغيل

من جوه الفولدر:

```bash
bash runfinal.sh
```

أو تجربة لوحدها:

```bash
node ex_check.cjs
```

## الملفات

- `allowlist.json`
- `cases.json`
- `check.cjs`
- `clobber.cjs`
- `ex_check.cjs`
- `ex_clobber.cjs`
- `ex_report.cjs`
- `ex_text.cjs`
- `ex_url.cjs`
- `runfinal.sh`
- `sanitize.cjs`
