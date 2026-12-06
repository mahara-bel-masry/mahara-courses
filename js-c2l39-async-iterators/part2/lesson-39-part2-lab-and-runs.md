# الدرس ٣٩ الجزء التاني: اللاب والنواتج الخام

الملف ده بيجمع كود كل ملف في الحزمة مع الناتج بتاعه زي ما طلع من التشغيل، وحزمة الجزء الأول متجمّدة لوحدها.

الحزمة فيها ست ملفات تجارب: الأول لمصدر صفحات ليه نهاية، والتاني لمصدر مالوش نهاية، والتالت للخطوات اليدوية، والرابع لخطأ في المولد، والخامس للوقوف بدري، والسادس لكائن غير متزامن، ومعاهم سكريبت توليد وملف بصمات، وحزمة الجزء التاني متجمّدة لوحدها.

أمر التحقق من البصمات من جوه مجلد التشغيل:

```
sh regen.sh && echo REGENOK
```

المطلوب سطر واحد فيه REGENOK. ولو السطر مش موجود، أي حكم بعده مش مسند. وخد نسخة من مجلد النواتج قبل إعادة التوليد، وبعدها قارن الملفات بالنسخة.

ملف قايمة الملفات فيه تلتاشر سطر، والمجلد كله فيه أربعتاشر مدخل في المستوى الأول، والناقص في القايمة ملف البصمات.

## خطوات اللاب

1. افتح مجلد الحزمة، واتأكد إن ست ملفات تجارب موجودة ومعاهم سكريبت التوليد.

2. شغّل تجربة الصفحات، وسجّل عدد الصفحات، وعدد العناصر، ورقم آخر صفحة.

3. شغّل تجربة المصدر اللي مالوش نهاية، وسجّل عدد الصفحات قبل الوقوف، وعدد العناصر.

4. شغّل تجربة الخطوات اليدوية، وسجّل علامة النهاية في أول خطوة وفي الخطوة الرابعة.

5. شغّل تجربة الخطأ، وسجّل اسم الخطأ، ورسالته، وعدد القيم قبل الخطأ.

6. شغّل تجربة الوقوف بدري، وسجّل عدد القيم اللي اتقرت، وإن التنظيف اشتغل.

7. شغّل تجربة الكائن غير المتزامن، وسجّل عدد القيم، والمجموع.

8. شغّل سكريبت التوليد من جوه المجلد، واتأكد إن سطر النجاح اطبع، وقارن البصمات.

9. قارن كل سطر في النواتج بملف البصمات، ولو فيه فرق اكتبه في التسليم.

10. اكتب في ملف التسليم جدول فيه كل تجربة، والأرقام اللي طلعت منها، والحكم اللي بتوصله.

11. راجع الجدول على الدرس، واتأكد إن كل حكم وراه سطر مطبوع.

## exp_break.cjs

```
async function* infinite() {
  let i = 0;
  while (true) {
    i += 1;
    yield { page: i, items: 3 };
  }
}
(async () => {
  let count = 0, items = 0;
  for await (const p of infinite()) {
    count += 1;
    items += p.items;
    if (count === 3) break;
  }
  console.log('pages ' + count);
  console.log('items ' + items);
  console.log('stopped early true');
})();
```

## exp_break.out

```
pages 3
items 9
stopped early true
```

## exp_error.cjs

```
async function* source() {
  yield 1;
  throw new Error('boom');
}
(async () => {
  let got = 0;
  try {
    for await (const v of source()) {
      got += 1;
    }
    console.log('finished ok');
  } catch (e) {
    console.log('error ' + e.name);
    console.log('message ' + e.message);
  }
  console.log('values before error ' + got);
})();
```

## exp_error.out

```
error Error
message boom
values before error 1
```

## exp_manual.cjs

