# الدرس ٤١: اللاب والنواتج الخام

الملف ده بيجمع كود كل ملف تشغيل في الدرس مع الناتج بتاعه زي ما طلع من التشغيل.

كل الملفات اتشغّلت على Node v26.13.1، والتشغيل كله على منطقة القاهرة. والبصمات في `runs/sha256sums.txt`، والنسخة والنظام والتاريخ في `runs/runs.log`. وكل ملف اتشغل مرتين، والناتج التاني اتقارن بالأول حرف بحرف وطلع مطابق في التمنتاشر ملف كلهم.

عدد ملفات التشغيل: تمنتاشر، ولكل ملف ناتج بنفس الاسم، ومجموع السطور المطبوعة فيهم خمسة وأربعين سطر. ومجموع أسطر الكود ميتين وتمانية وسبعين سطر، فيهم حداشر سطر فاضي، والأسطر اللي فيها كود ميتين وسبعة وستين.

## runs.log

```
$ node --version
v26.13.1
$ uname -srm
Linux 7.3.4 x86_64
$ echo $TZ
Africa/Cairo
$ date
Tue Dec  1 05:01:12 EET 2026
$ for f in *.mjs; do node "$f" > "${f%.mjs}.out" && node "$f" > "${f%.mjs}.second" && cmp -s "${f%.mjs}.out" "${f%.mjs}.second" && echo "same: $f"; rm -f "${f%.mjs}.second"; done
same: atomic_update.mjs
same: atomics_add.mjs
same: atomics_compare_exchange.mjs
same: atomics_exchange.mjs
same: atomics_is_lock_free.mjs
same: atomics_store_load.mjs
same: lab_shared_counter.mjs
same: lost_update.mjs
same: sab_basic.mjs
same: sab_layout.mjs
same: sab_post_no_transfer.mjs
same: sab_share_workers.mjs
same: sab_vs_buffer.mjs
same: scenario_before.mjs
same: scenario_fixed.mjs
same: wait_notify.mjs
same: wait_on_main.mjs
same: wait_timeout.mjs
18/18 identical
```


## atomic_update

```js
import { Worker } from 'node:worker_threads';

const view = new Int32Array(new SharedArrayBuffer(8));
const code = `
const { parentPort, workerData } = require('node:worker_threads');
const view = new Int32Array(workerData.shared);
Atomics.load(view, 0);
parentPort.postMessage('read');
Atomics.wait(view, 1, 0);
Atomics.add(view, 0, 1);
parentPort.postMessage('wrote');
`;
const workers = [
  new Worker(code, { eval: true, workerData: { shared: view.buffer } }),
  new Worker(code, { eval: true, workerData: { shared: view.buffer } }),
];
let reads = 0;
let writes = 0;
let onReads;
let onWrites;
const bothRead = new Promise((resolve) => { onReads = resolve; });
const bothWrote = new Promise((resolve) => { onWrites = resolve; });
for (const worker of workers) {
  worker.on('message', (value) => {
    if (value === 'read') {
      reads += 1;
      if (reads === 2) onReads();
    }
    if (value === 'wrote') {
      writes += 1;
      if (writes === 2) onWrites();
    }
  });
}
await bothRead;
Atomics.store(view, 1, 1);
Atomics.notify(view, 1, 2);
await bothWrote;
console.log('counter:', Atomics.load(view, 0));
console.log('expected:', 2);
await Promise.all(workers.map((worker) => worker.terminate()));
```

الناتج:

```
counter: 2
expected: 2
```


## atomics_add

```js
const view = new Int32Array(new SharedArrayBuffer(4));
console.log('before:', Atomics.load(view, 0));
Atomics.add(view, 0, 5);
Atomics.add(view, 0, 7);
Atomics.add(view, 0, 9);
console.log('after:', Atomics.load(view, 0));
```

الناتج:

```
before: 0
after: 21
```


## atomics_compare_exchange

```js
const view = new Int32Array(new SharedArrayBuffer(4));
Atomics.store(view, 0, 5);
const first = Atomics.compareExchange(view, 0, 5, 8);
const second = Atomics.compareExchange(view, 0, 5, 11);
console.log('first old:', first);
console.log('second old:', second);
console.log('final:', Atomics.load(view, 0));
```

الناتج:

```
first old: 5
second old: 8
final: 8
```


## atomics_exchange

```js
const view = new Int32Array(new SharedArrayBuffer(4));
Atomics.store(view, 0, 3);
const old = Atomics.exchange(view, 0, 9);
console.log('old value:', old);
console.log('new value:', Atomics.load(view, 0));
```

الناتج:

```
old value: 3
new value: 9
```


## atomics_is_lock_free

```js
console.log('one byte:', Atomics.isLockFree(1));
console.log('four bytes:', Atomics.isLockFree(4));
console.log('eight bytes:', Atomics.isLockFree(8));
```

الناتج:

```
one byte: true
four bytes: true
eight bytes: true
```


## atomics_store_load

```js
const view = new Int32Array(new SharedArrayBuffer(8));
Atomics.store(view, 1, 42);
console.log('slot 0:', Atomics.load(view, 0));
console.log('slot 1:', Atomics.load(view, 1));
```

