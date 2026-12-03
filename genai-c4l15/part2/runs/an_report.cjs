// an_report.cjs - full read of the async report crash: library top, timer boundary, scheduling line.
const fs = require('fs');
const { readLog, headerOf, framesOf, appFrames, sourceLine } = require('./trace_lib.cjs');
const log = readLog('err_b');
const top = headerOf(log);
const frames = appFrames(framesOf(log));
const cb = frames[0];
const src = fs.readFileSync(__dirname + '/proj_web/report.js', 'utf8');
const regLine = src.split('\n').findIndex(l => /setTimeout\(/.test(l)) + 1;
const callerSrc = fs.readFileSync(__dirname + '/proj_web/crash_b.js', 'utf8').split('\n')[2];
if (top.message === 'Invalid URL' && framesOf(log)[0].file.startsWith('node:') && cb.fn === 'Timeout._onTimeout' && cb.file === 'app/proj_web/report.js' && regLine === 3 && /setTimeout\(/.test(src.split('\n')[regLine - 1])) console.log('the report session crossed the timer boundary back to the scheduling line');
else throw new Error('the report session did not match the saved trace');
const bodyBeforeUrl = src.split('function schedule')[1].split('new URL')[0];
if (/if\s*\(|instanceof|canParse|try\s*\{/.test(bodyBeforeUrl)) throw new Error('a guard was found before new URL');
if (/input: 'not a url'/.test(log) && /schedule\('not a url'\)/.test(callerSrc)) console.log('the root cause was the unchecked target passed at registration');
else throw new Error('the root cause was not where the session found it');
console.log('exit 0');