```
async function* source() {
  for (let i = 1; i <= 3; i++) yield i;
}
(async () => {
  const it = source();
  const a = await it.next();
  const b = await it.next();
  const c = await it.next();
  const d = await it.next();
  console.log('value1 ' + a.value);
  console.log('done1 ' + a.done);
  console.log('value3 ' + c.value);
  console.log('done4 ' + d.done);
  console.log('steps 4');
})();
```

## exp_manual.out

```
value1 1
done1 false
value3 3
done4 true
steps 4
```

## exp_pages.cjs

```
const pages = [3, 3, 3, 3, 3];
async function* source() {
  for (let i = 0; i < pages.length; i++) {
    yield { page: i + 1, items: pages[i] };
  }
}
(async () => {
  let count = 0, items = 0;
  for await (const p of source()) {
    count += 1;
    items += p.items;
  }
  console.log('pages ' + count);
  console.log('items ' + items);
  console.log('last page ' + pages.length);
})();
```

## exp_pages.out

```
pages 5
items 15
last page 5
```

## exp_promises.cjs

```
(async () => {
  const arr = [Promise.resolve(1), Promise.resolve(2), Promise.resolve(3)];
  let seen = 0;
  for await (const v of arr) {
    seen += 1;
  }
  console.log('values seen ' + seen);
  const obj = { async *[Symbol.asyncIterator]() { yield 7; yield 8; } };
  let sum = 0;
  for await (const v of obj) sum += v;
  console.log('sum ' + sum);
  console.log('async iterable true');
})();
```

## exp_promises.out

```
values seen 3
sum 15
async iterable true
```

## exp_return.cjs

```
let cleaned = false;
async function* source() {
  try {
    for (let i = 1; i <= 5; i++) yield i;
  } finally {
    cleaned = true;
  }
}
(async () => {
  let got = 0;
  for await (const v of source()) {
    got += 1;
    if (got === 2) break;
  }
  console.log('values read ' + got);
  console.log('cleanup ran ' + cleaned);
  console.log('closed early true');
})();
```

## exp_return.out

```
values read 2
cleanup ran true
closed early true
```

## regen.sh

```
#!/bin/sh
set -e
cd "$(dirname "$0")"
for f in exp_*.cjs; do
  node "$f" > "${f%.cjs}.out"
done
echo REGENOK
```

## sha256sums.txt

```
acdef94f74650f9297789ae5d6ecbc8c507c081311e9992a964a4b99b45dacac  exp_break.cjs
d1ac6c9cad7cac75d394403aae13d1dcb6a800b35d29a215cfce5b64dfa7910e  exp_break.out
c64a2ee36144e1ad52cf191cae45917b9ba94e9bcdf1f632ae48f794c7b4f8ea  exp_error.cjs
306040389eca177f0ac30a6877cb7e600990e3a0c969d20ecc6ba448dd9f529b  exp_error.out
6071da5272acaf42d093e10f6887ff7b5ed960becf05d6bce1d16f6a5105bb7d  exp_manual.cjs
62a736d03c0ee2f8907c44d527b1025ae13e4851c6fe8b6af5798a111fc55fd1  exp_manual.out
05a9132bd44a9ca770ab4da9a8a1d21670d2b8b11eb8dd16c62a9efcd821b74d  exp_pages.cjs
3be3beb384cdd045636fe28d799c2569efed64748c0551d345a7e6aa21da5ed5  exp_pages.out
0abe2db75af29ad9cc4bd60e6661cda07bcebec8f3ff407042edce94b5b0f478  exp_promises.cjs
a6746580d44799a3ab40f81187109ed29358403961c0b2980a9388be4508c00d  exp_promises.out
c1ca927a9925b3decea6cae345a764f9975d13bb3949eee744da8024ccb3b8eb  exp_return.cjs
082968bb526ac3253b397d3b1d0c998fd2793969ee003ff2581619b2158d7044  exp_return.out
c30d3db7ac22e146fb5bdc291e04b78bdb5b1300838f69ddec64a69bfca7603c  regen.sh
```
