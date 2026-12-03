'use strict';
// measured mistake three of the review: a note that blames the person
const blaming = ['careless', 'sloppy', 'terrible'];
const note = 'this discount code is careless and sloppy, rewrite it';
const hits = blaming.filter(function (w) { return note.indexOf(w) !== -1; });
if (hits.length === 0) throw new Error('the note was not blaming after all');
if (note.indexOf('suggestion: ') !== -1) throw new Error('the blaming note secretly carried a suggestion');
console.log('failing the note blamed the author and carried no suggestion');
const fixed = 'location: applyDiscount\nobservation: the threshold is a bare number\nsuggestion: name it as a constant';
if (fixed.indexOf('suggestion: ') === -1) throw new Error('the fixed note lost its suggestion');
const stillBlaming = blaming.filter(function (w) { return fixed.indexOf(w) !== -1; });
if (stillBlaming.length !== 0) throw new Error('the fixed note still blames');
console.log('the fix is pointing at the line and suggesting a change instead of blaming the person');
