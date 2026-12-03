// an_ship.cjs - full read of the shipping crash: wrapped failure walked to the chain bottom.
const { readLog, headerOf, framesOf } = require('./trace_lib.cjs');
const log = readLog('err_c');
const top = headerOf(log);
const parts = log.split(/^\s*\[cause\]: /m);
const root = headerOf(parts[1] || '');
const causeFrames = (parts[1] || '').split('\n').filter(l => /^\s+at /.test(l)).map(l => {
  const clean = l.replace(/ \{$/, '');
  const m = clean.match(/^\s+at (.*?) \((.+):(\d+):(\d+)\)$/) || clean.match(/^\s+at (.+):(\d+):(\d+)$/);
  if (!m) throw new Error('unparsed cause frame: ' + l);
  if (m.length === 5) return { fn: m[1], file: m[2], line: +m[3], col: +m[4] };
  return { fn: '', file: m[1], line: +m[2], col: +m[3] };
});
const shipFrame = causeFrames.find(f => f.fn === 'ship');
if (top.message === 'shipping failed for the fragile order' && parts.length === 2 && /^ENOENT/.test(root.message) && /code: 'ENOENT'/.test(parts[1]) && /\.\/labels\/fragile\.txt/.test(root.message)) console.log('the shipping session walked the cause chain down to the missing template');
else throw new Error('the shipping session did not match the saved trace');
if (shipFrame && shipFrame.file === 'app/proj_web/ship.js' && shipFrame.line === 5) console.log('the root cause was the absent label file named at the chain bottom');
else throw new Error('the root cause was not where the session found it');
console.log('exit 0');
