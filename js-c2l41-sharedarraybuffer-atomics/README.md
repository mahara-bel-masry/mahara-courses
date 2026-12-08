# الدرس الواحد والأربعين — الكورس التاني: SharedArrayBuffer و Atomics

كود الدرس اللي اشتغل في الفيديو، وناتج كل ملف زي ما طبع، واللاب بتاعه.

## اللي في الفولدر

- `code/` — تمنتاشر ملف تشغيل (`.mjs`)، وناتج كل ملف في ملف `.out` بنفس الاسم، ومعاهم `runs.log` و`sha256sums.txt` و`lab-and-runs.md`.
- `lesson-41-card-text.pdf` — نص كل كروت الدرس (229 كارت: 169 كارت سرد + 60 كارت كود) بترتيب الفيديو، على 13 قسم.
- `card-text.txt` — نفس الكروت، سطر لكل كارت، من غير ترقيم.

## إزاي تشغّل

```bash
cd code
node sab_basic.mjs
```

كل ملف مستقل، وبيطبع ناتجه على الشاشة. مفيش ملف محتاج ملف تاني ولا أي مكتبة من برّه — كل حاجة من `node:worker_threads` والأنواع المدمجة.

عشان تشوف كل الملفات بتطبع نفس النواتج المحفوظة:

```bash
cd code
for f in *.mjs; do node "$f" > "/tmp/${f%.mjs}.out"; cmp -s "${f%.mjs}.out" "/tmp/${f%.mjs}.out" && echo "same: $f"; done
```

## الملفات والنواتج

| الملف | بيعمل إيه | الناتج |
|---|---|---|
| `atomic_update.mjs` | التحديث الذري: الخيط بيقرا ثم يستنى ثم يجمع بـ Atomics.add، وخيطين على نفس المخزن. | `atomic_update.out` — 2 سطر |
| `atomics_add.mjs` | Atomics.add: قراية قبل وبعد تلات جمعات. | `atomics_add.out` — 2 سطر |
| `atomics_compare_exchange.mjs` | Atomics.compareExchange: مقارنة ناجحة ومقارنة فاشلة. | `atomics_compare_exchange.out` — 3 سطر |
| `atomics_exchange.mjs` | Atomics.exchange: القيمة القديمة اللي رجعت والقيمة الجديدة. | `atomics_exchange.out` — 2 سطر |
| `atomics_is_lock_free.mjs` | Atomics.isLockFree على تلات أحجام. | `atomics_is_lock_free.out` — 3 سطر |
| `atomics_store_load.mjs` | Atomics.store و Atomics.load: كتابة في مكان وقراية المكانين. | `atomics_store_load.out` — 2 سطر |
| `lab_shared_counter.mjs` | اللاب: عدّاد مشترك بتلات خيوط، كل خيط بيجمع خمس تلاف، والمجموع المطبوع. | `lab_shared_counter.out` — 5 سطر |
| `lost_update.mjs` | فقدان التحديث: قراية ثم انتظار ثم كتابة، وخيطين بيضيعوا تحديثات. | `lost_update.out` — 2 سطر |
| `sab_basic.mjs` | أبسط مخزن مشترك: خيط واحد بيجمع ألف مرة على مكان واحد، والرئيسي بيقرا الناتج. | `sab_basic.out` — 2 سطر |
| `sab_layout.mjs` | شكل الذاكرة: ستاشر بايت وأربع أماكن، والقيمة بتتخزن في المكان مش في البايت. | `sab_layout.out` — 4 سطر |
| `sab_post_no_transfer.mjs` | الإرسال من غير نقل: المخزن بيتبعت زي ما هو والحجم بيفضل ثابت. | `sab_post_no_transfer.out` — 2 سطر |
| `sab_share_workers.mjs` | خيطين على نفس المخزن، كل واحد بيجمع ألفين وخمسمية مرة. | `sab_share_workers.out` — 2 سطر |
| `sab_vs_buffer.mjs` | الفرق بين ArrayBuffer عادي و SharedArrayBuffer: الخيط بيكتب في الاتنين، والرئيسي بيشوف المشترك بس. | `sab_vs_buffer.out` — 2 سطر |
| `scenario_before.mjs` | السيناريو قبل: صندوق عادي مش مشترك، فالصندوق في الرئيسي بيفضل صفر. | `scenario_before.out` — 3 سطر |
| `scenario_fixed.mjs` | السيناريو بعد: نفس السيناريو بمخزن مشترك وعملية ذرية. | `scenario_fixed.out` — 2 سطر |
| `wait_notify.mjs` | الانتظار والتنبيه: خيط مستني والرئيسي بينبّه، ونتيجة الانتظار وعدد اللي اتنبهوا. | `wait_notify.out` — 3 سطر |
| `wait_on_main.mjs` | الانتظار على الخيط الرئيسي وترتيب السطور اللي بتطبع. | `wait_on_main.out` — 2 سطر |
| `wait_timeout.mjs` | Atomics.wait بمهلة: المهلة بتنتهي والقيمة زي ما هي. | `wait_timeout.out` — 2 سطر |

مجموع السطور المطبوعة في النواتج: 45 سطر.

## ملاحظات

- الفيديو اتسجل على **Node v26.13.1** على **Linux**، والمنطقة الزمنية القاهرة، والتاريخ مطبوع في `code/runs.log`.
- كل ملف اتشغل مرتين في وقت التسجيل، والناتج التاني طابق الأول حرف بحرف في التمنتاشر ملف كلهم — يعني مفيش رقم عشوائي ولا توقيت في النواتج.
- `code/sha256sums.txt` فيه بصمة كل ملف، وتقدر تتأكد منها بـ `cd code && sha256sum -c sha256sums.txt`.
- `code/lab-and-runs.md` فيه كود كل ملف وناتجه جنب بعض، وكلام اللاب مكتوب بالتفصيل.
- التمنتاشر ملف اتشغلوا تاني على Node v22.23.5، والنواتج طلعت مطابقة للمحفوظ في كل الملفات — فالدرس مش متعلّق بإصدار واحد.

## المصدر

الكود والنواتج والنص هنا هما ملفات الدرس الأصلية اللي الفيديو اتبنى منها، مش إعادة كتابة من مشاهدة الفيديو.
