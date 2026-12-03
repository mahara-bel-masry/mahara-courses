'use strict';
// measured mistake two: free text tags cannot be searched by meaning.
// the failing line prints only if a text search for the word error really misses.
const fs = require('fs');
const path = require('path');

const prose = fs.readFileSync(path.join(__dirname, 'logs', 'prose.log'), 'utf8').trim().split('\n');
const struct = fs.readFileSync(path.join(__dirname, 'logs', 'struct.log'), 'utf8').trim().split('\n');
const textHits = prose.filter(function (l) { return l.indexOf('error') !== -1; });
const levelHits = struct.map(function (l) { return JSON.parse(l); }).filter(function (o) { return o.level === 'error'; });
const realError = prose.filter(function (l) { return l.indexOf('BAD BAD:') !== -1; });
if (realError.length !== 1) throw new Error('the prose log should hold one real error line');
if (textHits.length !== 0) throw new Error('a text search for the word error was expected to miss');
if (levelHits.length !== 1) throw new Error('the level field should find exactly one error');
console.log('failing a text search for the word error missed the only real error line');
console.log('the fix is a level field on every line that a filter can trust');
console.log('exit 0');
