'use strict';
// تمان حالات تحويل، وأربع قياسات لكل حالة
const CASES = [
  { id: 'plain', make: function () { return { a: 1, b: 'x' }; } },
  { id: 'nested', make: function () { return { a: { b: { c: 1 } } }; } },
  { id: 'undef', make: function () { return { a: 1, b: undefined }; } },
  { id: 'fn', make: function () { return { a: 1, b: function () { return 1; } }; } },
  { id: 'nan', make: function () { return { a: NaN, b: Infinity }; } },
  { id: 'date', make: function () { return { d: new Date(0) }; } },
  { id: 'map', make: function () { return { m: new Map([['k', 'v']]) }; } },
  { id: 'err', make: function () { return { e: new Error('boom') }; } }
];
const MEASURES = ['text', 'keys', 'nulls', 'stable'];
const FAMILIES = ['stringify', 'parse', 'source', 'edge'];
const BIG = '123456789012345678901234567890';

function measure(c, m) {
  const o = c.make();
  const t = JSON.stringify(o);
  const p = JSON.parse(t);
  if (m === 'text') return t;
  if (m === 'keys') return Object.keys(p).join(',');
  if (m === 'nulls') return String(t.indexOf('null') >= 0);
  return String(JSON.stringify(p) === t);
}

function table() {
  const rows = [];
  for (const c of CASES) { for (const m of MEASURES) { rows.push({ id: c.id, measure: m, value: measure(c, m) }); } }
  return rows;
}

module.exports = { CASES: CASES, MEASURES: MEASURES, FAMILIES: FAMILIES, BIG: BIG, measure: measure, table: table };
