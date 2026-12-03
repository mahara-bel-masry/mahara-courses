'use strict';
// measured mistake three: banner noise buries the one line that matters.
// the failing line prints only if the error line is really surrounded by banners.
const fs = require('fs');
const path = require('path');

const prose = fs.readFileSync(path.join(__dirname, 'logs', 'prose.log'), 'utf8').trim().split('\n');
const struct = fs.readFileSync(path.join(__dirname, 'logs', 'struct.log'), 'utf8').trim().split('\n');
const errIdx = prose.findIndex(function (l) { return l.indexOf('BAD BAD:') !== -1; });
if (errIdx === -1) throw new Error('no error line in the prose log');
const bannersBefore = prose.slice(0, errIdx).filter(function (l) { return l.indexOf('is working') !== -1; }).length;
const structBanners = struct.filter(function (l) { return l.indexOf('is working') !== -1; }).length;
if (bannersBefore === 0) throw new Error('the error line was not buried under banners');
if (structBanners !== 0) throw new Error('the structured log should carry no banner lines');
console.log('failing the only error line sat buried under banner lines in the prose log');
console.log('the fix is one structured line per event so nothing hides the error');
console.log('exit 0');
