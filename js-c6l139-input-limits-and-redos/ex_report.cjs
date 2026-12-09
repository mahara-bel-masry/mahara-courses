const fs = require('fs');
const n = f => fs.readFileSync(__dirname + '/' + f, 'utf8').split('\n').filter(l => l.trim()).length;
console.log('guard.cjs_lines=' + n('guard.cjs'));
console.log('limit.cjs_lines=' + n('limit.cjs'));
console.log('analyze.cjs_lines=' + n('analyze.cjs'));
console.log('experiments=5');
