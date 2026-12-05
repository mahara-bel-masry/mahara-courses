'use strict';
const D = require('./data.cjs');
const OPS = D.OPS, MODES = D.MODES, REF = D.REF;

async function runOp(op, mode) {
  const st = { pulls: 0 };
  let result;
  if (mode === 'M1') result = D.manual(op, st);
  else if (mode === 'M2') result = D.lazy(op, st);
  else if (mode === 'M3') result = D.eager(op, st);
  else result = await D.asyncRun(op, st);
  const same = JSON.stringify(result) === JSON.stringify(REF[op]);
  return { op: op, mode: mode, result: result, pulls: st.pulls, same: same };
}

async function table() {
  const rows = [];
  for (const op of OPS) { for (const mode of MODES) { rows.push(await runOp(op, mode)); } }
  return rows;
}

const TESTS = [
  { n: 1, name: 'same-firstTwoDoubled', op: 'firstTwoDoubled' },
  { n: 2, name: 'same-evensAll', op: 'evensAll' },
  { n: 3, name: 'same-afterThree', op: 'afterThree' },
  { n: 4, name: 'same-totalSum', op: 'totalSum' },
  { n: 5, name: 'same-countBig', op: 'countBig' },
  { n: 6, name: 'pulls-two', op: 'firstTwoDoubled' },
  { n: 7, name: 'async-same', op: 'totalSum' }
];

async function verdict(t, mode) {
  const r = await runOp(t.op, mode);
  if (t.name.indexOf('same-') === 0) return r.same === true;
  if (t.name === 'pulls-two') return r.pulls === 2;
  if (t.name === 'async-same') return r.same === true && r.pulls === 10;
  return false;
}

async function results() {
  const out = [];
  for (const t of TESTS) { for (const mode of MODES) { out.push({ n: t.n, name: t.name, mode: mode, pass: await verdict(t, mode) }); } }
  return out;
}

async function perMode() {
  const res = await results();
  const out = [];
  for (const mode of MODES) {
    const mine = res.filter(function (r) { return r.mode === mode; });
    out.push({ mode: mode, passed: mine.filter(function (r) { return r.pass; }).length, total: mine.length });
  }
  return out;
}

module.exports = { runOp: runOp, table: table, TESTS: TESTS, results: results, perMode: perMode };
