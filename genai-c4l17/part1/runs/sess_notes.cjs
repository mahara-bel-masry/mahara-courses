'use strict';
// write the review notes: every note carries a location, an observation, a suggestion
const fs = require('fs');
const path = require('path');
const notes = [
  { location: 'applyDiscount', observation: 'the discount threshold sits as a bare number inside the function body', suggestion: 'name the threshold as a constant at the top of the module' },
  { location: 'applyDiscount', observation: 'the discount rate sits as a bare fraction inside the return line', suggestion: 'name the rate next to the threshold constant' },
  { location: 'computeCart', observation: 'a leftover comment says the code is temporary and nothing tracks it', suggestion: 'drop the comment or tie it to a dated task' },
];
const body = notes.map(function (n) {
  return '## note\nlocation: ' + n.location + '\nobservation: ' + n.observation + '\nsuggestion: ' + n.suggestion + '\n';
}).join('\n');
fs.writeFileSync(path.join(__dirname, 'review_notes.md'), body);
const saved = fs.readFileSync(path.join(__dirname, 'review_notes.md'), 'utf8');
const blocks = saved.split('## note').filter(function (b) { return b.trim().length > 0; });
if (blocks.length !== 3) throw new Error('a note was lost on the way to the file');
for (const b of blocks) {
  if (b.indexOf('location: ') === -1 || b.indexOf('observation: ') === -1 || b.indexOf('suggestion: ') === -1) {
    throw new Error('a note reached the file without its three fields');
  }
}
console.log('the reviewer wrote three notes and each carried a location an observation and a suggestion');
console.log('exit 0');
