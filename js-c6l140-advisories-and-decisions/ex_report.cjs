const fs = require('fs');
const n = f => fs.readFileSync(__dirname + '/' + f, 'utf8').split('\n').filter(l => l.trim()).length;
console.log('parse.cjs_lines=' + n('parse.cjs'));
console.log('decide.cjs_lines=' + n('decide.cjs'));
console.log('experiments=5');
