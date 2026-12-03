'use strict';
// measured mistake one of the author side: defending the code instead of answering the note
const fs = require('fs');
const path = require('path');
const source = fs.readFileSync(path.join(__dirname, 'proj_review', 'cart_pr.js'), 'utf8');
const defensive = 'this check is fine as it is, no change needed';
if (defensive.indexOf('location: ') !== -1) throw new Error('the defensive reply secretly named a place');
if (source.indexOf('subtotal >= 100') === -1) throw new Error('the note was somehow closed without a change');
console.log('failing the author defended the code instead of answering the note and the note stayed open');
const reply = '## reply\nlocation: applyDiscount\nanswer: the threshold becomes a named constant at the top of the module';
const place = reply.split('\n').filter(function (l) { return l.indexOf('location: ') === 0; })[0].slice('location: '.length).trim();
if (source.indexOf('function ' + place) === -1) throw new Error('the answering reply names a place that does not exist');
console.log('the fix is answering every note by its location name with a real change or a reason');
