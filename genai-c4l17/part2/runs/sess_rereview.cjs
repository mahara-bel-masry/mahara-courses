'use strict';
// the second review: every note must be answered and visibly closed in the fixed module
const fs = require('fs');
const path = require('path');
const notes = fs.readFileSync(path.join(__dirname, 'review_notes.md'), 'utf8');
const replies = fs.readFileSync(path.join(__dirname, 'review_replies.md'), 'utf8');
const fixed = fs.readFileSync(path.join(__dirname, 'proj_review', 'cart_fixed.js'), 'utf8');
const noteBlocks = notes.split('## note').filter(function (b) { return b.trim().length > 0; });
const replyBlocks = replies.split('## reply').filter(function (b) { return b.trim().length > 0; });
if (noteBlocks.length !== 3) throw new Error('the notes file changed shape');
if (replyBlocks.length !== noteBlocks.length) throw new Error('a note is still waiting for its reply');
function locs(blocks) {
  return blocks.map(function (b) {
    return b.split('\n').filter(function (l) { return l.indexOf('location: ') === 0; })[0].slice('location: '.length).trim();
  });
}
const noteLocs = locs(noteBlocks);
const replyLocs = locs(replyBlocks);
for (let i = 0; i < noteLocs.length; i += 1) {
  if (replyLocs[i] !== noteLocs[i]) throw new Error('a note was answered under a different name');
}
const closures = [
  fixed.indexOf('const DISCOUNT_THRESHOLD = 100;') !== -1 && fixed.indexOf('subtotal >= 100') === -1,
  fixed.indexOf('const DISCOUNT_RATE = 0.1;') !== -1 && fixed.indexOf('subtotal * 0.1') === -1,
  fixed.indexOf('temporary') === -1,
];
for (const c of closures) {
  if (!c) throw new Error('a note was answered but not closed in the module');
}
console.log('the second review found every note answered and closed in the fixed module');
console.log('exit 0');
