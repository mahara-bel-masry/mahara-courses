'use strict';
const { OPS, CFGS, makeIds, take } = require('./data.cjs');

function runOp(op, cfg) {
  const src = makeIds('id-', cfg);
  let items = [];
  try {
    if (op === 'take3') items = take(3, src);
    else if (op === 'take5') items = take(5, src);
    else if (op === 'break2') {
      for (const v of src) { items.push(v); if (items.length === 2) break; }
    } else if (op === 'spread4') items = [...take(4, src)];
    else if (op === 'from0') items = Array.from(take(0, src));
  } catch (e) {
    src.st.status = 'throw';
  }
  return { next: src.st.nextCalls, exec: src.st.executed, items: items.length, status: src.st.status, log: src.st.log };
}

function table() {
  const rows = [];
  for (const op of OPS) for (const cfg of CFGS) rows.push(Object.assign({ op: op, cfg: cfg }, runOp(op, cfg)));
  return rows;
}

const TESTS = [
  { n: 1, name: 'take3-items', cfg: 'A', run: function () { return runOp('take3', 'A').items === 3; } },
  { n: 2, name: 'take3-exec', cfg: 'A', run: function () { const r = runOp('take3', 'A'); return r.exec === 3 && r.next === 3; } },
  { n: 3, name: 'take1000', cfg: 'A', run: function () { const s = makeIds('id-', 'A'); return take(1000, s).length === 1000 && s.st.executed === 1000; } },
  { n: 4, name: 'break2', cfg: 'A', run: function () { const r = runOp('break2', 'A'); return r.items === 2 && r.exec === 2; } },
  { n: 5, name: 'from0', cfg: 'A', run: function () { const r = runOp('from0', 'A'); return r.items === 0 && r.exec === 0; } },
  { n: 6, name: 'log', cfg: 'D', run: function () { const r = runOp('take3', 'D'); return r.log.length === 3; } },
  { n: 7, name: 'guard', cfg: 'C', run: function () { const r = runOp('take3', 'C'); return r.status === 'throw'; } }
];

function results() {
  const out = [];
  for (const t of TESTS) for (const cfg of CFGS) out.push({ n: t.n, name: t.name, cfg: cfg, pass: runWith(t, cfg) });
  return out;
}

function runWith(t, cfg) {
  try {
    if (t.name === 'take3-items') return runOp('take3', cfg).items === 3;
    if (t.name === 'take3-exec') { const r = runOp('take3', cfg); return r.exec === 3 && r.next === 3; }
    if (t.name === 'take1000') { const s = makeIds('id-', cfg); return take(1000, s).length === 1000 && s.st.executed === 1000; }
    if (t.name === 'break2') { const r = runOp('break2', cfg); return r.items === 2 && r.exec === 2; }
    if (t.name === 'from0') { const r = runOp('from0', cfg); return r.items === 0 && r.exec === 0; }
    if (t.name === 'log') { const r = runOp('take3', cfg); return r.log.length === 3; }
    if (t.name === 'guard') { const r = runOp('take3', cfg); return r.status === 'throw'; }
    return false;
  } catch (e) {
    return false;
  }
}

function perCfg() {
  const res = results();
  return CFGS.map(function (cfg) {
    const mine = res.filter(function (r) { return r.cfg === cfg; });
    return { cfg: cfg, passed: mine.filter(function (r) { return r.pass; }).length, total: mine.length };
  });
}

module.exports = { runOp: runOp, table: table, TESTS: TESTS, results: results, perCfg: perCfg };
