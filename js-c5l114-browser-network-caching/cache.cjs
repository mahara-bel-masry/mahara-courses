const fs = require('fs');
const path = require('path');
function load() { return JSON.parse(fs.readFileSync(path.join(__dirname, 'recording.json'), 'utf8')); }
function totalKb(list) { return list.reduce((s, a) => s + a.kb, 0); }
function networkList(rec) { return rec.assets.filter((a) => !a.cacheable); }
function cachedList(rec) { return rec.assets.filter((a) => a.cacheable); }
module.exports = { load, totalKb, networkList, cachedList };
