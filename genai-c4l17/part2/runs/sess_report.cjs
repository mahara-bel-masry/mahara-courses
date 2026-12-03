'use strict';
// the final report: summarize the journey from the written description to the confirmed fix
const fs = require('fs');
const path = require('path');
const notes = fs.readFileSync(path.join(__dirname, 'review_notes.md'), 'utf8');
const replies = fs.readFileSync(path.join(__dirname, 'review_replies.md'), 'utf8');
const fixedSrc = fs.readFileSync(path.join(__dirname, 'proj_review', 'cart_fixed.js'), 'utf8');
const fixed = require('./proj_review/cart_fixed.js');
const cases = require('./proj_review/cases.js');
const noteCount = notes.split('## note').filter(function (b) { return b.trim().length > 0; }).length;
const replyCount = replies.split('## reply').filter(function (b) { return b.trim().length > 0; }).length;
let closed = 0;
if (fixedSrc.indexOf('const DISCOUNT_THRESHOLD = 100;') !== -1 && fixedSrc.indexOf('subtotal >= 100') === -1) closed += 1;
if (fixedSrc.indexOf('const DISCOUNT_RATE = 0.1;') !== -1 && fixedSrc.indexOf('subtotal * 0.1') === -1) closed += 1;
if (fixedSrc.indexOf('temporary') === -1) closed += 1;
if (closed !== noteCount) throw new Error('a note was answered but not closed');
let green = 0;
for (const c of cases) {
  if (fixed.computeCart(c.items) === c.changed) green += 1;
}
if (green !== cases.length) throw new Error('a fixed case is not green');
const body = [
  'review report: cart discount',
  'notes received: ' + noteCount,
  'notes answered: ' + replyCount,
  'notes closed: ' + closed,
  'fixed cases green: ' + green + ' of ' + cases.length,
  'journey: opened reviewed answered fixed confirmed',
  '',
].join('\n');
fs.writeFileSync(path.join(__dirname, 'review_report.txt'), body);
const saved = fs.readFileSync(path.join(__dirname, 'review_report.txt'), 'utf8');
if (saved !== body) throw new Error('the report changed on the way to the file');
if (saved.indexOf('notes closed: ' + noteCount) === -1) throw new Error('the report counts do not match the notes');
console.log('the final report summarized the journey from the written description to the confirmed fix');
console.log('exit 0');
