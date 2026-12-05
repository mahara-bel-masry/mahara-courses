# الدرس ٣١: اللاب والنواتج الخام

الملف ده بيجمع كود كل ملف تشغيل في الدرس مع الناتج بتاعه زي ما طلع من التشغيل.

كل الملفات اتشغّلت على Node v26.13.1، والتشغيل كله على منطقة القاهرة. والبصمات في `runs/sha256sums.txt`، والنسخة والنظام والتاريخ في `runs/runs.log`.

عدد ملفات التشغيل: 17، ولكل ملف ناتج بنفس الاسم، ومجموع السطور المطبوعة فيهم 46 سطر.

## runs.log

```
$ /tmp/node-v26.13.1-linux-x64/bin/node --version
v26.13.1
$ uname -srm
Linux 7.3.4 x86_64
$ echo "$TZ"
Africa/Cairo
$ date
Mon Nov 30 04:44:24 EET 2026
```

## all_empty

```js
const result = await Promise.all([]);

console.log('empty all length:', result.length);
console.log('empty all is array:', Array.isArray(result));
```

الناتج:

```
empty all length: 0
empty all is array: true
```

## all_order

```js
const finished = [];
const later = (value, ms) => new Promise((resolve) => setTimeout(() => {
  finished.push(value);
  resolve(value);
}, ms));

const result = await Promise.all([later('slow', 30), later('fast', 10), later('middle', 20)]);

console.log('finish order:', finished.join('>'));
console.log('result order:', result.join('>'));
```

الناتج:

```
finish order: fast>middle>slow
result order: slow>fast>middle
```

## all_reject

```js
const later = (value, ms) => new Promise((resolve) => setTimeout(() => resolve(value), ms));
const fail = (message, ms) => new Promise((resolve, reject) => setTimeout(() => reject(new Error(message)), ms));

try {
  await Promise.all([later('form', 10), fail('user failed', 20), fail('rows failed', 30), later('late', 40)]);
  console.log('all passed:', true);
} catch (err) {
  console.log('caught message:', err.message);
}
```

الناتج:

```
caught message: user failed
```

## all_success

```js
const later = (value, ms) => new Promise((resolve) => setTimeout(() => resolve(value), ms));

const result = await Promise.all([later('form', 30), later('user', 10), later('rows', 20)]);

console.log('all result:', result.join(','));
console.log('result length:', result.length);
console.log('is array:', Array.isArray(result));
```

الناتج:

```
all result: form,user,rows
result length: 3
is array: true
```

## allsettled_keys

```js
const results = await Promise.allSettled([Promise.resolve('saved'), Promise.reject(new Error('disk full'))]);

console.log('first keys:', Object.keys(results[0]).join(','));
console.log('second keys:', Object.keys(results[1]).join(','));
```

الناتج:

```
first keys: status,value
second keys: status,reason
```

## allsettled_mixed

```js
const later = (value, ms) => new Promise((resolve) => setTimeout(() => resolve(value), ms));
const fail = (message, ms) => new Promise((resolve, reject) => setTimeout(() => reject(new Error(message)), ms));

const results = await Promise.allSettled([later('form', 10), fail('user failed', 20), later('rows', 30)]);

console.log('settled count:', results.length);
for (const item of results) {
  if (item.status === 'fulfilled') console.log('fulfilled value:', item.value);
  else console.log('rejected reason:', item.reason.message);
}
console.log('statuses:', results.map((r) => r.status).join(','));
```

الناتج:

```
settled count: 3
fulfilled value: form
rejected reason: user failed
fulfilled value: rows
statuses: fulfilled,rejected,fulfilled
```

## any_all_reject

```js
const fail = (message, ms) => new Promise((resolve, reject) => setTimeout(() => reject(new Error(message)), ms));

try {
  await Promise.any([fail('mirror one failed', 10), fail('mirror two failed', 20)]);
} catch (err) {
  console.log('error name:', err.name);
  console.log('is aggregate:', err instanceof AggregateError);
  console.log('errors count:', err.errors.length);
  console.log('errors messages:', err.errors.map((e) => e.message).join('>'));
}
```

الناتج:

```
error name: AggregateError
is aggregate: true
errors count: 2
errors messages: mirror one failed>mirror two failed
```

## any_first_success

```js
const later = (value, ms) => new Promise((resolve) => setTimeout(() => resolve(value), ms));
const fail = (message, ms) => new Promise((resolve, reject) => setTimeout(() => reject(new Error(message)), ms));

const winner = await Promise.any([fail('mirror one failed', 10), later('mirror two', 30), later('mirror three', 20)]);

console.log('any winner:', winner);
```

الناتج:

```
any winner: mirror three
```

## lab_cases

