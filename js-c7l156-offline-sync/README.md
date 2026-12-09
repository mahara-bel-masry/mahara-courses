# الوضع بدون اتصال: Offline وsync

دبلومة Advanced JavaScript — الدرس 156، كورس 7.

## إيه اللي بيتشغّل

`feed.cjs` فيه ست عمليات كتابة ثابتة، منهم تلاتة بيحصلوا والشبكة قاطعة، وواحدة بتتكرر بعد الرجوع.
`offline_style.cjs` بيكتب على السيرفر على طول، فالتعديل بيضيع والشبكة قاطعة.
`queue_style.cjs` بيحفظ التعديل في طابور محلي، وينفذه بالترتيب لما الشبكة ترجع، ويرمي المكرر.
والتجارب بتقارن الاتنين: اتحفظ كام، واترجع كام، ومكرر اترمى كام.

## التشغيل

من جوه الفولدر:

```bash
bash runfinal.sh
```

أو تجربة لوحدها:

```bash
node ex_compare.cjs
```

## الملفات

- `ex_offline.cjs`
- `ex_queue.cjs`
- `ex_compare.cjs`
- `feed.cjs`
- `offline_style.cjs`
- `queue_style.cjs`
- `runfinal.sh`
