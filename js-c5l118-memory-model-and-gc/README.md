# نموذج الذاكرة والكنس

دبلومة Advanced JavaScript — الدرس 118، كورس 5.

## إيه اللي بيتشغّل

`heap.cjs` بيبني الرسم البياني للأوبجكتس ويحسب اللي وصله من الجذور (reachability)، و`recording.json` فيه أرقام العُقد والأورفانز وحجم الدورة. التجارب بتغطي الكومة والوصول، والدورة (cycle)، والكاش اللي بيمسك مراجع، والتقرير.

## التشغيل

من جوه الفولدر:

```bash
bash runfinal.sh
```

أو تجربة لوحدها:

```bash
node ex_heap.cjs
```

## الملفات

- `ex_cache.cjs`
- `ex_cycle.cjs`
- `ex_heap.cjs`
- `ex_report.cjs`
- `heap.cjs`
- `recording.json`
- `runfinal.sh`
