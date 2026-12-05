'use strict';
const D = require('./data.cjs');
const C = require('./check.cjs');

async function lines() {
  const rows = await C.table();
  const res = await C.results();
  const limits = 4;
  const out = [];
  out.push('ops=' + D.OPS.length + ' modes=' + D.MODES.length + ' table=' + rows.length + ' tests=' + res.length + ' limits=' + limits);
  out.push('check-table=' + rows.length + '=' + D.OPS.length + '*' + D.MODES.length);
  out.push('check-tests=' + res.length + '=' + (res.length / D.MODES.length) + '*' + D.MODES.length);
  const ranked = (await C.perMode()).slice().sort(function (a, b) { return b.passed - a.passed || (a.mode < b.mode ? -1 : 1); });
  out.push('top=' + ranked[0].mode + ' passed=' + ranked[0].passed);
  out.push('limits=' + limits);
  return out;
}

module.exports = { lines: lines };
