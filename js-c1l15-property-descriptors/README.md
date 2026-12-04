# الدرس الخمستاشر: Property descriptors وgetters/setters

الكورس الأول من دبلومة الجافاسكريبت المتقدمة (Advanced JavaScript)، الجزء 17 في السلسلة.

## الفيديوهات
- الجزء الأول (28:08): https://youtu.be/q1UHW5QBn50
- الجزء التاني (28:48): https://youtu.be/WOm45TxsAdY

## ملخص
الدرس بيشرح بطاقة كل خاصية في الجافاسكريبت: الأعلام value وwritable وenumerable وconfigurable، وإيه اللي بيحصل لما التعريف بيتم من غير أعلام، وإزاي كل علم بيغير القراءة والكتابة والمسح، والـaccessor بـget وset، والفرق بين القيمة والـaccessor، ودرجات القفل preventExtensions وseal وfreeze، والتجميد العميق، ونسخ الـaccessor، وتعريف الخصائص مرة واحدة، والـsetter الموروث، والـgetter الكسول، وlength في المصفوفة، وتمارين وأسئلة.

## محتوى الفولدر
- `chapters-part1.txt` و `chapters-part2.txt`: فصول الفيديوين بالثواني والوقت والعنوان.
- `description-p1.txt` و `description-p2.txt`: وصف الفيديوين.
- `code/`: ملفات الأمثلة (16 ملف `.cjs` وملف `.out` بنفس الاسم لكل واحد)، و`run_log.txt` فيه التشغيل الحقيقي، و`HOW-TO-RUN.txt`.

## الملفات
- `code/accessorprop.cjs` (المخرج: `code/accessorprop.out`)
- `code/arraylength.cjs` (المخرج: `code/arraylength.out`)
- `code/builtindesc.cjs` (المخرج: `code/builtindesc.out`)
- `code/configurablefalse.cjs` (المخرج: `code/configurablefalse.out`)
- `code/copyaccessors.cjs` (المخرج: `code/copyaccessors.out`)
- `code/datavsaccessor.cjs` (المخرج: `code/datavsaccessor.out`)
- `code/deepfreeze.cjs` (المخرج: `code/deepfreeze.out`)
- `code/definedefaults.cjs` (المخرج: `code/definedefaults.out`)
- `code/definemany.cjs` (المخرج: `code/definemany.out`)
- `code/descbasic.cjs` (المخرج: `code/descbasic.out`)
- `code/enumerablefalse.cjs` (المخرج: `code/enumerablefalse.out`)
- `code/freezeseal.cjs` (المخرج: `code/freezeseal.out`)
- `code/inheritedsetter.cjs` (المخرج: `code/inheritedsetter.out`)
- `code/inheritedwrite.cjs` (المخرج: `code/inheritedwrite.out`)
- `code/lazygetter.cjs` (المخرج: `code/lazygetter.out`)
- `code/writablefalse.cjs` (المخرج: `code/writablefalse.out`)

## التشغيل
`cd code` ثم `node descbasic.cjs` وقارن بـ`descbasic.out`. التفاصيل في `code/HOW-TO-RUN.txt`.
