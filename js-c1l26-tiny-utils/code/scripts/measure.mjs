import { clamp, chunk, pick, omit, groupBy, uniqueBy, pipe, memoize, debounce, deepClone } from '../src/index.js';

const say = (k, v) => console.log(k + ': ' + v);

say('exports', [clamp, chunk, pick, omit, groupBy, uniqueBy, pipe, memoize, debounce, deepClone].length);
say('clamp(15,0,10)', clamp(15, 0, 10));
say('chunk(7,3) sizes', chunk([1, 2, 3, 4, 5, 6, 7], 3).map((c) => c.length).join(','));
say('pick missing keys', Object.keys(pick({ a: 1 }, ['a', 'zz'])).length);
say('omit left', Object.keys(omit({ a: 1, b: 2, c: 3 }, ['b'])).length);
say('groupBy buckets', Object.keys(groupBy(['aa', 'ab', 'bc'], (s) => s[0])).length);
say('uniqueBy kept', uniqueBy([{ id: 1 }, { id: 2 }, { id: 1 }, { id: 3 }], (x) => x.id).length);
say('pipe(5)', pipe((x) => x + 1, (x) => x * 2, (x) => x - 3)(5));

let calls = 0;
const m = memoize((x) => { calls += 1; return x * 2; });
m(2); m(2); m(3);
say('memoize calls for 3 calls', calls);

let objCalls = 0;
const mo = memoize((o) => { objCalls += 1; return o.id; });
mo({ id: 1 }); mo({ id: 2 });
say('memoize object args calls', objCalls);

let fired = 0;
const d = debounce(() => { fired += 1; }, 5);
d(); d(); d(); d(); d();
await new Promise((r) => setTimeout(r, 30));
say('debounce fired', fired);

const a = { name: 'a', when: new Date(0), list: [1, 2] };
a.self = a;
const b = deepClone(a);
say('clone cycle is self', b.self === b);
say('clone new object', b !== a);
say('clone date kept', b.when instanceof Date);
say('clone list separate', b.list !== a.list);
