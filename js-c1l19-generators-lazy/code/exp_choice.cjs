'use strict';
const { perCfg } = require('./check.cjs');
const rows = perCfg().slice().sort(function (a, b) { return b.passed - a.passed || (a.cfg < b.cfg ? -1 : 1); });
const top = rows[0], second = rows[1];
console.log('choice=' + top.cfg + ' passed=' + top.passed + ' total=' + top.total);
console.log('second=' + second.cfg + ' passed=' + second.passed);
console.log('gap=' + (top.passed - second.passed));
console.log('configs=' + rows.length);
