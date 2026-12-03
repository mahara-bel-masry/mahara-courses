// trace_lib.cjs - shared helpers to read saved production stack traces.
const fs = require('fs');
function readLog(name) {
  return fs.readFileSync(__dirname + '/logs/' + name + '.log', 'utf8');
}
function headerOf(log) {
  const line = log.split('\n').find(l => /^(Error|TypeError|ReferenceError|RangeError|SyntaxError)/.test(l));
  const m = line.match(/^(\w+)(?:\s\[(\w+)\])?:\s*(.*)$/);
  return { type: m[1], code: m[2] || '', message: m[3], line };
}
function framesOf(log) {
  return log.split('\n').filter(l => /^    at /.test(l)).map(l => {
    const clean = l.replace(/ \{$/, '');
    const m = clean.match(/^    at (.*?) \((.+):(\d+):(\d+)\)$/) || clean.match(/^    at (.+):(\d+):(\d+)$/);
    if (!m) throw new Error('unparsed frame: ' + l);
    if (m.length === 5) return { fn: m[1], file: m[2], line: +m[3], col: +m[4] };
    return { fn: '', file: m[1], line: +m[2], col: +m[3] };
  });
}
function appFrames(frames) {
  return frames.filter(f => !f.file.startsWith('node:'));
}
function sourceLine(file, line) {
  const real = file.split('app').join(__dirname);
  return fs.readFileSync(real, 'utf8').split('\n')[line - 1];
}
function chainOf(log) {
  const parts = log.split(/^\s*\[cause\]: /m);
  return parts.length;
}
module.exports = { readLog, headerOf, framesOf, appFrames, sourceLine, chainOf };
