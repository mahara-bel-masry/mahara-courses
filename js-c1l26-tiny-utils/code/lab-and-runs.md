# الدرس ٢٦: اللاب والنواتج الخام

الملف ده بيجمع كود كل ملف تشغيل في الدرس مع الناتج بتاعه زي ما طلع من التشغيل، ومعاه ملفات المشروع اللي الدرس بيعرضها.

كل الملفات اتشغّلت على Node v26.13.1، والتشغيل كله على منطقة القاهرة. والبصمات في `runs/sha256sums.txt`، والنسخة والنظام في `runs/runs.log`.

عدد ملفات التشغيل: 13، ومعاهم `tests.out` اللي فيه ناتج تشغيل الاختبارات.

## runs.log

```
$ /tmp/node-v26.13.1-linux-x64/bin/node --version
v26.13.1
$ uname -srm
Linux 7.3.4 x86_64
$ echo "$TZ"
Africa/Cairo
$ date
Mon Nov 30 02:51:15 EET 2026
```

## memoize

```js
import { memoize } from '../project/src/index.js';
let calls = 0;
const square = memoize((n) => {
  calls += 1;
  return n * n;
});
console.log('memo first:', square(4));
console.log('memo second:', square(4));
console.log('calls after two calls:', calls);
console.log('memo other arg:', square(5));
console.log('calls after three calls:', calls);
console.log('cache size:', square.cache.size);
console.log('cache keys:', [...square.cache.keys()].join(','));
const pair = memoize((a, b) => a + b, (a, b) => a + ':' + b);
console.log('pair one:', pair(1, 2));
console.log('pair two:', pair(1, 3));
console.log('pair cache size:', pair.cache.size);
let firstCalls = 0;
const byFirst = memoize((a, b) => {
  firstCalls += 1;
  return a + b;
});
console.log('first only one:', byFirst(1, 2));
console.log('first only two:', byFirst(1, 9));
console.log('first only cache size:', byFirst.cache.size);
console.log('first only calls:', firstCalls);
const countKeys = memoize((obj) => Object.keys(obj).length);
console.log('object one:', countKeys({ a: 1 }));
console.log('object two:', countKeys({ a: 1 }));
console.log('object cache size:', countKeys.cache.size);
let jsonCalls = 0;
const byJson = memoize((obj) => {
  jsonCalls += 1;
  return Object.keys(obj).length;
}, (obj) => JSON.stringify(obj));
console.log('json key first:', byJson({ a: 1 }));
console.log('json key second:', byJson({ a: 1 }));
console.log('json key calls:', jsonCalls);
console.log('json key cache size:', byJson.cache.size);
```

الناتج:

```
memo first: 16
memo second: 16
calls after two calls: 1
memo other arg: 25
calls after three calls: 2
cache size: 2
cache keys: 4,5
pair one: 3
pair two: 4
pair cache size: 2
first only one: 3
first only two: 3
first only cache size: 1
first only calls: 1
object one: 1
object two: 1
object cache size: 2
json key first: 1
json key second: 1
json key calls: 1
json key cache size: 1
```

## debounce

```js
import { debounce } from '../project/src/index.js';
const calls = [];
const run = debounce((value) => {
  calls.push(value);
  console.log('debounced call with:', value);
}, 20);
run('first');
run('second');
run('third');
console.log('calls before wait:', calls.length);
await new Promise((resolve) => setTimeout(resolve, 60));
console.log('calls after wait:', calls.length);
console.log('value kept:', calls[0]);
let droppedCalls = 0;
const dropped = debounce(() => {
  droppedCalls += 1;
  console.log('this line must not print');
}, 20);
dropped();
dropped.cancel();
await new Promise((resolve) => setTimeout(resolve, 60));
console.log('cancelled calls:', droppedCalls);
const late = debounce((value) => calls.push(value), 20);
late('one');
await new Promise((resolve) => setTimeout(resolve, 60));
late('two');
await new Promise((resolve) => setTimeout(resolve, 60));
console.log('two separate waits:', calls.join(','));
```

الناتج:

```
calls before wait: 0
debounced call with: third
calls after wait: 1
value kept: third
cancelled calls: 0
two separate waits: third,one,two
```

