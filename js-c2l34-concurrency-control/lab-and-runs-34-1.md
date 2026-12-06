# الدرس ٣٤ الجزء الأول: اللاب والنواتج الخام

الملف ده بيجمع كود كل ملف في الحزمة مع الناتج بتاعه زي ما طلع من التشغيل، وحزمة الجزء التاني متجمّدة لوحدها.

الحزمة فيها ست ملفات تجارب: التسلسل، والتوازي، والبركة بحد، والقياس، والدفعات، والطابور، ومعاهم سكريبت توليد وملف أسماء وملف بصمات.

أمر التحقق من البصمات من جوه مجلد التشغيل:

```
sh regen.sh && echo REGENOK
```

المطلوب سطر واحد فيه REGENOK. ولو السطر مش موجود، أي حكم بعده مش مسند. وخد نسخة من مجلد النواتج قبل إعادة التوليد، وبعدها قارن الملفات بالنسخة.

ملف قايمة الملفات فيه تلتاشر سطر، والمجلد كله فيه خمستاشر مدخل، والناقص في القايمة ملف البصمات.

## خطوات اللاب

1. افتح مجلد الحزمة، واتأكد إن ست ملفات تجارب موجودة مع سكريبت التوليد وملف البصمات، وخد نسخة قبل أي تشغيل.

2. شغل سكريبت التوليد، وسجل سطر النجاح، وقارن البصمات بالنسخة اللي خدتها قبله.

3. سجل ترتيب السطور في ملف التسلسل، وحدد مكان السطر اللي بعد النداء.

4. سجل الفرق بين التوازي والتسلسل في عدد السطور وفي وقت البداية.

5. سجل الحد من ملف البركة، والتبادل بين البداية والنهاية هو اللي بيجاوب.

6. سجل أعلى عدد في نفس الوقت من ملف القياس، وقارنه بالحد المعلن.

7. سجل العدد الكلي وعدد الدفعات وعدد اللي خلص من ملف الدفعات.

8. سجل طول الطابور في الأول وفي الآخر، والفرق بينهم هو عدد اللي اتسحب.

9. اكتب في ملف التسليم جدول فيه كل تجربة، والسؤال اللي بتجاوب عليه، والسطر اللي بيثبت الحكم.

10. غير الحد في ملف البركة لرقم أكبر، وشغل من جديد، وسجل الفرق في الترتيب.

11. رجع الملف زي ما كان، وشغل سكريبت التوليد، وقارن البصمات بالنسخة الأصلية.

12. راجع الجدول على الدرس، واتأكد إن كل حكم وراه سطر مطبوع، وإن اللي مش مقاس مكتوب على إنه مش مقاس.


## exp_batches.cjs

```
const total = 50;
const limit = 5;
let running = 0;
let max = 0;
let done = 0;
let batches = 0;
let next = 0;
function pump() {
  while (running < limit && next < total) {
    next += 1;
    running += 1;
    if (running > max) max = running;
    Promise.resolve().then(() => {
      running -= 1;
      done += 1;
      pump();
    });
  }
}
pump();
setTimeout(() => {
  batches = Math.ceil(total / limit);
  console.log('tasks', total);
  console.log('max concurrent', max);
  console.log('batches', batches);
  console.log('done', done);
}, 0);
```

## exp_batches.out

```
tasks 50
max concurrent 5
batches 10
done 50
```

## exp_max.cjs

```
const tasks = [1, 2, 3, 4, 5, 6];
const limit = 3;
let running = 0;
let max = 0;
let next = 0;
function pump() {
  while (running < limit && next < tasks.length) {
    const id = tasks[next++];
    running += 1;
    if (running > max) max = running;
    Promise.resolve().then(() => {
      running -= 1;
      pump();
    });
  }
}
pump();
Promise.resolve().then(() => {
  console.log('max concurrent', max);
});
```

## exp_max.out

```
max concurrent 3
```

## exp_parallel.cjs

