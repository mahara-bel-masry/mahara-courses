'use strict';
const { ITEMS, CONFIGS, OPS } = require('./data.cjs');
function make(config, calls) {
  if (config.kind === 'array') return ITEMS.slice();
  if (config.kind === 'plain') return { one: ITEMS[0], two: ITEMS[1], three: ITEMS[2] };
  if (config.kind === 'custom') {
    return {
      [Symbol.iterator]() {
        let i = 0;
        return {
          next() {
            if (i < ITEMS.length) { const v = ITEMS[i]; i += 1; return { value: v, done: false }; }
            return { value: undefined, done: true };
          },
        };
      },
    };
  }
  const it = {
    i: 0,
    next() {
      if (this.i < ITEMS.length) { const v = ITEMS[this.i]; this.i += 1; return { value: v, done: false }; }
      return { value: undefined, done: true };
    },
  };
  it[Symbol.iterator] = function () { return this; };
  return it;
}
function counter(obj, calls) {
  const itr = obj[Symbol.iterator]();
  return {
    next() { calls.n += 1; return itr.next(); },
    [Symbol.iterator]() { return this; },
  };
}
function run(config, op) {
  const calls = { n: 0 };
  const obj = make(config, calls);
  const items = [];
  let threw = false;
  try {
    if (op.kind === 'loop') { for (const v of counter(obj, calls)) items.push(v); }
    else if (op.kind === 'spread') { for (const v of [...counter(obj, calls)]) items.push(v); }
    else if (op.kind === 'destructure') { const [a, b] = counter(obj, calls); items.push(a, b); }
    else if (op.kind === 'from') {
      const src = typeof obj[Symbol.iterator] === 'function' ? counter(obj, calls) : obj;
      for (const v of Array.from(src)) items.push(v);
    }
    else if (op.kind === 'manual') {
      const itr = counter(obj, calls);
      for (let k = 0; k < 4; k += 1) { const r = itr.next(); if (!r.done) items.push(r.value); }
    }
  } catch (e) { threw = true; }
  return { items, calls: calls.n, threw };
}
const TESTS = [
  { name: 'المكرر متاح', fn: (c) => { const calls = { n: 0 }; const o = make(c, calls); return typeof o[Symbol.iterator] === 'function'; } },
  { name: 'المكرر عنده دالة تالية', fn: (c) => { const calls = { n: 0 }; const o = make(c, calls); try { return typeof o[Symbol.iterator]().next === 'function'; } catch (e) { return false; } } },
  { name: 'اللفة بتلم التلاتة', fn: (c) => run(c, OPS[0]).items.length === 3 },
  { name: 'السبريد بيرجع مصفوفة', fn: (c) => run(c, OPS[1]).items.length === 3 },
  { name: 'النداء بعد الخلاص مقفول', fn: (c) => { const calls = { n: 0 }; const o = make(c, calls); try { const itr = o[Symbol.iterator](); for (let k = 0; k < 4; k += 1) itr.next(); return itr.next().done === true; } catch (e) { return false; } } },
  { name: 'اللفة التانية بتبدأ من الأول', fn: (c) => { const calls = { n: 0 }; const o = make(c, calls); try { return [...o].length === 3 && [...o].length === 3; } catch (e) { return false; } } },
  { name: 'الطريقة شغالة على كائن مش مصفوفة', fn: (c) => { const calls = { n: 0 }; const o = make(c, calls); try { return !Array.isArray(o) && [...o].length === 3; } catch (e) { return false; } } },
];
function passCount(config) { return TESTS.filter((t) => t.fn(config)).length; }
module.exports = { make, counter, run, TESTS, passCount, CONFIGS, OPS };
