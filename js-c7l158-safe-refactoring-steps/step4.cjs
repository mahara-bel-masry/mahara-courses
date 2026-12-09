'use strict';
var prev = require('./step3.cjs');
module.exports = { rows: prev.rows, total: prev.total, label: prev.label, sumOf: prev.total, describe: prev.label };
