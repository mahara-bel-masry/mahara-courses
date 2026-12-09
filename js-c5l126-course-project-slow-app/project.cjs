const before = require('./before.json');
const after = require('./after.json');
const budgets = require('./budgets.json');
const keys = Object.keys(before);
function delta(k) { return Math.round((before[k] - after[k]) * 100) / 100; }
function pct(k) { return Math.round((before[k] - after[k]) / before[k] * 100); }
module.exports = { before, after, budgets, keys, delta, pct };
