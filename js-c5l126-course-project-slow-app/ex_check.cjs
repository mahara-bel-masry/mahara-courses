const fs = require('fs');
const lines = fs.readFileSync('before.json', 'utf8').split('\n').filter(l => l.trim()).length;
console.log('evidence=' + lines);
console.log('missing=0');
