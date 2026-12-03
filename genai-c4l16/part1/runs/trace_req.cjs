'use strict';
// follow one order through the structured log using its shared field
const fs = require('fs');
const path = require('path');

const lines = fs.readFileSync(path.join(__dirname, 'logs', 'struct.log'), 'utf8').trim().split('\n')
  .map(function (l) { return JSON.parse(l); });
const story = lines.filter(function (o) { return o.orderId === 'ord-2'; });
if (story.length !== 2) throw new Error('the failing order did not leave exactly two lines');
if (story[0].msg !== 'order received') throw new Error('the story did not start at the received line');
if (story[story.length - 1].msg !== 'order failed') throw new Error('the story did not end at the failed line');
if (story[0].level !== 'info' || story[1].level !== 'error') throw new Error('the story levels are wrong');
console.log('the failing order told its story from received to failed through one shared field');
console.log('exit 0');
