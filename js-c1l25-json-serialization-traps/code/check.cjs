'use strict';
const D = require('./data.cjs');

const T = {
  stringify: [
    { n: 1, name: 'plain-keys', v: function () { return Object.keys(JSON.parse(JSON.stringify(D.CASES[0].make()))).join(',') === 'a,b'; } },
    { n: 2, name: 'undef-dropped', v: function () { return JSON.stringify(D.CASES[2].make()) === '{"a":1}'; } },
    { n: 3, name: 'fn-dropped', v: function () { return JSON.stringify(D.CASES[3].make()) === '{"a":1}'; } },
    { n: 4, name: 'nan-null', v: function () { return JSON.stringify(D.CASES[4].make()) === '{"a":null,"b":null}'; } },
    { n: 5, name: 'date-iso', v: function () { return JSON.parse(JSON.stringify(D.CASES[5].make())).d === '1970-01-01T00:00:00.000Z'; } },
    { n: 6, name: 'map-empty', v: function () { return JSON.stringify(D.CASES[6].make()) === '{"m":{}}'; } },
    { n: 7, name: 'err-empty', v: function () { return JSON.stringify(D.CASES[7].make()) === '{"e":{}}'; } }
  ],
  parse: [
    { n: 1, name: 'parse-number', v: function () { return JSON.parse('{"a":1}').a === 1; } },
    { n: 2, name: 'parse-reviver', v: function () { return JSON.parse('{"a":1}', function (k, x) { return typeof x === 'number' ? x * 2 : x; }).a === 2; } },
    { n: 3, name: 'proto-not-value', v: function () { return JSON.parse('{"__proto__":{"x":1}}').x === undefined; } },
    { n: 4, name: 'proto-clean', v: function () { return Object.getPrototypeOf(JSON.parse('{"__proto__":{"x":1}}')) === Object.prototype; } },
    { n: 5, name: 'parse-throws', v: function () { try { JSON.parse('{a:1}'); return false; } catch (e) { return e.name === 'SyntaxError'; } } },
    { n: 6, name: 'parse-array', v: function () { return JSON.parse('[1,2]').length === 2; } },
    { n: 7, name: 'parse-big-number', v: function () { return typeof JSON.parse(D.BIG) === 'number'; } }
  ],
  source: [
    { n: 1, name: 'source-exists', v: function () { let s = null; JSON.parse('{"a":1}', function (k, x, ctx) { if (k === 'a') { s = ctx === undefined ? 'none' : 'yes'; } return x; }); return s === 'yes'; } },
    { n: 2, name: 'source-text', v: function () { let s = null; JSON.parse(D.BIG, function (k, x, ctx) { s = ctx.source; return x; }); return s === D.BIG; } },
    { n: 3, name: 'raw-israw', v: function () { return JSON.isRawJSON(JSON.rawJSON('1.0')) === true; } },
    { n: 4, name: 'raw-kept', v: function () { return JSON.stringify({ v: JSON.rawJSON('1.0') }) === '{"v":1.0}'; } },
    { n: 5, name: 'raw-invalid', v: function () { try { JSON.rawJSON('x'); return false; } catch (e) { return e.name === 'SyntaxError'; } } },
    { n: 6, name: 'raw-not-number', v: function () { return JSON.isRawJSON({}) === false; } },
    { n: 7, name: 'source-context-object', v: function () { let ok = false; JSON.parse('{"a":1}', function (k, x, ctx) { if (k === 'a') { ok = typeof ctx === 'object' && ctx !== null; } return x; }); return ok; } }
  ],
  edge: [
    { n: 1, name: 'circular-throws', v: function () { const c = {}; c.self = c; try { JSON.stringify(c); return false; } catch (e) { return e.name === 'TypeError'; } } },
    { n: 2, name: 'bigint-throws', v: function () { try { JSON.stringify({ x: 1n }); return false; } catch (e) { return e.name === 'TypeError'; } } },
    { n: 3, name: 'replacer-list', v: function () { return JSON.stringify({ a: 1, b: 2 }, ['a']) === '{"a":1}'; } },
    { n: 4, name: 'replacer-fn', v: function () { return JSON.stringify({ a: 1, b: 2 }, function (k, x) { return k === 'b' ? undefined : x; }) === '{"a":1}'; } },
    { n: 5, name: 'space-indent', v: function () { return JSON.stringify({ a: 1 }, null, 2).indexOf('\n') >= 0; } },
    { n: 6, name: 'tojson-used', v: function () { return JSON.stringify({ a: 1, toJSON: function () { return { b: 2 }; } }) === '{"b":2}'; } },
    { n: 7, name: 'quote-escaped', v: function () { return JSON.stringify('a"b') === '"a\\"b"'; } }
  ]
};

function results() {
  const out = [];
  for (const fam of D.FAMILIES) {
    for (const t of T[fam]) { out.push({ n: t.n, name: t.name, family: fam, pass: t.v() === true }); }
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
