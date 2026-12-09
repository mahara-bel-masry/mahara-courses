const fs = require('fs');
const path = require('path');
const dir = path.join(__dirname, 'src');
const files = fs.readdirSync(dir).filter((f) => f.endsWith('.cjs')).sort();
let varUses = 0;
let longLines = 0;
let trailing = 0;
for (const f of files) {
  const lines = fs.readFileSync(path.join(dir, f), 'utf8').split('\n');
  for (const line of lines) {
    if (/\bvar\s/.test(line)) varUses = varUses + 1;
    if (line.length > 80) longLines = longLines + 1;
    if (/[ \t]+$/.test(line)) trailing = trailing + 1;
  }
}
console.log('files=' + files.length);
console.log('rules=3');
console.log('var_uses=' + varUses);
console.log('long_lines=' + longLines);
console.log('trailing_spaces=' + trailing);
console.log('findings=' + (varUses + longLines + trailing));
