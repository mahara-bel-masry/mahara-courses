# الدرس 57 — الجزء التاني: TypeScript ٢: interfaces وunions وnarrowing

كورس JavaScript التالت، الدرس السبعة والخمسين، الجزء التاني من اتنين.

## اللي في الفولدر

- `code/` — حزمة الدرس زي ما المنتج سلّمها: التجارب (`ex_*.mjs`)، وكل تجربة ناتجها في `ex_*.out` جنبها، ومعاهم `regen.sh` و`sha256sums.txt` وباقي ملفات المشروع.
- `description.md` — وصف الفيديو زي ما المنتج كتبه.

ملفات الناتج `.out` ساكنة جنب السكربتات في `code/` عن قصد: `regen.sh` بيكتبها هناك وبيحسب `sha256sums.txt` عليها، فنقلها مكان تاني بيكسر التشغيل والتحقق.

## التشغيل

```sh
cd code
npm install
sh regen.sh
```

`regen.sh` بيشغّل التجارب، بيكتب ناتج كل واحدة في `ex_*.out`، بيعيد بناء `sha256sums.txt`، وبعدين بيطبع `REGENOK`.

## التحقق

```sh
cd code
sha256sum -c sha256sums.txt
```
