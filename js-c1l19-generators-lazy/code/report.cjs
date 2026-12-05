'use strict';
const { OPS, CFGS } = require('./data.cjs');
const { table, results, perCfg } = require('./check.cjs');

function lines() {
  const rows = table();
  const res = results();
  const limits = 4;
  const out = [];
  out.push('ops=' + OPS.length + ' configs=' + CFGS.length + ' table=' + rows.length + ' tests=' + res.length + ' limits=' + limits);
  out.push('check-table=' + rows.length + '=' + OPS.length + '*' + CFGS.length);
  out.push('check-tests=' + res.length + '=' + (res.length / CFGS.length) + '*' + CFGS.length);
  const ranked = perCfg().slice().sort(function (a, b) { return b.passed - a.passed || (a.cfg < b.cfg ? -1 : 1); });
  out.push('top=' + ranked[0].cfg + ' passed=' + ranked[0].passed);
  out.push('limits=' + limits);
  return out;
}

module.exports = { lines: lines };
