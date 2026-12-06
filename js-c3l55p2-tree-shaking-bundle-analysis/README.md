# الدرس 55 — الجزء التاني: Tree shaking وbundle analysis

كورس JavaScript التالت، الدرس الخمسة والخمسين، الجزء التاني من اتنين.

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

## ملاحظة على التشغيل

الحزمة دي مش بتيجي بـ`package-lock.json`، فـ`npm install` بيولّد واحد. و`regen.sh` بيحسب كل ملفات الفولدر، فبيضيف سطر الـlock في `sha256sums.txt`. يعني بعد التشغيل `git status` بيبان فيه `node_modules/` و`package-lock.json` و`sha256sums.txt`، والملفات المسلّمة نفسها (السكربتات والنواتج) ما بتتغيرش ولا بايت.