## deepClone

```js
import { deepClone } from '../project/src/index.js';
const source = { name: 'root', nested: { count: 1 }, list: [1, { deep: true }] };
const copy = deepClone(source);
copy.nested.count = 99;
copy.list[1].deep = false;
console.log('source count:', source.nested.count);
console.log('copy count:', copy.nested.count);
console.log('source deep:', source.list[1].deep);
console.log('same object:', copy === source);
console.log('same nested:', copy.nested === source.nested);
const when = new Date('2026-11-30T00:00:00.000Z');
const withDate = deepClone({ when });
console.log('date value:', withDate.when.toISOString());
console.log('date same object:', withDate.when === when);
console.log('date is date:', withDate.when instanceof Date);
const withMap = deepClone({ map: new Map([['a', 1]]), set: new Set([1, 2]) });
console.log('map value:', withMap.map.get('a'));
console.log('map is map:', withMap.map instanceof Map);
console.log('set size:', withMap.set.size);
const cyclic = { name: 'loop' };
cyclic.self = cyclic;
const cyclicCopy = deepClone(cyclic);
console.log('cycle kept:', cyclicCopy.self === cyclicCopy);
console.log('cycle not source:', cyclicCopy.self !== cyclic);
const fn = () => 1;
const withFn = deepClone({ fn });
console.log('function same:', withFn.fn === fn);
console.log('primitive:', deepClone(5), typeof deepClone(5));
console.log('null value:', deepClone(null));
```

الناتج:

```
source count: 1
copy count: 99
source deep: true
same object: false
same nested: false
date value: 2026-11-30T00:00:00.000Z
date same object: false
date is date: true
map value: 1
map is map: true
set size: 2
cycle kept: true
cycle not source: true
function same: true
primitive: 5 number
null value: null
```

## pipe

```js
import { pipe } from '../project/src/index.js';
const run = pipe((n) => n + 1, (n) => n * 2, (n) => 'value ' + n);
console.log('pipe result:', run(3));
const single = pipe((n) => n + 10);
console.log('single function:', single(5));
const withLimit = pipe((n) => n * 3, (n) => Math.min(n, 20));
console.log('pipe with limit:', withLimit(9));
try {
  pipe();
} catch (err) {
  console.log('empty pipe name:', err.name);
  console.log('empty pipe message:', err.message);
}
const order = pipe((text) => text.trim(), (text) => text.toUpperCase(), (text) => text.length);
console.log('order result:', order('  abc  '));
```

الناتج:

```
pipe result: value 8
single function: 15
pipe with limit: 20
empty pipe name: TypeError
empty pipe message: pipe needs at least one function
order result: 3
```

## clamp

```js
import { clamp } from '../project/src/index.js';
console.log('inside:', clamp(5, 1, 10));
console.log('below:', clamp(-2, 1, 10));
console.log('above:', clamp(42, 1, 10));
console.log('equal min:', clamp(1, 1, 10));
console.log('equal max:', clamp(10, 1, 10));
console.log('fraction:', clamp(0.5, 0.25, 0.75));
console.log('nan:', clamp(NaN, 1, 10));
console.log('nan is nan:', Number.isNaN(clamp(NaN, 1, 10)));
try {
  clamp(1, 10, 1);
} catch (err) {
  console.log('reversed name:', err.name);
  console.log('reversed message:', err.message);
}
```

الناتج:

```
inside: 5
below: 1
above: 10
equal min: 1
equal max: 10
fraction: 0.5
nan: NaN
nan is nan: true
reversed name: RangeError
reversed message: min is bigger than max
```

## groupBy

```js
import { groupBy } from '../project/src/index.js';
const people = [
  { name: 'sara', team: 'web' },
  { name: 'omar', team: 'api' },
  { name: 'nada', team: 'web' },
];
const byTeam = groupBy(people, (person) => person.team);
console.log('groups:', Object.keys(byTeam).join(','));
console.log('web count:', byTeam.web.length);
console.log('api count:', byTeam.api.length);
console.log('first web name:', byTeam.web[0].name);
const numbers = [1, 2, 3, 4, 5];
const byParity = groupBy(numbers, (n) => (n % 2 === 0 ? 'even' : 'odd'));
console.log('odd list:', byParity.odd.join(','));
console.log('even list:', byParity.even.join(','));
const byLetter = groupBy(['apple', 'avocado', 'banana'], (word) => word[0]);
console.log('letter keys:', Object.keys(byLetter).join(','));
console.log('a words:', byLetter.a.length);
console.log('empty input keys:', Object.keys(groupBy([], (n) => n)).length);
```