```js
const later = (value, ms) => new Promise((resolve) => setTimeout(() => resolve(value), ms));
const fail = (message, ms) => new Promise((resolve, reject) => setTimeout(() => reject(new Error(message)), ms));
const out = {};

const allOk = await Promise.all([later('a', 20), later('b', 10)]);
out.all = allOk.join('>');

let allMessage = '';
try {
  await Promise.all([later('a', 10), fail('b failed', 20)]);
} catch (err) {
  allMessage = err.message;
}
out.allReject = allMessage;

const settled = await Promise.allSettled([later('a', 10), fail('b failed', 20)]);
out.settled = settled.map((r) => r.status).join(',');

out.any = await Promise.any([fail('a failed', 10), later('b', 20)]);

let anyErrors = 0;
try {
  await Promise.any([fail('a failed', 10), fail('b failed', 20)]);
} catch (err) {
  anyErrors = err.errors.length;
}
out.anyErrors = anyErrors;

out.race = await Promise.race([later('slow', 20), later('fast', 10)]);

let raceMessage = '';
try {
  await Promise.race([later('slow', 20), fail('early', 10)]);
} catch (err) {
  raceMessage = err.message;
}
out.raceReject = raceMessage;

let tryMessage = '';
await Promise.try(() => { throw new Error('sync failure'); }).catch((err) => { tryMessage = err.message; });
out.tryThrow = tryMessage;

console.log('stage all:', out.all);
console.log('stage all reject:', out.allReject);
console.log('stage allSettled:', out.settled);
console.log('stage any:', out.any);
console.log('stage any errors:', out.anyErrors);
console.log('stage race:', out.race);
console.log('stage race reject:', out.raceReject);
console.log('stage try throw:', out.tryThrow);
```

الناتج:

```
stage all: a>b
stage all reject: b failed
stage allSettled: fulfilled,rejected
stage any: b
stage any errors: 2
stage race: fast
stage race reject: early
stage try throw: sync failure
```

## race_fulfilled

```js
const later = (value, ms) => new Promise((resolve) => setTimeout(() => resolve(value), ms));

const winner = await Promise.race([later('slow', 30), later('fast', 10), later('middle', 20)]);

console.log('race winner:', winner);
```

الناتج:

```
race winner: fast
```

## race_rejected

```js
const later = (value, ms) => new Promise((resolve) => setTimeout(() => resolve(value), ms));
const fail = (message, ms) => new Promise((resolve, reject) => setTimeout(() => reject(new Error(message)), ms));

try {
  const winner = await Promise.race([later('data', 30), fail('early failure', 10)]);
  console.log('race winner:', winner);
} catch (err) {
  console.log('race rejected with:', err.message);
}
```

الناتج:

```
race rejected with: early failure
```

## race_timeout

```js
const slowLoad = new Promise((resolve) => setTimeout(() => resolve('data'), 50));
const timeout = new Promise((resolve, reject) => setTimeout(() => reject(new Error('timed out')), 20));

try {
  const value = await Promise.race([slowLoad, timeout]);
  console.log('loaded value:', value);
} catch (err) {
  console.log('timeout message:', err.message);
}
```

الناتج:

```
timeout message: timed out
```

## scenario_before

```js
const finished = [];
const rendered = [];
const load = (name, ms, ok) => new Promise((resolve, reject) => setTimeout(() => {
  finished.push(name);
  if (ok) resolve(name + ' data');
  else reject(new Error(name + ' failed'));
}, ms));

try {
  const parts = await Promise.all([load('user', 10, true), load('stats', 15, false), load('rows', 20, true)]);
  parts.forEach((p) => rendered.push(p));
} catch (err) {
  console.log('error message:', err.message);
}

await new Promise((resolve) => setTimeout(resolve, 40));
console.log('finished count:', finished.length);
console.log('rendered count:', rendered.length);
```

الناتج:

```
error message: stats failed
finished count: 3
rendered count: 0
```

## scenario_fixed

```js
const finished = [];
const rendered = [];
const failed = [];
const load = (name, ms, ok) => new Promise((resolve, reject) => setTimeout(() => {
  finished.push(name);
  if (ok) resolve(name + ' data');
  else reject(new Error(name + ' failed'));
}, ms));

const results = await Promise.allSettled([load('user', 10, true), load('stats', 15, false), load('rows', 20, true)]);
for (const item of results) {
  if (item.status === 'fulfilled') rendered.push(item.value);
  else failed.push(item.reason.message);
}

console.log('error message:', failed.join(','));
console.log('finished count:', finished.length);
console.log('rendered count:', rendered.length);
console.log('rendered list:', rendered.join(','));
```

الناتج:

```
error message: stats failed
finished count: 3
rendered count: 2
rendered list: user data,rows data
```

## try_async_args

```js
function add(a, b) {
  return Promise.resolve(a + b);
}

const sum = await Promise.try(add, 2, 3);
console.log('sum value:', sum);

const plain = await Promise.try((x) => x + ' echoed', 'form');
console.log('plain value:', plain);
```

الناتج:

```
sum value: 5
plain value: form echoed
```

## try_sync_return

```js
const order = [];

order.push('before try');
const p = Promise.try(() => {
  order.push('inside function');
  return 'sync value';
});
order.push('after try');

const value = await p;
console.log('try value:', value);
console.log('is promise:', p instanceof Promise);
console.log('order value:', order.join('>'));
```

الناتج:

```
try value: sync value
is promise: true
order value: before try>inside function>after try
```

## try_sync_throw

```js
function risky() {
  throw new Error('sync failure');
}

let thrownOutside = false;
let p;
try {
  p = Promise.try(risky);
} catch (err) {
  thrownOutside = true;
}

console.log('thrown outside:', thrownOutside);
console.log('is promise:', p instanceof Promise);

try {
  await p;
} catch (err) {
  console.log('caught message:', err.message);
}
```

الناتج:

```
thrown outside: false
is promise: true
caught message: sync failure
```
