# الدرس الحداشر: Arrow functions، ليه this مختلف

الكورس الأول من دبلومة الجافاسكريبت المتقدمة (Advanced JavaScript)، الجزء 13 في السلسلة.

## الفيديوهات
- الجزء الأول (26:55): https://youtu.be/47J9VrLsXQk
- الجزء التاني (27:48): https://youtu.be/8aDnX2-rO1o

## ملخص
الدرس بيشرح إزاي الـarrow functions بتتكتب، وإزاي this فيها بتتورث من الدالة اللي حواليها (lexical this)، وسلسلة الـarrow، وليه arrow كـmethod على كائن بتفقد الكائن، وإيه اللي بيحصل لـcall وapply وbind مع الـarrow، وليه الـarrow مش constructor وما عندهاش arguments ولا prototype، وفرق الـhoisting، وفقد this في handlers الـclass وحل field بـarrow، وarrow على الـprototype، والـemitter، وسلوك الـarrow مع async، وإصلاحات this، وإمتى الدالة العادية هي الأنسب، وتمارين وأسئلة.

## محتوى الفولدر
- `chapters-part1.txt` و `chapters-part2.txt`: فصول الفيديوين بالثواني والوقت والعنوان.
- `description-p1.txt` و `description-p2.txt`: وصف الفيديوين.
- `code/`: ملفات الأمثلة (16 ملف `.cjs` وملف `.out` بنفس الاسم لكل واحد)، و`run_log.txt` فيه التشغيل الحقيقي، و`HOW-TO-RUN.txt`.

## ترتيب الملفات في الدرس
1. `code/arrowsyntax.cjs` (المخرج: `code/arrowsyntax.out`)
2. `code/arrowobject.cjs` (المخرج: `code/arrowobject.out`)
3. `code/arrowlexical.cjs` (المخرج: `code/arrowlexical.out`)
4. `code/arrownest.cjs` (المخرج: `code/arrownest.out`)
5. `code/arrowmethod.cjs` (المخرج: `code/arrowmethod.out`)
6. `code/arrowtools.cjs` (المخرج: `code/arrowtools.out`)
7. `code/arrownew.cjs` (المخرج: `code/arrownew.out`)
8. `code/arrowargs.cjs` (المخرج: `code/arrowargs.out`)
9. `code/arrowhoist.cjs` (المخرج: `code/arrowhoist.out`)
10. `code/classbroken.cjs` (المخرج: `code/classbroken.out`)
11. `code/classfield.cjs` (المخرج: `code/classfield.out`)
12. `code/protoarrow.cjs` (المخرج: `code/protoarrow.out`)
13. `code/emitter.cjs` (المخرج: `code/emitter.out`)
14. `code/asyncarrow.cjs` (المخرج: `code/asyncarrow.out`)
15. `code/arrowfix.cjs` (المخرج: `code/arrowfix.out`)
16. `code/whennot.cjs` (المخرج: `code/whennot.out`)

## التشغيل
`cd code` ثم `node arrowsyntax.cjs` وقارن بـ`arrowsyntax.out`. التفاصيل في `code/HOW-TO-RUN.txt`.