الناتج:

```
slot 0: 0
slot 1: 42
```


## lab_shared_counter

```js
import { Worker } from 'node:worker_threads';

const workerCount = 3;
const perWorker = 5000;
const shared = new SharedArrayBuffer(4);
const view = new Int32Array(shared);
const code = `
const { parentPort, workerData } = require('node:worker_threads');
const view = new Int32Array(workerData.shared);
let mine = 0;
for (let i = 0; i < workerData.perWorker; i += 1) {
  Atomics.add(view, 0, 1);
  mine += 1;
}
parentPort.postMessage(mine);
`;
const workers = [];
for (let i = 0; i < workerCount; i += 1) {
  workers.push(new Worker(code, { eval: true, workerData: { shared, perWorker } }));
}
const counts = await Promise.all(workers.map((worker) => new Promise((resolve) => worker.once('message', resolve))));
console.log('total:', Atomics.load(view, 0));
counts.forEach((value, index) => console.log('worker ' + (index + 1) + ':', value));
console.log('expected:', workerCount * perWorker);
await Promise.all(workers.map((worker) => worker.terminate()));
```

الناتج:

```
total: 15000
worker 1: 5000
worker 2: 5000
worker 3: 5000
expected: 15000
```


## lost_update

```js
import { Worker } from 'node:worker_threads';

const view = new Int32Array(new SharedArrayBuffer(8));
const code = `
const { parentPort, workerData } = require('node:worker_threads');
const view = new Int32Array(workerData.shared);
const seen = view[0];
parentPort.postMessage('read');
Atomics.wait(view, 1, 0);
view[0] = seen + 1;
parentPort.postMessage('wrote');
`;
const workers = [
  new Worker(code, { eval: true, workerData: { shared: view.buffer } }),
  new Worker(code, { eval: true, workerData: { shared: view.buffer } }),
];
let reads = 0;
let writes = 0;
let onReads;
let onWrites;
const bothRead = new Promise((resolve) => { onReads = resolve; });
const bothWrote = new Promise((resolve) => { onWrites = resolve; });
for (const worker of workers) {
  worker.on('message', (value) => {
    if (value === 'read') {
      reads += 1;
      if (reads === 2) onReads();
    }
    if (value === 'wrote') {
      writes += 1;
      if (writes === 2) onWrites();
    }
  });
}
await bothRead;
Atomics.store(view, 1, 1);
Atomics.notify(view, 1, 2);
await bothWrote;
console.log('counter:', Atomics.load(view, 0));
console.log('expected:', 2);
await Promise.all(workers.map((worker) => worker.terminate()));
```

الناتج:

```
counter: 1
expected: 2
```


## sab_basic

```js
import { Worker } from 'node:worker_threads';

const shared = new SharedArrayBuffer(4);
const view = new Int32Array(shared);
const code = `
const { parentPort, workerData } = require('node:worker_threads');
const view = new Int32Array(workerData.shared);
for (let i = 0; i < 1000; i += 1) Atomics.add(view, 0, 1);
parentPort.postMessage('done');
`;
const worker = new Worker(code, { eval: true, workerData: { shared } });
await new Promise((resolve) => worker.once('message', resolve));
console.log('shared byteLength:', shared.byteLength);
console.log('main sees:', Atomics.load(view, 0));
await worker.terminate();
```

الناتج:

```
shared byteLength: 4
main sees: 1000
```


## sab_layout

```js
const shared = new SharedArrayBuffer(16);
const view = new Int32Array(shared);
Atomics.store(view, 0, 1);
Atomics.store(view, 3, 4);
console.log('byteLength:', shared.byteLength);
console.log('length:', view.length);
console.log('slot 0:', Atomics.load(view, 0));
console.log('slot 3:', Atomics.load(view, 3));
```

الناتج:

```
byteLength: 16
length: 4
slot 0: 1
slot 3: 4
```


## sab_post_no_transfer

```js
import { Worker } from 'node:worker_threads';

const shared = new SharedArrayBuffer(4);
const view = new Int32Array(shared);
console.log('before:', shared.byteLength, Atomics.load(view, 0));
const code = `
const { parentPort, workerData } = require('node:worker_threads');
const view = new Int32Array(workerData.shared);
Atomics.store(view, 0, 9);
parentPort.postMessage('done');
`;
const worker = new Worker(code, { eval: true, workerData: { shared } });
await new Promise((resolve) => worker.once('message', resolve));
console.log('after:', shared.byteLength, Atomics.load(view, 0));
await worker.terminate();
```

الناتج:

```
before: 4 0
after: 4 9
```


## sab_share_workers

