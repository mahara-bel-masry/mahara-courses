'use strict';
// measured mistake one of the review: a note that names no place
const fs = require('fs');
const path = require('path');
const source = fs.readFileSync(path.join(__dirname, 'proj_review', 'cart_pr.js'), 'utf8');
const vague = 'something looks off in the pricing, please take a look';
const locLine = vague.split('\n').filter(function (l) { return l.indexOf('location: ') === 0; });
if (locLine.length !== 0) throw new Error('the vague note secretly carried a location');
const guess = 'pricing';
if (source.indexOf('function ' + guess) !== -1) throw new Error('the author guess landed on a real place');
console.log('failing the note said something was wrong but named no place and the author guessed the wrong spot');
const fixed = 'location: applyDiscount\nobservation: the discount threshold sits as a bare number\nsuggestion: name it as a constant';
const place = fixed.split('\n')[0].slice('location: '.length).trim();
if (source.indexOf(place) === -1) throw new Error('the fixed note points at a place that does not exist');
console.log('the fix is naming the file and the function with every note');
