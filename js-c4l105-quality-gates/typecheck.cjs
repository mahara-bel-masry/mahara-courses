const fs = require('fs');
const path = require('path');
const dir = path.join(__dirname, 'src');
const files = fs.readdirSync(dir).filter((f) => f.endsWith('.cjs')).sort();
let functions = 0;
let annotated = 0;
let missing = 0;
for (const f of files) {
  const src = fs.readFileSync(path.join(dir, f), 'utf8');
  const blocks = src.split('/**').slice(1);
  for (const b of blocks) {
    const parts = b.split('*/');
    const head = parts[0];
    const after = parts[1] || '';
    const m = after.match(/function\s+(\w+)\s*\(([^)]*)\)/);
    if (!m) continue;
    functions = functions + 1;
    const params = m[2].split(',').map((s) => s.trim()).filter(Boolean);
    const tags = (head.match(/@param/g) || []).length;
    if (tags === params.length) annotated = annotated + 1;
    else missing = missing + 1;
  }
}
console.log('files=' + files.length);
console.log('functions=' + functions);
console.log('annotated=' + annotated);
console.log('missing_param_tags=' + missing);
