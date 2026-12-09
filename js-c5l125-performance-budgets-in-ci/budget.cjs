const data = require('./budgets.json');
const B = data.budgets;
const TOL = data.tolerance;
const keys = Object.keys(B);
function run(name) { return data.runs.find(r => r.name === name); }
function strictOver(name) { const r = run(name); return keys.filter(k => r[k] > B[k]); }
function tolerantOver(name) { const r = run(name); return keys.filter(k => r[k] > B[k] * (1 + TOL)); }
function allowed(k) { return Math.round(B[k] * (1 + TOL)); }
module.exports = { data, B, TOL, keys, run, strictOver, tolerantOver, allowed };