```
const ids = [1, 2, 3];
console.log('parallel started', ids.length);
Promise.all(ids.map((id) => Promise.resolve(id))).then((vals) => {
  console.log('parallel done', vals.length);
});
console.log('after call');
```

## exp_parallel.out

```
parallel started 3
after call
parallel done 3
```

## exp_pool.cjs

```
const tasks = [1, 2, 3, 4, 5];
const limit = 2;
let running = 0;
let next = 0;
function pump() {
  while (running < limit && next < tasks.length) {
    const id = tasks[next++];
    running += 1;
    console.log('task', id, 'start');
    Promise.resolve().then(() => {
      running -= 1;
      console.log('task', id, 'end');
      pump();
    });
  }
}
pump();
```

## exp_pool.out

```
task 1 start
task 2 start
task 1 end
task 3 start
task 2 end
task 4 start
task 3 end
task 5 start
task 4 end
task 5 end
```

## exp_queue.cjs

```
const queue = [];
for (const id of [1, 2, 3, 4]) queue.push(id);
console.log('queued', queue.length);
while (queue.length > 0) {
  queue.shift();
}
console.log('queue empty', queue.length);
```

## exp_queue.out

```
queued 4
queue empty 0
```

## exp_seq.cjs

```
async function run() {
  for (const id of [1, 2, 3]) {
    console.log('seq start', id);
    await null;
    console.log('seq end', id);
  }
}
run();
console.log('after call');
```

## exp_seq.out

```
seq start 1
after call
seq end 1
seq start 2
seq end 2
seq start 3
seq end 3
```

## file_list.txt

```
exp_batches.cjs
exp_batches.out
exp_max.cjs
exp_max.out
exp_parallel.cjs
exp_parallel.out
exp_pool.cjs
exp_pool.out
exp_queue.cjs
exp_queue.out
exp_seq.cjs
exp_seq.out
regen.sh
```

## regen.sh

```
#!/bin/sh
set -e
for f in exp_seq exp_parallel exp_pool exp_max exp_batches exp_queue; do
  node "$f.cjs" > "$f.out"
done
ls -1 *.cjs *.out regen.sh | sort > file_list.txt
sha256sum *.cjs *.out file_list.txt regen.sh > sha256sums.txt
```

## sha256sums.txt

```
333ac5398e75f92791eaf9ed696e06f04f9f8c0cce715ef5dbc7337a75feee69  exp_batches.cjs
797da43962dab7048204a31943620634666377a9a7e0e8115b959d131ef00aaa  exp_max.cjs
56341758e19ba81f9d41f8933c8a11a1be85266010bb80362e091585ad9f1968  exp_parallel.cjs
3e8afd94440bc906fac441fb412dbbdfc8bbcc85e1bc8ff9d50433027a2f5a99  exp_pool.cjs
1b6ebc6a0e5330ccfbb46ba41c23aaa7c4d58a638fdc3e5219cbb86a5115f53c  exp_queue.cjs
cd7555f924583177a36a72fbf9a8c95f3828ba4f25aabba58e52976107ce88b8  exp_seq.cjs
174927f744e020d7766c307348067fbf9171326999b0e1dc6b6b6c8bb4f499a7  exp_batches.out
b4d9675e8609fbcb48867a0cd826f75882ead9d12cd8bde6ead9881cbde52ee5  exp_max.out
e6c62aad82b8b9e6e974a2c18375d287e2b08b6a9f5d4c1b7227028f8c544cc0  exp_parallel.out
77b25afa60b77e38f8dce60198b43e9c3e3f9c8fc8756b1a650016ece30d03b3  exp_pool.out
19fdda229d9badbf8cc267c495cb393d2d508c88c70d726eba103bf46a32b936  exp_queue.out
83741609d1cbd62232144746a1c998f7c3b0e17e06f6f75b0f63c4816d795e32  exp_seq.out
320b57621cf7a36e7cd42f475e4a7d8788cb5a324ca988f0129ca1aeafe26fbc  file_list.txt
a63355a77eb9f14fc921520782b373cbe6002cd8574aa3b700b9a53520ec6764  regen.sh
```