الناتج:

```
groups: web,api
web count: 2
api count: 1
first web name: sara
odd list: 1,3,5
even list: 2,4
letter keys: a,b
a words: 2
empty input keys: 0
```

## pick_omit

```js
import { pick, omit } from '../project/src/index.js';
const user = { id: 7, name: 'sara', password: 'secret', email: 'sara@example.com' };
const safe = pick(user, ['id', 'name']);
console.log('pick keys:', Object.keys(safe).join(','));
console.log('pick name:', safe.name);
console.log('pick has password:', 'password' in safe);
const without = omit(user, ['password']);
console.log('omit keys:', Object.keys(without).join(','));
console.log('omit has password:', 'password' in without);
console.log('omit keeps email:', without.email);
const missing = pick(user, ['id', 'phone']);
console.log('missing keys:', Object.keys(missing).join(','));
console.log('missing has phone:', 'phone' in missing);
const fresh = pick(user, ['name']);
fresh.name = 'changed';
console.log('original name:', user.name);
console.log('copy name:', fresh.name);
console.log('original length:', Object.keys(user).length);
const filled = { phone: null, ...pick(user, ['id', 'phone']) };
console.log('filled keys:', Object.keys(filled).join(','));
console.log('filled phone:', filled.phone);
```

الناتج:

```
pick keys: id,name
pick name: sara
pick has password: false
omit keys: id,name,email
omit has password: false
omit keeps email: sara@example.com
missing keys: id
missing has phone: false
original name: sara
copy name: changed
original length: 4
filled keys: phone,id
filled phone: null
```

## uniqueBy

```js
import { uniqueBy } from '../project/src/index.js';
const rows = [
  { id: 1, name: 'sara' },
  { id: 2, name: 'omar' },
  { id: 1, name: 'sara again' },
];
const unique = uniqueBy(rows, (row) => row.id);
console.log('unique length:', unique.length);
console.log('kept names:', unique.map((row) => row.name).join(','));
console.log('first wins:', unique[0].name);
const words = ['Tea', 'tea', 'coffee', 'COFFEE'];
const lowered = uniqueBy(words, (word) => word.toLowerCase());
console.log('lowered length:', lowered.length);
console.log('lowered list:', lowered.join(','));
const numbers = [1, 1, 2, 3, 3, 3];
console.log('numbers:', uniqueBy(numbers, (n) => n).join(','));
console.log('empty:', uniqueBy([], (n) => n).length);
console.log('source length:', rows.length);
```

الناتج:

```
unique length: 2
kept names: sara,omar
first wins: sara
lowered length: 2
lowered list: Tea,coffee
numbers: 1,2,3
empty: 0
source length: 3
```

## chunk

```js
import { chunk } from '../project/src/index.js';
const numbers = [1, 2, 3, 4, 5, 6, 7];
const parts = chunk(numbers, 3);
console.log('chunk count:', parts.length);
console.log('first chunk:', parts[0].join(','));
console.log('last chunk:', parts[2].join(','));
console.log('last length:', parts[2].length);
console.log('exact split:', chunk([1, 2, 3, 4], 2).map((p) => p.join('-')).join('|'));
console.log('bigger than list:', chunk([1, 2], 10).length);
console.log('bigger first length:', chunk([1, 2], 10)[0].length);
console.log('empty:', chunk([], 3).length);
try {
  chunk([1, 2, 3], 0);
} catch (err) {
  console.log('zero name:', err.name);
  console.log('zero message:', err.message);
}
```

الناتج:

```
chunk count: 3
first chunk: 1,2,3
last chunk: 7
last length: 1
exact split: 1-2|3-4
bigger than list: 1
bigger first length: 2
empty: 0
zero name: RangeError
zero message: size must be a positive integer
```

## index

