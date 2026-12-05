'use strict';
// تمان حالات رقمية، وأربع قياسات لكل حالة، وتلات نصوص للتحويل الآمن
const CASES = [
  { id: 'sum', value: 0.1 + 0.2, target: 0.3 },
  { id: 'sub', value: 0.3 - 0.1, target: 0.2 },
  { id: 'mul', value: 0.1 * 3, target: 0.3 },
  { id: 'third', value: 1 / 3, target: null },
  { id: 'big', value: Math.pow(2, 53), target: null },
  { id: 'neg', value: -0, target: 0 },
  { id: 'nan', value: NaN, target: null },
  { id: 'inf', value: Infinity, target: null }
];
const MEASURES = ['raw', 'eq', 'fixed', 'intl'];
const FAMILIES = ['float', 'safe', 'string', 'intl'];
const STRS = ['.b*c', 'x+y?', '(a|b)'];
const MAX = Number.MAX_SAFE_INTEGER;

function intl(x, loc) {
  return new Intl.NumberFormat(loc, { maximumFractionDigits: 3 }).format(x);
}

function measure(c, m) {
  if (m === 'raw') return String(c.value);
  if (m === 'eq') return c.target === null ? 'NA' : String(c.value === c.target);
  if (m === 'fixed') return c.value.toFixed(2);
  return intl(c.value, 'en-US');
}

function table() {
  const rows = [];
  for (const c of CASES) { for (const m of MEASURES) { rows.push({ id: c.id, measure: m, value: measure(c, m) }); } }
  return rows;
}

function esc(s) { return RegExp.escape(s); }

module.exports = { CASES: CASES, MEASURES: MEASURES, FAMILIES: FAMILIES, STRS: STRS, MAX: MAX, intl: intl, measure: measure, table: table, esc: esc };
