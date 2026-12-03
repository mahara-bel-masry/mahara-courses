'use strict';
// open the review: what did the pull request touch, and is the description real
const fs = require('fs');
const path = require('path');
const pr = fs.readFileSync(path.join(__dirname, 'pr.md'), 'utf8');
const moduleLine = pr.split('\n').filter(function (l) { return l.indexOf('module: ') === 0; });
if (moduleLine.length !== 1) throw new Error('the description names no single module');
const files = fs.readdirSync(path.join(__dirname, 'proj_review')).filter(function (f) { return f.endsWith('.js'); }).sort();
if (files.join(',') !== 'cart_base.js,cart_pr.js,cases.js') throw new Error('the workspace holds more than the described change');
const before = require('./proj_review/cart_base.js');
const after = require('./proj_review/cart_pr.js');
if (typeof before.computeCart !== 'function' || typeof after.computeCart !== 'function') {
  throw new Error('the change broke the module shape');
}
console.log('the review opened on one pull request that touched a single module with a written description');
console.log('exit 0');