```js
import * as lib from '../project/src/index.js';
const names = Object.keys(lib).sort();
console.log('export count:', names.length);
console.log('export names:', names.join(','));
console.log('all functions:', names.every((name) => typeof lib[name] === 'function'));
console.log('memoize type:', typeof lib.memoize);
console.log('chunk works:', lib.chunk([1, 2, 3], 2).length);
console.log('clamp works:', lib.clamp(99, 1, 10));
const viaDefault = await import('../project/src/index.js');
console.log('same module:', viaDefault === lib);
```

الناتج:

```
export count: 10
export names: chunk,clamp,debounce,deepClone,groupBy,memoize,omit,pick,pipe,uniqueBy
all functions: true
memoize type: function
chunk works: 2
clamp works: 10
same module: true
```

## scenario_before

```js
import { memoize, pick, groupBy, uniqueBy, chunk, clamp } from '../project/src/index.js';
const form = { theme: 'dark', retries: '9', pageSize: '3', tags: ['a', 'b', 'a'] };
const read = memoize((key, value) => value);
console.log('before first read:', read('retries', '9'));
console.log('before second read:', read('retries', '3'));
console.log('before cache size:', read.cache.size);
const kept = pick(form, ['tags']);
kept.tags.push('c');
console.log('before form tags:', form.tags.join(','));
console.log('before kept tags:', kept.tags.join(','));
try {
  chunk(form.tags, form.pageSize);
} catch (err) {
  console.log('before chunk name:', err.name);
  console.log('before chunk message:', err.message);
}
try {
  clamp(Number(form.retries), 5, 1);
} catch (err) {
  console.log('before clamp name:', err.name);
}
const rows = [
  { name: 'sara', team: 'web' },
  { name: 'omar', team: 'api' },
  { name: 'nada', team: 'web' },
  { name: 'ali', team: 'api' },
];
const byTeam = groupBy(rows, (row) => row.team);
console.log('before group order:', Object.keys(byTeam).join(','));
console.log('before web count:', byTeam.web.length);
const picked = uniqueBy(rows, (row) => row.team);
console.log('before unique teams:', picked.map((row) => row.team).join(','));
console.log('before unique first name:', picked[0].name);
```

الناتج:

```
before first read: 9
before second read: 9
before cache size: 1
before form tags: a,b,a,c
before kept tags: a,b,a,c
before chunk name: RangeError
before chunk message: size must be a positive integer
before clamp name: RangeError
before group order: web,api
before web count: 2
before unique teams: web,api
before unique first name: sara
```

## scenario_fixed

```js
import { memoize, deepClone, groupBy, uniqueBy, chunk, clamp } from '../project/src/index.js';
const form = { theme: 'dark', retries: '9', pageSize: '3', tags: ['a', 'b', 'a'] };
const read = memoize((key, value) => value, (key, value) => key + ':' + value);
console.log('after first read:', read('retries', '9'));
console.log('after second read:', read('retries', '3'));
console.log('after cache size:', read.cache.size);
const kept = deepClone(form);
kept.tags.push('c');
console.log('after form tags:', form.tags.join(','));
console.log('after kept tags:', kept.tags.join(','));
const pageSize = Number(form.pageSize);
console.log('after page size type:', typeof pageSize);
const pages = chunk(form.tags, pageSize);
console.log('after page count:', pages.length);
console.log('after last page:', pages[pages.length - 1].join(','));
console.log('after clamp:', clamp(Number(form.retries), 1, 5));
const rows = [
  { name: 'sara', team: 'web' },
  { name: 'omar', team: 'api' },
  { name: 'nada', team: 'web' },
  { name: 'ali', team: 'api' },
];
const byTeam = groupBy(rows, (row) => row.team);
console.log('after group order:', Object.keys(byTeam).sort().join(','));
console.log('after web count:', byTeam.web.length);
const picked = uniqueBy(rows, (row) => row.team);
console.log('after unique teams:', picked.map((row) => row.team).join(','));
console.log('after unique first name:', picked[0].name);
```

الناتج:

```
after first read: 9
after second read: 3
after cache size: 2
after form tags: a,b,a
after kept tags: a,b,a,c
after page size type: number
after page count: 1
after last page: a,b,a
after clamp: 5
after group order: api,web
after web count: 2
after unique teams: web,api
after unique first name: sara
```

