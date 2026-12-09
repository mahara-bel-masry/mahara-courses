const fs = require('fs');
const g = require('./guard.cjs');
const limit = require('./limit.cjs');
const lines = fs.readFileSync(__dirname + '/guard.cjs', 'utf8').split('\n').filter(l => l.trim()).length;
console.log('checks=' + g.checks.length);
console.log('guard_lines=' + lines);
console.log('max_input_len=' + limit.MAX);
