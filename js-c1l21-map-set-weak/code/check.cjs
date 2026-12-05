'use strict';
const D = require('./data.cjs');
const STRUCTS = D.STRUCTS, MEASURES = D.MEASURES;

function runStruct(name) {
  const st = D.adapter(name);
  st.touches = 0;
  const added = D.fill(st);
  const beforeLook = st.touches;
  const hits = D.lookups(st);
  const lookTouches = st.touches - beforeLook;
  const gone = D.deletes(st);
  return {
    struct: name,
    accepted: added.accepted,
    threw: added.threw,
    hits: hits,
    gone: gone,
    size: st.size(),
    iterable: st.iterable(),
    numberKey: D.numberKey(name),
    touches: st.touches,
    lookTouches: lookTouches
  };
}

function table() {
  const rows = [];
  for (const name of STRUCTS) {
    const r = runStruct(name);
    const cell = {
      add: String(r.accepted),
      hit: String(r.hits),
      del: String(r.gone),
      size: String(r.size),
      iter: r.iterable ? 'yes' : 'no'
    };
    for (const m of MEASURES) { rows.push({ struct: name, measure: m, value: cell[m] }); }
  }
  return rows;
}

const TESTS = [
  { n: 1, name: 'add-count' },
  { n: 2, name: 'hits-seven' },
  { n: 3, name: 'deletes-three' },
  { n: 4, name: 'size-known' },
  { n: 5, name: 'iterable' },
  { n: 6, name: 'rejects-number' },
  { n: 7, name: 'scan-steps' }
];

function verdict(t, r) {
  if (t.name === 'add-count') return r.accepted === D.VALUES[r.struct].length;
  if (t.name === 'hits-seven') return r.hits === 7;
  if (t.name === 'deletes-three') return r.gone === 3;
  if (t.name === 'size-known') return r.size !== 'NA';
  if (t.name === 'iterable') return r.iterable === true;
  if (t.name === 'rejects-number') return r.numberKey === 'throws';
  if (t.name === 'scan-steps') return D.scanAll().steps === 38 && r.lookTouches === 7;
  return false;
}

function results() {
  const out = [];
  for (const t of TESTS) {
    for (const name of STRUCTS) { out.push({ n: t.n, name: t.name, struct: name, pass: verdict(t, runStruct(name)) }); }
  }
  return out;
}

function perStruct() {
  const res = results();
  const out = [];
  for (const name of STRUCTS) {
    const mine = res.filter(function (r) { return r.struct === name; });
    out.push({ struct: name, passed: mine.filter(function (r) { return r.pass; }).length, total: mine.length });
  }
  return out;
}

module.exports = { runStruct: runStruct, table: table, TESTS: TESTS, results: results, perStruct: perStruct };