```js
import { Worker } from 'node:worker_threads';

const shared = new SharedArrayBuffer(4);
const view = new Int32Array(shared);
const code = `
const { parentPort, workerData } = require('node:worker_threads');
const view = new Int32Array(workerData.shared);
for (let i = 0; i < 2500; i += 1) Atomics.add(view, 0, 1);
parentPort.postMessage('done');
`;
const workers = [
  new Worker(code, { eval: true, workerData: { shared } }),
  new Worker(code, { eval: true, workerData: { shared } }),
];
await Promise.all(workers.map((worker) => new Promise((resolve) => worker.once('message', resolve))));
console.log('total:', Atomics.load(view, 0));
console.log('workers:', workers.length);
await Promise.all(workers.map((worker) => worker.terminate()));
```

الناتج:

```
total: 5000
workers: 2
```


## sab_vs_buffer

```js
import { Worker } from 'node:worker_threads';

const copyBuffer = new ArrayBuffer(4);
const sharedBuffer = new SharedArrayBuffer(4);
const copyView = new Int32Array(copyBuffer);
const sharedView = new Int32Array(sharedBuffer);
const code = `
const { parentPort, workerData } = require('node:worker_threads');
const copyView = new Int32Array(workerData.copy);
const sharedView = new Int32Array(workerData.shared);
copyView[0] = 7;
Atomics.store(sharedView, 0, 7);
parentPort.postMessage('wrote');
`;
const worker = new Worker(code, { eval: true, workerData: { copy: copyBuffer, shared: sharedBuffer } });
await new Promise((resolve) => worker.once('message', resolve));
console.log('copy in main:', copyView[0]);
console.log('shared in main:', Atomics.load(sharedView, 0));
await worker.terminate();
```

الناتج:

```
copy in main: 0
shared in main: 7
```


## scenario_before

```js
import { Worker } from 'node:worker_threads';

const code = `
const { parentPort, workerData } = require('node:worker_threads');
const box = workerData.box;
for (let i = 0; i < 1000; i += 1) box.value += 1;
parentPort.postMessage(box.value);
`;
const box = { value: 0 };
const workers = [0, 1, 2].map(() => new Worker(code, { eval: true, workerData: { box } }));
const counts = await Promise.all(workers.map((worker) => new Promise((resolve) => worker.once('message', resolve))));
console.log('worker counts:', counts.join(','));
console.log('sum in main:', counts.reduce((sum, value) => sum + value, 0));
console.log('main box:', box.value);
await Promise.all(workers.map((worker) => worker.terminate()));
```

الناتج:

```
worker counts: 1000,1000,1000
sum in main: 3000
main box: 0
```


## scenario_fixed

```js
import { Worker } from 'node:worker_threads';

const shared = new SharedArrayBuffer(4);
const view = new Int32Array(shared);
const code = `
const { parentPort, workerData } = require('node:worker_threads');
const view = new Int32Array(workerData.shared);
for (let i = 0; i < 1000; i += 1) Atomics.add(view, 0, 1);
parentPort.postMessage('done');
`;
const workers = [0, 1, 2].map(() => new Worker(code, { eval: true, workerData: { shared } }));
await Promise.all(workers.map((worker) => new Promise((resolve) => worker.once('message', resolve))));
console.log('shared total:', Atomics.load(view, 0));
console.log('workers:', workers.length);
await Promise.all(workers.map((worker) => worker.terminate()));
```

الناتج:

```
shared total: 3000
workers: 3
```


## wait_notify

```js
import { Worker } from 'node:worker_threads';

const view = new Int32Array(new SharedArrayBuffer(8));
const code = `
const { parentPort, workerData } = require('node:worker_threads');
const view = new Int32Array(workerData.shared);
Atomics.store(view, 1, 1);
const result = Atomics.wait(view, 0, 0);
parentPort.postMessage(result);
`;
const worker = new Worker(code, { eval: true, workerData: { shared: view.buffer } });
const pending = new Promise((resolve) => worker.once('message', resolve));
await new Promise((resolve) => setTimeout(resolve, 50));
console.log('ready flag:', Atomics.load(view, 1));
const woke = Atomics.notify(view, 0, 1);
const result = await pending;
console.log('notify returned:', woke);
console.log('wait result:', result);
await worker.terminate();
```

الناتج:

```
ready flag: 1
notify returned: 1
wait result: ok
```


## wait_on_main

```js
const view = new Int32Array(new SharedArrayBuffer(4));
const order = [];
setImmediate(() => order.push('immediate'));
const result = Atomics.wait(view, 0, 0, 20);
order.push('after wait');
await new Promise((resolve) => setImmediate(resolve));
console.log('wait result:', result);
console.log('order:', order.join(','));
```

الناتج:

```
wait result: timed-out
order: after wait,immediate
```


## wait_timeout

```js
import { Worker } from 'node:worker_threads';

const view = new Int32Array(new SharedArrayBuffer(4));
const code = `
const { parentPort, workerData } = require('node:worker_threads');
const view = new Int32Array(workerData.shared);
const result = Atomics.wait(view, 0, 0, 20);
parentPort.postMessage(result);
`;
const worker = new Worker(code, { eval: true, workerData: { shared: view.buffer } });
const result = await new Promise((resolve) => worker.once('message', resolve));
console.log('wait result:', result);
console.log('value after wait:', Atomics.load(view, 0));
await worker.terminate();
```

الناتج:

```
wait result: timed-out
value after wait: 0
```
