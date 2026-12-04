# الدرس الاتناشر: Prototypes، سلسلة الوراثة الحقيقية

الكورس الأول من دبلومة الجافاسكريبت المتقدمة (Advanced JavaScript)، الجزء 14 في السلسلة.

## الفيديوهات
- الجزء الأول (25:08): https://youtu.be/f4Q--RI3qPM
- الجزء التاني (25:54): https://youtu.be/JQV3t-48No8

## ملخص
الدرس بيشرح إزاي الكائن بيلاقي حاجة مش موجودة فيه بالبحث في سلسلة الـprototype، وإزاي تبني سلسلة بـObject.create، وكائن من غير أب، والفرق بين prototype و__proto__، والدالة المشتركة والذاكرة، والوراثة بالـprototype والـconstructor، والكلاس وextends وsuper، وinstanceof وisPrototypeOf، والسلاسل الجاهزة، وتلويث Object.prototype، وقياس عمق البحث، وتمارين وأسئلة.

## محتوى الفولدر
- `chapters-part1.txt` و `chapters-part2.txt`: فصول الفيديوين بالثواني والوقت والعنوان.
- `description-p1.txt` و `description-p2.txt`: وصف الفيديوين.
- `code/`: ملفات الأمثلة (18 ملف `.cjs` وملف `.out` بنفس الاسم لكل واحد)، و`run_log.txt` فيه التشغيل الحقيقي، و`HOW-TO-RUN.txt`.

## الملفات
- `code/builtinchain.cjs` (المخرج: `code/builtinchain.out`)
- `code/chaindepth.cjs` (المخرج: `code/chaindepth.out`)
- `code/classugar.cjs` (المخرج: `code/classugar.out`)
- `code/constructorfix.cjs` (المخرج: `code/constructorfix.out`)
- `code/create.cjs` (المخرج: `code/create.out`)
- `code/ctorproto.cjs` (المخرج: `code/ctorproto.out`)
- `code/extendschain.cjs` (المخرج: `code/extendschain.out`)
- `code/inherit.cjs` (المخرج: `code/inherit.out`)
- `code/instancecheck.cjs` (المخرج: `code/instancecheck.out`)
- `code/lookup.cjs` (المخرج: `code/lookup.out`)
- `code/nullproto.cjs` (المخرج: `code/nullproto.out`)
- `code/owncheck.cjs` (المخرج: `code/owncheck.out`)
- `code/pollution.cjs` (المخرج: `code/pollution.out`)
- `code/protobasic.cjs` (المخرج: `code/protobasic.out`)
- `code/protovsproto.cjs` (المخرج: `code/protovsproto.out`)
- `code/shadow.cjs` (المخرج: `code/shadow.out`)
- `code/sharedmethod.cjs` (المخرج: `code/sharedmethod.out`)
- `code/toolsproto.cjs` (المخرج: `code/toolsproto.out`)

## التشغيل
`cd code` ثم `node protobasic.cjs` وقارن بـ`protobasic.out`. التفاصيل في `code/HOW-TO-RUN.txt`.
