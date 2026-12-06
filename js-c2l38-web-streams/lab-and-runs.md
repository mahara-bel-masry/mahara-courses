# الدرس ٣٨ الجزء التاني: اللاب والنواتج الخام

الملف ده بيجمع كود كل ملف في الحزمة مع الناتج بتاعه زي ما طلع من التشغيل، وحزمة الجزء الأول متجمّدة لوحدها.

الحزمة فيها ست ملفات تجارب: الأول للقراءة الكاملة، والتاني للقراءة على أجزاء، والتالت لواجهة الويب والقفل، والرابع للتحويل، والخامس للإلغاء، والسادس للملف الناقص، ومعاهم سكريبت توليد وملف بصمات، وحزمة الجزء التاني متجمّدة لوحدها.

أمر التحقق من البصمات من جوه مجلد التشغيل:

```
sh regen.sh && echo REGENOK
```

المطلوب سطر واحد فيه REGENOK. ولو السطر مش موجود، أي حكم بعده مش مسند. وخد نسخة من مجلد النواتج قبل إعادة التوليد، وبعدها قارن الملفات بالنسخة.

ملف قايمة الملفات فيه تلتاشر سطر، والمجلد كله فيه أربعتاشر مدخل في المستوى الأول، والناقص في القايمة ملف البصمات.

## خطوات اللاب

1. افتح مجلد الحزمة، واتأكد إن ست ملفات تجارب موجودة ومعاهم سكريبت التوليد.

2. شغّل تجربة القراءة على أجزاء، وسجّل عدد القطع، وحجم القطعة الواحدة.

3. شغّل تجربة واجهة الويب، وسجّل عدد القطع، وحالة القفل قبل الإفراج وبعده.

4. شغّل تجربة التحويل، وسجّل عدد نداءات التحويل، وعدد القطع، ومجموع البايتات.

5. شغّل تجربة الإلغاء، وسجّل عدد القطع اللي اتقرت، وحجمها، والقراءة بعد الإلغاء.

6. شغّل تجربة الملف الناقص، وسجّل اسم الخطأ، ورمزه، والقراءة التانية.

7. شغّل تجربة القراءة الكاملة، وسجّل حجم الملف، وعدد النسخ.

8. شغّل سكريبت التوليد من جوه المجلد، واتأكد إن سطر النجاح اطبع، وقارن البصمات.

9. قارن كل سطر في النواتج بملف البصمات، ولو فيه فرق اكتبه في التسليم.

10. اكتب في ملف التسليم جدول فيه كل تجربة، والأرقام اللي طلعت منها، والحكم اللي بتوصله.

11. راجع الجدول على الدرس، واتأكد إن كل حكم وراه سطر مطبوع.

## exp_cancel.cjs

```
const fs = require('node:fs');
const os = require('node:os');
const path = require('node:path');
const { Readable } = require('node:stream');
(async () => {
  const dir = fs.mkdtempSync(path.join(os.tmpdir(), 'l38-'));
  const file = path.join(dir, 'big.txt');
  fs.writeFileSync(file, Buffer.alloc(1024 * 1024, 97));
  const web = Readable.toWeb(fs.createReadStream(file, { highWaterMark: 16384 }));
  const reader = web.getReader();
  let chunks = 0, bytes = 0;
  while (chunks < 8) {
    const { done, value } = await reader.read();
    if (done) break;
    chunks += 1;
    bytes += value.length;
  }
  await reader.cancel();
  console.log('chunks ' + chunks);
  console.log('bytes ' + bytes);
  console.log('cancelled true');
  const after = await reader.read();
  console.log('read after cancel done ' + after.done);
  fs.rmSync(dir, { recursive: true, force: true });
})();
```

## exp_cancel.out

```
chunks 8
bytes 131072
cancelled true
read after cancel done true
```

## exp_chunks.cjs

```
const fs = require('node:fs');
const os = require('node:os');
const path = require('node:path');
const dir = fs.mkdtempSync(path.join(os.tmpdir(), 'l38-'));
const file = path.join(dir, 'big.txt');
fs.writeFileSync(file, Buffer.alloc(1024 * 1024, 97));
const rs = fs.createReadStream(file, { highWaterMark: 16384 });
let chunks = 0, bytes = 0, min = Infinity, max = 0;
rs.on('data', (c) => {
  chunks += 1;
  bytes += c.length;
  if (c.length < min) min = c.length;
  if (c.length > max) max = c.length;
});
rs.on('end', () => {
  console.log('chunks ' + chunks);
  console.log('bytes ' + bytes);
  console.log('min ' + min);
  console.log('max ' + max);
  fs.rmSync(dir, { recursive: true, force: true });
});
```

## exp_chunks.out

```
chunks 64
bytes 1048576
min 16384
max 16384
```

## exp_error.cjs

```
const fs = require('node:fs');
const os = require('node:os');
const path = require('node:path');
const { Readable } = require('node:stream');
(async () => {
  const dir = fs.mkdtempSync(path.join(os.tmpdir(), 'l38-'));
  const missing = path.join(dir, 'nope.txt');
  const web = Readable.toWeb(fs.createReadStream(missing));
  const reader = web.getReader();
  try {
    await reader.read();
    console.log('read ok');
  } catch (e) {
    console.log('error ' + e.name);
    console.log('code ' + e.code);
  }
  console.log('locked ' + web.locked);
  try {
    await reader.read();
    console.log('second read ok');
  } catch (e) {
    console.log('second error ' + e.name);
    console.log('second code ' + e.code);
  }
  fs.rmSync(dir, { recursive: true, force: true });
})();
```

