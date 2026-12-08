'use strict';
const fs = require('node:fs');
function makeLogger(sink) {
  const write = (level, message, fields) => {
    const line = JSON.stringify({ level, message, ...fields });
    sink.push(line);
    return line;
  };
  return {
    info: (m, f) => write('info', m, f || {}),
    warn: (m, f) => write('warn', m, f || {}),
    error: (m, f) => write('error', m, f || {}),
    lines: () => sink.slice(),
  };
}
function freeTextLogger(sink) {
  const write = (level, message) => {
    const line = `${new Date(0).toISOString()} ${level.toUpperCase()} ${message}`;
    sink.push(line);
    return line;
  };
  return {
    info: (m) => write('info', m),
    warn: (m) => write('warn', m),
    error: (m) => write('error', m),
    lines: () => sink.slice(),
  };
}
module.exports = { makeLogger, freeTextLogger };
