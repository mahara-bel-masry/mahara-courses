# التسريبات والتشخيص بالدليل

دبلومة Advanced JavaScript — الدرس 119، كورس 5.

## إيه اللي بيتشغّل

`heap.cjs` بيبني الأوبجكتس والمراجع اللي بينهم (handlers ودورات) ويحسب اللي فضل عايش، و`recording.json` فيه بيانات الحالة. التجارب بتغطي التسريب، والإصلاح، والـ snapshot، والتقرير.

## التشغيل

من جوه الفولدر:

```bash
bash runfinal.sh
```

أو تجربة لوحدها:

```bash
node ex_leak.cjs
```

## الملفات

- `ex_cache.cjs`
- `ex_cycle.cjs`
- `ex_fix.cjs`
- `ex_heap.cjs`
- `ex_leak.cjs`
- `ex_report.cjs`
- `ex_snapshot.cjs`
- `heap.cjs`
- `recording.json`
- `runfinal.sh`
