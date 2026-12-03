'use strict';
// the prose logger the shop started with: free text, a banner line around
// every call, and field values written out raw, secrets included
function flat(fields) {
  return Object.entries(fields || {}).map(function (p) { return p[0] + '=' + p[1]; }).join(' ');
}
function makeProse(stream, service) {
  function write(tag, msg, fields) {
    stream.write('--- ' + service + ' is working ---\n');
    stream.write(tag + ' ' + msg + ' ' + flat(fields) + '\n');
  }
  return {
    debug: function (m, f) { write('note:', m, f); },
    info: function (m, f) { write('hey!', m, f); },
    warn: function (m, f) { write('careful!', m, f); },
    error: function (m, f) { write('BAD BAD:', m, f); },
  };
}
module.exports = { makeProse };
