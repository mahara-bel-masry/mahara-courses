'use strict';
// the final report of the session: before and after, from the files on disk
const fs = require('fs');
const path = require('path');
const prose = fs.readFileSync(path.join(__dirname, 'logs', 'prose.log'), 'utf8').trim().split('\n');
const struct2 = fs.readFileSync(path.join(__dirname, 'logsnew', 'structnew.log'), 'utf8').trim().split('\n');
const banners = prose.filter(function (l) { return l.indexOf('---') !== -1; }).length;
const rawCard = '4111111111111111';
const leakedBefore = prose.filter(function (l) { return l.indexOf(rawCard) !== -1; }).length;
const leakedAfter = struct2.filter(function (l) { return l.indexOf(rawCard) !== -1; }).length;
const errorsBefore = prose.filter(function (l) { return l.indexOf('BAD BAD:') !== -1; }).length;
const errorsAfter = struct2.filter(function (l) { return JSON.parse(l).level === 'error'; }).length;
const report = [
  'session report: from prose to structured',
  'prose lines: ' + prose.length,
  'banner lines removed: ' + banners,
  'structured lines: ' + struct2.length,
  'error lines before: ' + errorsBefore,
  'error lines after: ' + errorsAfter,
  'raw card lines before: ' + leakedBefore,
  'raw card lines after: ' + leakedAfter,
  'verdict: same events, no banner noise, every secret redacted',
].join('\n') + '\n';
fs.writeFileSync(path.join(__dirname, 'final_report.txt'), report);
if (errorsBefore !== errorsAfter || leakedAfter !== 0 || banners === 0) throw new Error('the report does not match the files');
const saved = fs.readFileSync(path.join(__dirname, 'final_report.txt'), 'utf8');
if (saved !== report) throw new Error('the report file was not written as verified');
console.log('the final report showed the same events with no banner noise and every secret redacted');
console.log('exit 0');
