const fs = require('fs');
const path = require('path');
function load() { return JSON.parse(fs.readFileSync(path.join(__dirname, 'recording.json'), 'utf8')); }
function sum(list, key) { return list.reduce((s, m) => s + m[key], 0); }
function totalMs(list) { return sum(list, 'parse_ms') + sum(list, 'compile_ms') + sum(list, 'execute_ms'); }
function totalKb(list) { return sum(list, 'kb'); }
function beforeAll(rec) { return rec.before.modules; }
function afterInitial(rec) { return rec.after.initial; }
function afterLazy(rec) { return rec.after.lazy; }
module.exports = { load, sum, totalMs, totalKb, beforeAll, afterInitial, afterLazy };
