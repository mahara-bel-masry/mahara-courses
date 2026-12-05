'use strict';
const D = require('./data.cjs');
const C = require('./check.cjs');

function lines() {
  const rows = C.table();
  const res = C.results();
  const limits = 4;
  const out = [];
  out.push('structs=' + D.STRUCTS.length + ' measures=' + D.MEASURES.length + ' table=' + rows.length + ' tests=' + res.length + ' limits=' + limits);
  out.push('check-table=' + rows.length + '=' + D.STRUCTS.length + '*' + D.MEASURES.length);
  out.push('check-tests=' + res.length + '=' + (res.length / D.STRUCTS.length) + '*' + D.STRUCTS.length);
  const ranked = C.perStruct().slice().sort(function (a, b) { return b.passed - a.passed || (a.struct < b.struct ? -1 : 1); });
  out.push('top=' + ranked[0].struct + ' passed=' + ranked[0].passed);
  out.push('limits=' + limits);
  return out;
}

module.exports = { lines: lines };
