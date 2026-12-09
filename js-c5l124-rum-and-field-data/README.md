# RUM وبيانات الميدان

دبلومة Advanced JavaScript — الدرس 124، كورس 5.

## إيه اللي بيتشغّل

`rum.cjs` بيجمّع أحداث الميدان من `tasks.json` (beacons، موافقة، جلسات) ويحسب النسب المئوية. التجارب بتغطي الـbeacons، والنسب المئوية، والجلسات، والموافقة (consent)، والتقرير.

## التشغيل

من جوه الفولدر:

```bash
bash runfinal.sh
```

أو تجربة لوحدها:

```bash
node ex_beacons.cjs
```

## الملفات

- `ex_beacons.cjs`
- `ex_consent.cjs`
- `ex_percentiles.cjs`
- `ex_report.cjs`
- `ex_sessions.cjs`
- `rum.cjs`
- `runfinal.sh`
- `tasks.json`
