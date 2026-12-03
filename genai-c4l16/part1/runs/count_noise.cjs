'use strict';
// count what each log spent on the same traffic
const fs = require('fs');
const path = require('path');
const traffic = require('./proj_shop/traffic.js');

const prose = fs.readFileSync(path.join(__dirname, 'logs', 'prose.log'), 'utf8').trim().split('\n');
const struct = fs.readFileSync(path.join(__dirname, 'logs', 'struct.log'), 'utf8').trim().split('\n');
const banners = prose.filter(function (l) { return l.indexOf('is working') !== -1; }).length;
// every structured line carries an event; banner lines in the prose log carry none
if (banners === 0) throw new Error('no banner lines found in the prose log');
if (prose.length <= struct.length) throw new Error('the prose log was not noisier than the structured log');
if (struct.length !== prose.length - banners) throw new Error('the extra prose lines were not exactly the banners');
console.log('the prose log spent extra lines on banners the structured log never needed');
console.log('exit 0');
