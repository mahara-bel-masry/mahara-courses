const fs = require('fs');
const path = require('path');
function load() { return JSON.parse(fs.readFileSync(path.join(__dirname, 'recording.json'), 'utf8')); }
function naiveFib(n) { if (n < 2) return n; return naiveFib(n - 1) + naiveFib(n - 2); }
function naiveCalls(n) { if (n < 2) return 1; return 1 + naiveCalls(n - 1) + naiveCalls(n - 2); }
function memoCalls(n) { return n < 2 ? 1 : 2 * n - 1; }
function fibValue(n) { let a = 0, b = 1; for (let i = 0; i < n; i++) { const t = a + b; a = b; b = t; } return a; }
module.exports = { load, naiveFib, naiveCalls, memoCalls, fibValue };