## lab_cases

```js
import * as lib from '../project/src/index.js';
function show(name, value) {
  console.log('stage ' + name + ': ' + String(value));
}
let calls = 0;
const counted = lib.memoize((n) => { calls += 1; return n + 1; });
counted(1);
counted(1);
show('memo calls', calls);
const twoArgs = lib.memoize((a, b) => a + b);
show('memo two args', twoArgs(1, 5) === twoArgs(1, 9));
let debounceCalls = 0;
const queued = lib.debounce(() => { debounceCalls += 1; }, 10);
queued();
show('debounce before', debounceCalls);
await new Promise((resolve) => setTimeout(resolve, 40));
show('debounce after', debounceCalls);
const source = { nested: { n: 1 } };
show('clone nested same', lib.deepClone(source).nested === source.nested);
const fn = () => 1;
show('clone function same', lib.deepClone({ fn }).fn === fn);
try {
  lib.pipe();
} catch (err) {
  show('pipe empty name', err.name);
}
show('clamp nan is nan', Number.isNaN(lib.clamp(NaN, 1, 10)));
try {
  lib.clamp(1, 10, 1);
} catch (err) {
  show('clamp reverse name', err.name);
}
show('group order', Object.keys(lib.groupBy([{ t: 'web' }, { t: 'api' }], (row) => row.t)).join(','));
show('unique first', lib.uniqueBy([{ id: 1, n: 'sara' }, { id: 1, n: 'omar' }], (row) => row.id)[0].n);
try {
  lib.chunk([1, 2, 3], 0);
} catch (err) {
  show('chunk zero name', err.name);
}
show('chunk last length', lib.chunk([1, 2, 3, 4, 5], 2)[2].length);
show('export count', Object.keys(lib).length);
```

الناتج:

```
stage memo calls: 1
stage memo two args: true
stage debounce before: 0
stage debounce after: 1
stage clone nested same: false
stage clone function same: true
stage pipe empty name: TypeError
stage clamp nan is nan: true
stage clamp reverse name: RangeError
stage group order: web,api
stage unique first: sara
stage chunk zero name: RangeError
stage chunk last length: 1
stage export count: 10
```

## tests.out

ناتج تشغيل الاختبارات بأمر واحد من مجلد المشروع:

```

 RUN  v5.1.2 /downloads/l26/project

 ✓ test/functions.test.js (8 tests) 5ms
 ✓ test/objects.test.js (7 tests) 4ms
 ✓ test/arrays.test.js (6 tests) 4ms
 ✓ test/memoize.test.js (3 tests) 2ms

 Test Files  4 passed (4)
      Tests  24 passed (24)
   Start at  02:51:15
   Duration  360ms (import 44%, worker 21%, tests 19%, transform 15%)
```

## sha256sums.txt