## exp_error.out

```
error Error
code ENOENT
locked true
second error Error
second code ENOENT
```

## exp_pipe.cjs

```
const fs = require('node:fs');
const os = require('node:os');
const path = require('node:path');
const { Readable } = require('node:stream');
(async () => {
  const dir = fs.mkdtempSync(path.join(os.tmpdir(), 'l38-'));
  const file = path.join(dir, 'big.txt');
  fs.writeFileSync(file, Buffer.alloc(1024 * 1024, 97));
  let calls = 0;
  const sizes = [];
  const t = new TransformStream({
    transform(chunk, ctrl) {
      calls += 1;
      sizes.push(chunk.length);
      ctrl.enqueue(chunk);
    },
  });
  const src = Readable.toWeb(fs.createReadStream(file, { highWaterMark: 16384 }));
  const reader = src.pipeThrough(t).getReader();
  let chunks = 0, bytes = 0;
  while (true) {
    const { done, value } = await reader.read();
    if (done) break;
    chunks += 1;
    bytes += value.length;
  }
  console.log('transform calls ' + calls);
  console.log('chunks ' + chunks);
  console.log('bytes ' + bytes);
  console.log('first size ' + sizes[0]);
  fs.rmSync(dir, { recursive: true, force: true });
})();
```

## exp_pipe.out

```
transform calls 64
chunks 64
bytes 1048576
first size 16384
```

## exp_web.cjs

```
const fs = require('node:fs');
const os = require('node:os');
const path = require('node:path');
const { Readable } = require('node:stream');
(async () => {
  const dir = fs.mkdtempSync(path.join(os.tmpdir(), 'l38-'));
  const file = path.join(dir, 'big.txt');
  fs.writeFileSync(file, Buffer.alloc(1024 * 1024, 97));
  const rs = fs.createReadStream(file, { highWaterMark: 16384 });
  const web = Readable.toWeb(rs);
  const reader = web.getReader();
  let chunks = 0, bytes = 0;
  while (true) {
    const { done, value } = await reader.read();
    if (done) break;
    chunks += 1;
    bytes += value.length;
  }
  console.log('chunks ' + chunks);
  console.log('bytes ' + bytes);
  console.log('locked ' + web.locked);
  reader.releaseLock();
  console.log('locked after release ' + web.locked);
  fs.rmSync(dir, { recursive: true, force: true });
})();
```

## exp_web.out

```
chunks 64
bytes 1048576
locked true
locked after release false
```

## exp_whole.cjs

```
const fs = require('node:fs');
const os = require('node:os');
const path = require('node:path');
const dir = fs.mkdtempSync(path.join(os.tmpdir(), 'l38-'));
const file = path.join(dir, 'big.txt');
fs.writeFileSync(file, Buffer.alloc(1024 * 1024, 97));
const buf = fs.readFileSync(file);
console.log('bytes ' + buf.length);
console.log('buffers 1');
console.log('first byte ' + buf[0]);
console.log('preview ' + buf.subarray(0, 4).toString());
fs.rmSync(dir, { recursive: true, force: true });
```

## exp_whole.out

```
bytes 1048576
buffers 1
first byte 97
preview aaaa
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
aa680ea9a7ee5be942d86ca210d0df5d2d661d3cc2b3b8a688364af9118074cd  exp_cancel.cjs
744872767f0729b9008825107010dc2b9ea548e283041487ba35f22314c8fef7  exp_cancel.out
c7991811778b95647deed87560ce98dae9f29b4d253b34a4e84cc75c846743f1  exp_chunks.cjs
119403b41349d5d25378c3a99e1c18fbcc1b568614c6ef2d9118460a216903d3  exp_chunks.out
ceb24b2da2cc5605a77bc62bedb2803ddedb4218e3bf2633a4b2295aa803bb35  exp_error.cjs
02cc2d2a59b2bac0e48641434603cb0ebb6e5051ccafec60eeee8defd1b40a9d  exp_error.out
996002ac813f7ad3c56b9827d8f4aa004451b7884adffc42174df4d0bc1048c1  exp_pipe.cjs
96cd3142501cb20e092580bf38c4a9a8733158ec07391b39deabace6f00d4512  exp_pipe.out
54585efc4871467290d8c156709f1741051bc96f0f561f0370feb40b2bec5c1e  exp_web.cjs
8ae3a51d7f93bb5c0c2e2de3ec6903f71e1f6ae6d4b40318451d502a53294ca7  exp_web.out
b0f8177c85e0cf6901d81a381779e26fc12624455659dad2e8db91b72cb6bc2d  exp_whole.cjs
d5bfa8b1086eecc2af03d8d9ea3a25434573d227c1602c60b5bae24e6227c517  exp_whole.out
c30d3db7ac22e146fb5bdc291e04b78bdb5b1300838f69ddec64a69bfca7603c  regen.sh
```
