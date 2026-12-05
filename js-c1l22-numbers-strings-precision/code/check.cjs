'use strict';
const D = require('./data.cjs');

const V = {
  float: [
    { n: 1, name: 'sum-not-equal', v: function () { return (0.1 + 0.2) !== 0.3; } },
    { n: 2, name: 'fixed-rounds', v: function () { return (0.1 + 0.2).toFixed(2) === '0.30'; } },
    { n: 3, name: 'mul-not-equal', v: function () { return (0.1 * 3) !== 0.3; } },
    { n: 4, name: 'third-short', v: function () { return (1 / 3).toFixed(5) === '0.33333'; } },
    { n: 5, name: 'third-intl', v: function () { return D.intl(1 / 3, 'en-US') === '0.333'; } },
    { n: 6, name: 'third-length', v: function () { return String(1 / 3).length === 19; } },
    { n: 7, name: 'sub-not-equal', v: function () { return (0.3 - 0.1) !== 0.2; } }
  ],
  safe: [
    { n: 1, name: 'max-collision', v: function () { return (D.MAX + 1) === (D.MAX + 2); } },
    { n: 2, name: 'pow-collision', v: function () { return (Math.pow(2, 53) + 1) === Math.pow(2, 53); } },
    { n: 3, name: 'max-is-limit', v: function () { return D.MAX === Math.pow(2, 53) - 1; } },
    { n: 4, name: 'unsafe-flag', v: function () { return Number.isSafeInteger(Math.pow(2, 53)) === false; } },
    { n: 5, name: 'bigint-sees', v: function () { return (BigInt(Math.pow(2, 53)) + 1n) !== BigInt(Math.pow(2, 53)); } },
    { n: 6, name: 'string-same', v: function () { return String(Math.pow(2, 53) + 1) === String(Math.pow(2, 53)); } },
    { n: 7, name: 'intl-groups', v: function () { return D.intl(D.MAX, 'en-US') === '9,007,199,254,740,991'; } }
  ],
  string: [
    { n: 1, name: 'escape-exists', v: function () { return typeof RegExp.escape === 'function'; } },
    { n: 2, name: 'escape-matches', v: function () { return D.STRS.every(function (s) { return new RegExp(D.esc(s)).test(s); }); } },
    { n: 3, name: 'escape-tight', v: function () { return D.STRS.every(function (s) { return new RegExp('^' + D.esc(s) + '$').test(s + '-x') === false; }); } },
    { n: 4, name: 'escape-backslash', v: function () { return D.esc('.b*c').indexOf('\\') === 0; } },
    { n: 5, name: 'dot-wild', v: function () { return new RegExp('a.b').test('axb') === true; } },
    { n: 6, name: 'double-escape', v: function () { return D.esc(D.esc('.b*c')) !== D.esc('.b*c'); } },
    { n: 7, name: 'escape-empty', v: function () { return D.esc('') === ''; } }
  ],
  intl: [
    { n: 1, name: 'en-comma', v: function () { return D.intl(1234.5, 'en-US') === '1,234.5'; } },
    { n: 2, name: 'ar-digits', v: function () { return D.intl(1234.5, 'ar-EG') === '١٬٢٣٤٫٥'; } },
    { n: 3, name: 'max-fraction', v: function () { return D.intl(1 / 3, 'en-US') === '0.333'; } },
    { n: 4, name: 'currency', v: function () { return new Intl.NumberFormat('en-US', { style: 'currency', currency: 'USD' }).format(5).indexOf('$') >= 0; } },
    { n: 5, name: 'grouping', v: function () { return D.intl(1000000, 'en-US') === '1,000,000'; } },
    { n: 6, name: 'nan-text', v: function () { return D.intl(NaN, 'en-US') === 'NaN'; } },
    { n: 7, name: 'neg-zero', v: function () { return D.intl(-0, 'en-US') === '-0'; } }
  ]
};

function results() {
  const out = [];
  for (const fam of D.FAMILIES) {
    for (const t of V[fam]) { out.push({ n: t.n, name: t.name, family: fam, pass: t.v() === true }); }
  }
  return out;
}

function perFamily() {
  const res = results();
  return D.FAMILIES.map(function (fam) {
    const mine = res.filter(function (r) { return r.family === fam; });
    return { family: fam, passed: mine.filter(function (r) { return r.pass; }).length, total: mine.length };
  });
}

module.exports = { table: D.table, results: results, perFamily: perFamily };
