# الدرس الأربعتاشر: Private fields وstatic blocks وaccessors

الكورس الأول من دبلومة الجافاسكريبت المتقدمة (Advanced JavaScript)، الجزء 16 في السلسلة.

## الفيديوهات
- الجزء الأول (27:56): https://youtu.be/e3wBUhJRT_k
- الجزء التاني (29:10): https://youtu.be/fgUY7H19sbU

## ملخص
الدرس بيشرح الحقول الخاصة بعلامة الهاش في الـclass: إزاي بتتقفل من بره، والفرق بينها وبين الشرطة التحتية، والـmethods الخاصة والـstatic الخاص، وفحص الانتماء بالهاش in، وليه الابن مش بيشوف حقل الأب، وليه Proxy وdescriptor ما بيلمسوهاش، وstatic block، وget وset والتحقق في الـsetter، وaccessor خاص، والمقارنة مع WeakMap والـclosure، وضياع الحقل الخاص في النسخ والتسلسل، وترتيب التهيئة، وتمارين وأسئلة.

## محتوى الفولدر
- `chapters-part1.txt` و `chapters-part2.txt`: فصول الفيديوين بالثواني والوقت والعنوان.
- `description-p1.txt` و `description-p2.txt`: وصف الفيديوين.
- `code/`: ملفات الأمثلة (16 ملف `.cjs` وملف `.out` بنفس الاسم لكل واحد)، و`run_log.txt` فيه التشغيل الحقيقي، و`HOW-TO-RUN.txt`.

## الملفات
- `code/accessorvalidate.cjs` (المخرج: `code/accessorvalidate.out`)
- `code/brandcheck.cjs` (المخرج: `code/brandcheck.out`)
- `code/closureprivate.cjs` (المخرج: `code/closureprivate.out`)
- `code/getonly.cjs` (المخرج: `code/getonly.out`)
- `code/getset.cjs` (المخرج: `code/getset.out`)
- `code/initorderpriv.cjs` (المخرج: `code/initorderpriv.out`)
- `code/privateaccessor.cjs` (المخرج: `code/privateaccessor.out`)
- `code/privatebasic.cjs` (المخرج: `code/privatebasic.out`)
- `code/privatecopy.cjs` (المخرج: `code/privatecopy.out`)
- `code/privateinherit.cjs` (المخرج: `code/privateinherit.out`)
- `code/privatemethods.cjs` (المخرج: `code/privatemethods.out`)
- `code/privatenotproperty.cjs` (المخرج: `code/privatenotproperty.out`)
- `code/staticblock.cjs` (المخرج: `code/staticblock.out`)
- `code/staticprivate.cjs` (المخرج: `code/staticprivate.out`)
- `code/underscorevsprivate.cjs` (المخرج: `code/underscorevsprivate.out`)
- `code/weakmapold.cjs` (المخرج: `code/weakmapold.out`)

## التشغيل
`cd code` ثم `node privatebasic.cjs` وقارن بـ`privatebasic.out`. التفاصيل في `code/HOW-TO-RUN.txt`.
