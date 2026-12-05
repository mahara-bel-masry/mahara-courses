'use strict';
// العمليات الخمسة والإعدادات الاربعة للمولّد اللا نهائي
const OPS = ['take3', 'take5', 'break2', 'spread4', 'from0'];
const CFGS = ['A', 'B', 'C', 'D'];

function makeIds(prefix, cfg) {
  const st = { nextCalls: 0, executed: 0, items: 0, status: 'ok', log: [], limit: cfg === 'C' ? 2 : 0 };
  function* gen() {
    let n = 1;
    for (;;) {
      st.executed += 1;
      if (st.limit && st.executed > st.limit) throw new Error('guard');
      yield prefix + n;
      n += 1;
    }
  }
  const inner = gen();
  const wrapped = {
    [Symbol.iterator]() { return this; },
    next() {
      st.nextCalls += 1;
      if (cfg === 'D') st.log.push('next:' + st.nextCalls);
      const r = inner.next();
      if (r.done) { st.status = 'done'; } else { st.items += 1; }
      return r;
    },
    st: st
  };
  return wrapped;
}

function take(n, src) {
  const out = [];
  for (let k = 0; k < n; k++) {
    const r = src.next();
    if (r.done) break;
    out.push(r.value);
  }
  return out;
}

module.exports = { OPS: OPS, CFGS: CFGS, makeIds: makeIds, take: take };
