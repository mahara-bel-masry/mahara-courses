'use strict';
// check the notes against the changed module: a location must name a real place
const fs = require('fs');
const path = require('path');
const notes = fs.readFileSync(path.join(__dirname, 'review_notes.md'), 'utf8');
const source = fs.readFileSync(path.join(__dirname, 'proj_review', 'cart_pr.js'), 'utf8');
const blocks = notes.split('## note').filter(function (b) { return b.trim().length > 0; });
if (blocks.length !== 3) throw new Error('the notes file changed shape');
for (const b of blocks) {
  const line = b.split('\n').filter(function (l) { return l.indexOf('location: ') === 0; })[0];
  const place = line.slice('location: '.length).trim();
  if (source.indexOf('function ' + place) === -1) throw new Error('a note points at a place that does not exist');
}
console.log('every note pointed at a real place in the changed module');
console.log('exit 0');