```
9622b4811f1658725f6cd50d76a28d67a9c1ac7b420318672bdf6b89b65996c2  chunk.mjs
07cd097898210b5059d6b927e974727aba26152c54488a7bc6c0e74a20fbdc52  chunk.out
870eb5cfcf046f2121823f6fc0ed850cd33432ddfbcb784c411a03a99aa817f4  clamp.mjs
e192fcfd6d1c113678a1c80c44cf702ee96d0554add6c8d81ce9a11d3cf1666d  clamp.out
ca0f61b867e4b5a7fe2d7e652639c69f464a9b9cf90aeae053a32759b73c3e15  debounce.mjs
6364f898aeae85715cb3a5644b407313e67612dcaed3dd418b75fbcacc851674  debounce.out
4482d61f91b702d2d0b7a4e1a069d62a3a1d201fa11a3c4580ca686a91459555  deepClone.mjs
f7a708aadace6345dacce4ab71f60f7b6d68ec8acaa40577b7896c2deaf21033  deepClone.out
bbab37932c838a185861d4ac565c3ab084572ed7c2c3c03500525d4195f2a64d  groupBy.mjs
802f358c326d392009ceffd93dfabcb0dc2b9bc7d58f9520af0d5493a17df8b4  groupBy.out
60c8dda08f3ad5b5a4bfab43f4ca3eb85122c207ca1e39f419a87669f259ac08  index.mjs
543815e1fb793f2173745884976266425f871f470e1d0632b30bdadb73c14e34  index.out
2ddee3c023c97d2573480b9a9ff43f9a3eb3a23ec21a4101d7b351be0d08d169  lab_cases.mjs
69b0a67e64259d64758506486b079bed9bf5070f79beba9c09cb1b742294438e  lab_cases.out
d456ff17977fb85e14552f58eb8634857d0d17af05c57f9330d54b1c9e115c42  memoize.mjs
6140633fb430d215792c5de169b36e7e00fc44b08c6ba950578b93d3960d91bb  memoize.out
54f7b67ed8a8161958bb1fc7ed1a2a1b248aea39f693b947d07235b9ffa6a538  pick_omit.mjs
86e15c33f1e7f694f0d19372ec1585365cdf2772f39d77afefa631a5817174de  pick_omit.out
6ac924eda337f2929f13093633db8127fbf734e00a346079b1c0a5b5f34a7ea0  pipe.mjs
24cf2fea076f37409f7a272e4268fc3b4cddba8e47bac3727edefe2987e8d17f  pipe.out
d6f061656443eef1e9c0549343e41625f63bc7d1085d4fb88813d359f4d196d3  runs.log
aa131c78739224fca42f1021e0c9aecc71de6a80042a27e2f4b6ae7fe4c2cbde  scenario_before.mjs
8b43d9cfdc9d41b5e51502d6dbf6289e2437ac35cba027517f0e98cd2323edfb  scenario_before.out
df920d7352d87f6bc2dc0030bc8e94507c2b145312803e586a1fefd020efaa00  scenario_fixed.mjs
6014725ba7d37119f9c1398ffc8a97a9edfa71fef25455435d65ac9d7de9adae  scenario_fixed.out
d34663cadfe5430c38ad3b913a185ffdd9de7088afe4d5c610080593f13f8a0c  tests.out
fb137e384769c167a52e3b58b0f079c562adcbe3bbfd6a5df9e743ca9d93ca6e  uniqueBy.mjs
86af84095079efb4bfbde0f23f493aadd0428adf684019a720931c977fcb4e5c  uniqueBy.out
```

## ملفات المشروع

المشروع في مجلد `project`، وفيه `package.json`، ومجلد `src` فيه عشر دوال وملف تصدير، ومجلد `test` فيه أربع ملفات اختبار، وملف `README.md` بيشرح كل دالة بمثال تشغيل.

### package.json

```json
{
  "name": "tiny-utils",
  "version": "1.0.0",
  "private": true,
  "type": "module",
  "main": "src/index.js",
  "scripts": {
    "test": "vitest run"
  },
  "devDependencies": {
    "vitest": "5.1.2"
  }
}
```

### src/index.js

```js
export { memoize } from './memoize.js';
export { debounce } from './debounce.js';
export { deepClone } from './deepClone.js';
export { pipe } from './pipe.js';
export { clamp } from './clamp.js';
export { groupBy } from './groupBy.js';
export { pick } from './pick.js';
export { omit } from './omit.js';
export { uniqueBy } from './uniqueBy.js';
export { chunk } from './chunk.js';
```

### src/memoize.js

```js
export function memoize(fn, keyFn = (first) => first) {
  const cache = new Map();
  function memoized(...args) {
    const key = keyFn(...args);
    if (cache.has(key)) return cache.get(key);
    const value = fn.apply(this, args);
    cache.set(key, value);
    return value;
  }
  memoized.cache = cache;
  return memoized;
}
```

### src/debounce.js

```js
export function debounce(fn, wait) {
  let timer = null;
  function debounced(...args) {
    if (timer !== null) clearTimeout(timer);
    timer = setTimeout(() => {
      timer = null;
      fn(...args);
    }, wait);
  }
  debounced.cancel = () => {
    if (timer !== null) {
      clearTimeout(timer);
      timer = null;
    }
  };
  return debounced;
}
```

### src/deepClone.js

