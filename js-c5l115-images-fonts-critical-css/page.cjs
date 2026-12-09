const fs = require('fs');
const path = require('path');
function load() { return JSON.parse(fs.readFileSync(path.join(__dirname, 'recording.json'), 'utf8')); }
function kb(list) { return list.reduce((s, a) => s + a.kb, 0); }
function blocking(list) { return list.filter((a) => a.blocking === true); }
function kind(list, k) { return list.filter((a) => a.kind === k); }
module.exports = { load, kb, blocking, kind };
