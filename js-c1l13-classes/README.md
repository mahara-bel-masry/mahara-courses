# الدرس التلتاشر: Classes فوق إيه بالظبط

الكورس الأول من دبلومة الجافاسكريبت المتقدمة (Advanced JavaScript)، الجزء 15 في السلسلة.

## الفيديوهات
- الجزء الأول (29:36): https://youtu.be/8VpFSQOJrmo
- الجزء التاني (28:13): https://youtu.be/jMMDbjLxgRI

## ملخص
الدرس بيشرح الـclass في الجافاسكريبت وإيه اللي تحته بالظبط: إزاي الـclass دالة وprototype، والفرق بينه وبين دالة constructor، والنداء من غير new، والـdead zone، والـmethods اللي مش بتتعد، والوضع الصارم في جسمه، وstatic، والـfields، وترتيب التهيئة بين الأب والابن، وsuper وnew.target، والوراثة من Array، والـclass expression، وتفكيك الـclass بإيدك، والـclass المفتوح من غير privacy، وتمارين وأسئلة.

## محتوى الفولدر
- `chapters-part1.txt` و `chapters-part2.txt`: فصول الفيديوين بالثواني والوقت والعنوان.
- `description-p1.txt` و `description-p2.txt`: وصف الفيديوين.
- `code/`: ملفات الأمثلة (16 ملف `.cjs` وملف `.out` بنفس الاسم لكل واحد)، و`run_log.txt` فيه التشغيل الحقيقي، و`HOW-TO-RUN.txt`.

## الملفات
- `code/callwithoutnew.cjs` (المخرج: `code/callwithoutnew.out`)
- `code/classexpr.cjs` (المخرج: `code/classexpr.out`)
- `code/classhoist.cjs` (المخرج: `code/classhoist.out`)
- `code/classtypeof.cjs` (المخرج: `code/classtypeof.out`)
- `code/classvsfn.cjs` (المخرج: `code/classvsfn.out`)
- `code/ctorreturn.cjs` (المخرج: `code/ctorreturn.out`)
- `code/desugar.cjs` (المخرج: `code/desugar.out`)
- `code/enumerable.cjs` (المخرج: `code/enumerable.out`)
- `code/extendsbuiltin.cjs` (المخرج: `code/extendsbuiltin.out`)
- `code/fieldsinit.cjs` (المخرج: `code/fieldsinit.out`)
- `code/initorder.cjs` (المخرج: `code/initorder.out`)
- `code/newtarget.cjs` (المخرج: `code/newtarget.out`)
- `code/openclass.cjs` (المخرج: `code/openclass.out`)
- `code/staticmembers.cjs` (المخرج: `code/staticmembers.out`)
- `code/strictbody.cjs` (المخرج: `code/strictbody.out`)
- `code/superdetail.cjs` (المخرج: `code/superdetail.out`)

## التشغيل
`cd code` ثم `node classtypeof.cjs` وقارن بـ`classtypeof.out`. التفاصيل في `code/HOW-TO-RUN.txt`.