```js
export function deepClone(value, seen = new WeakMap()) {
  if (value === null || typeof value !== 'object') return value;
  if (seen.has(value)) return seen.get(value);
  if (value instanceof Date) return new Date(value.getTime());
  if (value instanceof Map) {
    const copy = new Map();
    seen.set(value, copy);
    for (const [key, item] of value) copy.set(deepClone(key, seen), deepClone(item, seen));
    return copy;
  }
  if (value instanceof Set) {
    const copy = new Set();
    seen.set(value, copy);
    for (const item of value) copy.add(deepClone(item, seen));
    return copy;
  }
  if (Array.isArray(value)) {
    const copy = [];
    seen.set(value, copy);
    value.forEach((item, index) => {
      copy[index] = deepClone(item, seen);
    });
    return copy;
  }
  const copy = {};
  seen.set(value, copy);
  for (const key of Object.keys(value)) copy[key] = deepClone(value[key], seen);
  return copy;
}
```

### src/pipe.js

```js
export function pipe(...fns) {
  if (fns.length === 0) throw new TypeError('pipe needs at least one function');
  return function piped(input) {
    return fns.reduce((value, fn) => fn(value), input);
  };
}
```

### src/clamp.js

```js
export function clamp(value, min, max) {
  if (min > max) throw new RangeError('min is bigger than max');
  return Math.min(Math.max(value, min), max);
}
```

### src/groupBy.js

```js
export function groupBy(items, keyFn) {
  const out = {};
  items.forEach((item, index) => {
    const key = keyFn(item, index);
    if (!Object.hasOwn(out, key)) out[key] = [];
    out[key].push(item);
  });
  return out;
}
```

### src/pick.js

```js
export function pick(obj, keys) {
  const out = {};
  for (const key of keys) if (Object.hasOwn(obj, key)) out[key] = obj[key];
  return out;
}
```

### src/omit.js

```js
export function omit(obj, keys) {
  const out = {};
  const skip = new Set(keys);
  for (const key of Object.keys(obj)) if (!skip.has(key)) out[key] = obj[key];
  return out;
}
```

### src/uniqueBy.js

```js
export function uniqueBy(items, keyFn) {
  const seen = new Set();
  const out = [];
  for (const item of items) {
    const key = keyFn(item);
    if (seen.has(key)) continue;
    seen.add(key);
    out.push(item);
  }
  return out;
}
```

### src/chunk.js

```js
export function chunk(items, size) {
  if (!Number.isInteger(size) || size < 1) throw new RangeError('size must be a positive integer');
  const out = [];
  for (let index = 0; index < items.length; index += size) out.push(items.slice(index, index + size));
  return out;
}
```

### test/memoize.test.js

```js
import { describe, test, expect } from 'vitest';
import { memoize } from '../src/index.js';

describe('memoize', () => {
  test('calls the function once for the same argument', () => {
    let calls = 0;
    const double = memoize((n) => {
      calls += 1;
      return n * 2;
    });
    expect(double(2)).toBe(4);
    expect(double(2)).toBe(4);
    expect(calls).toBe(1);
  });

  test('keeps one entry per argument', () => {
    const double = memoize((n) => n * 2);
    double(1);
    double(2);
    double(1);
    expect(double.cache.size).toBe(2);
  });

  test('keyFn decides the key', () => {
    let calls = 0;
    const sum = memoize(
      (a, b) => {
        calls += 1;
        return a + b;
      },
      (a, b) => `${a}:${b}`,
    );
    expect(sum(1, 2)).toBe(3);
    expect(sum(1, 2)).toBe(3);
    expect(calls).toBe(1);
  });
});
```

### test/arrays.test.js

