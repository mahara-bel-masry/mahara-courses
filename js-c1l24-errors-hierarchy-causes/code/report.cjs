'use strict';
const D = require('./data.cjs');
const C = require('./check.cjs');

function lines() {
  const rows = C.table();
  const res = C.results();
  const limits = 4;
  const out = [];
  out.push('cases=' + D.CASES.length + ' measures=' + D.MEASURES.length + ' table=' + rows.length + ' tests=' + res.length + ' limits=' + limits);
  out.push('check-table=' + rows.length + '=' + D.CASES.length + '*' + D.MEASURES.length);
  out.push('check-tests=' + res.length + '=' + (res.length / D.FAMILIES.length) + '*' + D.FAMILIES.length);
  const ranked = C.perFamily().slice().sort(function (a, b) { return b.passed - a.passed || (a.family < b.family ? -1 : 1); });
  out.push('top=' + ranked[0].family + ' passed=' + ranked[0].passed);
  out.push('second=' + ranked[1].family + ' passed=' + ranked[1].passed);
  out.push('limits=' + limits);
  return out;
}

module.exports = { lines: lines };
