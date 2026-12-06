# الدرس 55 — الجزء الأول: Tree shaking وbundle analysis

كورس JavaScript التالت، الدرس الخمسة والخمسين، الجزء الأول من اتنين.

## اللي في الفولدر

- `code/` — حزمة الدرس زي ما المنتج سلّمها: ست تجارب (`ex_*.mjs`)، وكل تجربة ناتجها في `ex_*.out` جنبها، ومشروع Vite صغير (`src/`، `index.html`، `vite.config.js`)، وأداة البناء `tools/build-entry.mjs`، ومعاهم `regen.sh` و`sha256sums.txt`.
- `description.md` — وصف الفيديو زي ما المنتج كتبه.

ملفات الناتج `.out` ساكنة جنب السكربتات في `code/` عن قصد: `regen.sh` بيكتبها هناك وبيحسب `sha256sums.txt` عليها، فنقلها مكان تاني بيكسر التشغيل والتحقق.

## التشغيل

```sh
cd code
npm install
sh regen.sh
```

`regen.sh` بيشغّل الست تجارب، بيكتب ناتج كل واحدة في `ex_*.out`، بيعيد بناء `sha256sums.txt`، وبعدين بيطبع `REGENOK`.

## التحقق

```sh
cd code
sha256sum -c sha256sums.txt
```

## ملاحظة على التشغيل

الحزمة دي مش بتيجي بـ`package-lock.json`، فـ`npm install` بيولّد واحد. و`regen.sh` بيحسب كل ملفات الفولدر، فبيضيف سطر الـlock في `sha256sums.txt`. يعني بعد التشغيل `git status` بيبان فيه `node_modules/` و`package-lock.json` و`sha256sums.txt`، والملفات المسلّمة نفسها (السكربتات والنواتج) ما بتتغيرش ولا بايت.
