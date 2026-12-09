const fs = require('fs');
const path = require('path');
function load() { return JSON.parse(fs.readFileSync(path.join(__dirname, 'recording.json'), 'utf8')); }
function phase(rec, name) { return rec.phases.find((p) => p.name === name); }
function totalMs(rec) { return rec.phases.reduce((s, p) => s + p.ms, 0); }
function sharePct(rec, name) { return Math.round((phase(rec, name).ms / totalMs(rec)) * 100); }
function moduleTotal(m) { return m.parse_ms + m.compile_ms + m.execute_ms; }
function biggest(rec) { return rec.modules.slice().sort((a, b) => (b.kb - a.kb) || (a.id < b.id ? -1 : 1))[0]; }
function costliest(rec) { return rec.modules.slice().sort((a, b) => (moduleTotal(b) - moduleTotal(a)) || (a.id < b.id ? -1 : 1))[0]; }
function totalKb(rec) { return rec.modules.reduce((s, m) => s + m.kb, 0); }
function selfTotal(rec) { return rec.functions.reduce((s, f) => s + f.self_ms, 0); }
function hottest(rec) { return rec.functions.slice().sort((a, b) => (b.self_ms - a.self_ms) || (a.id < b.id ? -1 : 1))[0]; }
function over(rec, t) { return rec.functions.filter((f) => f.self_ms >= t).sort((a, b) => (b.self_ms - a.self_ms) || (a.id < b.id ? -1 : 1)); }
module.exports = { load, phase, totalMs, sharePct, moduleTotal, biggest, costliest, totalKb, selfTotal, hottest, over };
