# عرض اللستات الطويلة من غير تقل

دبلومة Advanced JavaScript — الدرس 116، كورس 5.

## إيه اللي بيتشغّل

`list.cjs` بيقرا `recording.json` (ارتفاع الشاشة وارتفاع الصف) ويحسب نافذة الصفوف الظاهرة والـ offset. التجارب بتغطي حالة قبل، وحالة بعد، والـ scroll، والتقرير.

## التشغيل

من جوه الفولدر:

```bash
bash runfinal.sh
```

`runfinal.sh` في الريبو نسخة متنقلة من السكربت اللي في الدرس: المسارات بتتحدد من مكان الفولدر بدل مسارات مطلقة، والمنطق نفسه.

أو تجربة لوحدها:

```bash
node ex_scroll.cjs
```

## الملفات

- `ex_after.cjs`
- `ex_before.cjs`
- `ex_report.cjs`
- `ex_scroll.cjs`
- `list.cjs`
- `recording.json`
- `runfinal.sh`