```js
import { describe, test, expect } from 'vitest';
import { chunk, uniqueBy, groupBy } from '../src/index.js';

describe('chunk', () => {
  test('splits into equal parts', () => {
    expect(chunk([1, 2, 3, 4], 2)).toEqual([[1, 2], [3, 4]]);
  });

  test('keeps the rest in the last part', () => {
    expect(chunk([1, 2, 3], 2)).toEqual([[1, 2], [3]]);
  });

  test('rejects a size of zero', () => {
    expect(() => chunk([1], 0)).toThrow(RangeError);
  });
});

describe('uniqueBy', () => {
  test('keeps the first item for every key', () => {
    const items = [
      { id: 1, name: 'a' },
      { id: 1, name: 'b' },
      { id: 2, name: 'c' },
    ];
    expect(uniqueBy(items, (item) => item.id).map((item) => item.name)).toEqual(['a', 'c']);
  });
});

describe('groupBy', () => {
  test('groups items by key', () => {
    const items = [
      { kind: 'a', value: 1 },
      { kind: 'b', value: 2 },
      { kind: 'a', value: 3 },
    ];
    expect(groupBy(items, (item) => item.kind)).toEqual({
      a: [{ kind: 'a', value: 1 }, { kind: 'a', value: 3 }],
      b: [{ kind: 'b', value: 2 }],
    });
  });

  test('passes the index to the key function', () => {
    expect(Object.keys(groupBy(['x', 'y', 'z'], (item, index) => (index < 2 ? 'first' : 'last')))).toEqual(['first', 'last']);
  });
});
```

### test/objects.test.js

```js
import { describe, test, expect } from 'vitest';
import { deepClone, pick, omit } from '../src/index.js';

describe('deepClone', () => {
  test('copies nested objects without sharing them', () => {
    const source = { a: { b: 1 } };
    const copy = deepClone(source);
    copy.a.b = 2;
    expect(source.a.b).toBe(1);
  });

  test('copies dates and maps', () => {
    const when = new Date('2026-11-30T00:00:00.000Z');
    const copy = deepClone({ when, map: new Map([['a', 1]]) });
    expect(copy.when.getTime()).toBe(when.getTime());
    expect(copy.when).not.toBe(when);
    expect(copy.map.get('a')).toBe(1);
  });

  test('keeps a cycle from looping forever', () => {
    const source = { name: 'root' };
    source.self = source;
    const copy = deepClone(source);
    expect(copy.self).toBe(copy);
    expect(copy.self).not.toBe(source);
  });
});

describe('pick', () => {
  test('keeps only the listed keys', () => {
    expect(pick({ a: 1, b: 2, c: 3 }, ['a', 'c'])).toEqual({ a: 1, c: 3 });
  });

  test('ignores a key the object does not have', () => {
    expect(pick({ a: 1 }, ['a', 'b'])).toEqual({ a: 1 });
  });
});

describe('omit', () => {
  test('removes the listed keys', () => {
    expect(omit({ a: 1, b: 2 }, ['b'])).toEqual({ a: 1 });
  });

  test('ignores a key the object does not have', () => {
    expect(omit({ a: 1 }, ['b'])).toEqual({ a: 1 });
  });
});
```

### test/functions.test.js

```js
import { describe, test, expect, vi } from 'vitest';
import { pipe, clamp, debounce } from '../src/index.js';

describe('pipe', () => {
  test('runs the functions from left to right', () => {
    const run = pipe((n) => n + 1, (n) => n * 2, (n) => `value ${n}`);
    expect(run(3)).toBe('value 8');
  });

  test('rejects an empty pipe', () => {
    expect(() => pipe()).toThrow(TypeError);
  });
});

describe('clamp', () => {
  test('keeps a value inside the range', () => {
    expect(clamp(5, 1, 10)).toBe(5);
  });

  test('pulls a value up to the minimum', () => {
    expect(clamp(-2, 1, 10)).toBe(1);
  });

  test('pulls a value down to the maximum', () => {
    expect(clamp(42, 1, 10)).toBe(10);
  });

  test('rejects a reversed range', () => {
    expect(() => clamp(1, 10, 1)).toThrow(RangeError);
  });
});

describe('debounce', () => {
  test('calls once after the wait', () => {
    vi.useFakeTimers();
    let calls = 0;
    const run = debounce(() => {
      calls += 1;
    }, 100);
    run();
    run();
    run();
    vi.advanceTimersByTime(99);
    expect(calls).toBe(0);
    vi.advanceTimersByTime(1);
    expect(calls).toBe(1);
    vi.useRealTimers();
  });

  test('cancel drops the waiting call', () => {
    vi.useFakeTimers();
    let calls = 0;
    const run = debounce(() => {
      calls += 1;
    }, 100);
    run();
    run.cancel();
    vi.advanceTimersByTime(200);
    expect(calls).toBe(0);
    vi.useRealTimers();
  });
});
```
