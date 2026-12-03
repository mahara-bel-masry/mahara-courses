'use strict';
// measured mistake one: a logger that writes field values raw leaks secrets.
// the failing line prints only if the leak is real in the saved logs.
const fs = require('fs');
const path = require('path');
const traffic = require('./proj_shop/traffic.js');

const prose = fs.readFileSync(path.join(__dirname, 'logs', 'prose.log'), 'utf8');
const struct = fs.readFileSync(path.join(__dirname, 'logs', 'struct.log'), 'utf8');
const raw = traffic[0].card;
if (prose.indexOf(raw) === -1) throw new Error('expected the prose log to leak the raw card number');
if (struct.indexOf(raw) !== -1) throw new Error('expected the structured log to redact the card number');
console.log('failing the raw card number reached the prose log in clear text');
console.log('the fix is redacting sensitive fields by key name inside the logger');
console.log('exit 0');
