# إدارة الأسرار ومنع تسريب المفاتيح

دبلومة Advanced JavaScript — الدرس 134، كورس 6.

## إيه اللي بيتشغّل

`scan.cjs` بيمسح `fixtures/` على `patterns.json`، و`redact.cjs` بيخفي، و`decide.cjs` بيقرر، و`rotate.cjs` بيدوّر المفاتيح حسب `rotate.json` و`policy.json`. التجارب بتغطي المسح، والإخفاء، والقرار، والتدوير، والتقرير.

## التشغيل

من جوه الفولدر:

```bash
bash runfinal.sh
```

أو تجربة لوحدها:

```bash
node ex_scan.cjs
```

## الملفات

- `decide.cjs`
- `ex_decide.cjs`
- `ex_redact.cjs`
- `ex_report.cjs`
- `ex_rotate.cjs`
- `ex_scan.cjs`
- `patterns.json`
- `policy.json`
- `redact.cjs`
- `rotate.cjs`
- `rotate.json`
- `runfinal.sh`
- `scan.cjs`
