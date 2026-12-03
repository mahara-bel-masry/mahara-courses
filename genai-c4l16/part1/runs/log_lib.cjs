'use strict';
// the structured logger of the lesson: one JSON object per line,
// a level and a message on every line, and sensitive fields redacted by key name
const SENSITIVE = ['card', 'password', 'secret', 'token'];
function redact(key, value) {
  if (SENSITIVE.some(function (s) { return key.toLowerCase().indexOf(s) !== -1; })) return '[redacted]';
  return value;
}
function makeLogger(stream, service) {
  function write(level, msg, fields) {
    const clean = {};
    for (const k of Object.keys(fields || {})) clean[k] = redact(k, fields[k]);
    stream.write(JSON.stringify(Object.assign({ level: level, msg: msg, service: service }, clean)) + '\n');
  }
  return {
    debug: function (m, f) { write('debug', m, f); },
    info: function (m, f) { write('info', m, f); },
    warn: function (m, f) { write('warn', m, f); },
    error: function (m, f) { write('error', m, f); },
  };
}
module.exports = { makeLogger };
