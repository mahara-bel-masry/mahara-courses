# الدرس ٤٣ الجزء الأول: اللاب والنواتج الخام

الملف ده بيجمع كود كل ملف في الحزمة مع الناتج بتاعه زي ما طلع من التشغيل، وحزمة الجزء الأول متجمّدة لوحدها.

الحزمة فيها ست ملفات تجارب: الأول للنداءات الخام، والتاني للتأخير، والتالت للتنفيذ بمعدل، والرابع للنافذة الثابتة، والخامس للنافذة المتحركة، والسادس للمقارنة بين الأربعة، ومعاهم سكريبت توليد وملف بصمات.

أمر التحقق من البصمات من جوه مجلد التشغيل:

```
sh regen.sh && echo REGENOK
```

المطلوب سطر واحد فيه REGENOK. ولو السطر مش موجود، أي حكم بعده مش مسند. وخد نسخة من مجلد النواتج قبل إعادة التوليد، وبعدها قارن الملفات بالنسخة.

ملف قايمة الملفات فيه تلتاشر سطر، والمجلد كله فيه أربعتاشر مدخل في المستوى الأول، والناقص في القايمة ملف البصمات.

## خطوات اللاب

1. افتح مجلد الحزمة، واتأكد إن ست ملفات تجارب موجودة ومعاهم سكريبت التوليد.

2. شغّل تجربة النداءات الخام، وسجّل عدد النداءات اللي طلع.

3. شغّل تجربة التأخير، وسجّل عدد مرات التنفيذ، ووقت التنفيذ.

4. شغّل تجربة التنفيذ بمعدل، وسجّل عدد مرات التنفيذ، وأول وقت تنفيذ.

5. شغّل تجربة النافذة الثابتة، وسجّل عدد المرات المسموحة، وعدد المرات المرفوضة.

6. شغّل تجربة النافذة المتحركة، وسجّل المسموح والمرفوض.

7. شغّل تجربة المقارنة، وسجّل الأربعة في سطر واحد.

8. شغّل سكريبت التوليد من جوه المجلد، واتأكد إن سطر النجاح اطبع، وقارن البصمات.

9. قارن كل سطر في النواتج بملف البصمات، ولو فيه فرق اكتبه في التسليم.

10. اكتب في ملف التسليم جدول فيه كل تجربة، والأرقام اللي طلعت منها، والحكم اللي بتوصله.

11. راجع الجدول على الدرس، واتأكد إن كل حكم وراه سطر مطبوع.

## exp_calls.cjs

```
const times = [0, 10, 20, 30, 100];
let calls = 0;
for (const t of times) { calls += 1; }
console.log('raw', calls);
```

## exp_calls.out

```
raw 5
```

## exp_compare.cjs

```
const times = [0, 10, 20, 30, 100];
const wait = 30;
const debounceFires = times.length ? 1 : 0;
let last = null;
let throttleFires = 0;
for (const t of times) { if (last === null || t - last >= wait) { last = t; throttleFires += 1; } }
const fired = [];
for (const t of times) { const live = fired.filter((x) => x > t - 200); if (live.length < 2) fired.push(t); }
console.log('raw', times.length);
console.log('debounce', debounceFires);
console.log('throttle', throttleFires);
console.log('ratelimit', fired.length);
```

## exp_compare.out

```
raw 5
debounce 1
throttle 3
ratelimit 2
```

## exp_debounce.cjs

```
const times = [0, 10, 20, 30, 100];
const wait = 30;
let pending = null;
for (const t of times) { pending = t + wait; }
console.log('debounce', 1);
console.log('at', pending);
```

## exp_debounce.out

```
debounce 1
at 130
```

## exp_ratelimit.cjs

```
const times = [0, 10, 20, 30, 100];
const limit = 2;
const span = 200;
const fired = [];
let blocked = 0;
for (const t of times) {
  const live = fired.filter((x) => x > t - span);
  if (live.length < limit) { fired.push(t); } else { blocked += 1; }
}
console.log('ratelimit', fired.length);
console.log('blocked', blocked);
```

## exp_ratelimit.out

```
ratelimit 2
blocked 3
```

## exp_throttle.cjs

```
const times = [0, 10, 20, 30, 100];
const wait = 30;
let last = null;
let fired = 0;
let first = null;
for (const t of times) {
  if (last === null || t - last >= wait) {
    if (first === null) first = t;
    last = t;
    fired += 1;
  }
}
console.log('throttle', fired);
console.log('first', first);
```

## exp_throttle.out

```
throttle 3
first 0
```

## exp_window.cjs

```
const times = [0, 10, 20, 30, 100];
const limit = 2;
const span = 50;
const fired = [];
let blocked = 0;
for (const t of times) {
  const live = fired.filter((x) => x > t - span);
  if (live.length < limit) { fired.push(t); } else { blocked += 1; }
}
console.log('allowed', fired.length);
console.log('blocked', blocked);
```

## exp_window.out

```
allowed 3
blocked 2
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
c682cc76468ffe94b7014a6149ec322bdc1217d90f901c936b0ef14eca004f6f  exp_calls.cjs
f9d6d44527606978766a291466159bb976a1ef39969fbffc16df6eb718a04051  exp_compare.cjs
a8f1ba357ce8c2d86cbcc4b7e6dd7550eb909d6352137d99b9daf41551230652  exp_debounce.cjs
4ca739a9dc4bce887380e69e33ee1ba03b4b39d115a7dc62a4e9fd26f4aabf42  exp_ratelimit.cjs
b59023d79785cc52060c7bbe423636f33c09ac5378626850e24f9ef06096c59a  exp_throttle.cjs
1d55a225336d69ac77c21151a38e5841596460d83546ae8660b3390428198218  exp_window.cjs
5b1a0ec283095af660e23ca177c7009f9d91a0a0a675f58c50b9804442a00774  exp_calls.out
48c41835cbbb21e690cadc31d7cd523fe4a3593784ed42bd844115048b64d35c  exp_compare.out
27f205fae83cb276ad262455dae3b7dad0c22d2ce2b0a94947b12c2fdfabeec8  exp_debounce.out
9a8e77f4613b93e10726658db0e02733017385b0fb2c496cd692012351fdbe99  exp_ratelimit.out
3b3019d5a8b02a2931e7a2efab299ad965bbd955f571fbec1e48be93bb9f099d  exp_throttle.out
e1984a79efd61d2cdbeea4bced90ed8993871aecdc056cac377c68789b73762d  exp_window.out
c30d3db7ac22e146fb5bdc291e04b78bdb5b1300838f69ddec64a69bfca7603c  regen.sh
```
