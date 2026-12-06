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
