'use strict';
const fs = require('node:fs');
const path = require('node:path');
const notes = JSON.parse(fs.readFileSync(path.join(path.dirname(__filename), 'notes.json'), 'utf8'));
const cache = {};
const linesOf = (f) => cache[f] || (cache[f] = fs.readFileSync(path.join(path.dirname(__filename), f), 'utf8').split('\n'));
let ok = 0, bad = 0;
for (const n of notes) {
  const l = linesOf(n.file)[n.line - 1];
  if (l === undefined) { bad += 1; console.log(`missing line for note ${n.id}`); continue; }
  ok += 1;
  console.log(`note_${n.id}=${n.file}:${n.line}:${l.trim().slice(0, 40)}`);
}
console.log(`notes=${notes.length}`);
console.log(`cited_lines_exist=${ok}`);
console.log(`cited_lines_missing=${bad}`);
