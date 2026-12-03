'use strict';
// measured mistake one of the session: a converted log that leaks a customer email
function writeJson(buf, level, msg, fields) {
  buf.push(JSON.stringify(Object.assign({ level: level, msg: msg, service: 'shop' }, fields)) + '\n');
}
const leaky = [];
writeJson(leaky, 'info', 'customer contact saved', { orderId: 'ord-9', email: 'layla@example.com' });
if (leaky[0].indexOf('layla@example.com') === -1) throw new Error('the leak did not happen');
console.log('failing the converted log leaked the customer email in plain text');
const SENSITIVE = ['card', 'password', 'secret', 'token', 'email'];
function redact(key, value) {
  if (SENSITIVE.some(function (s) { return key.toLowerCase().indexOf(s) !== -1; })) return '[redacted]';
  return value;
}
const fields = { orderId: 'ord-9', email: 'layla@example.com' };
const clean = {};
for (const k of Object.keys(fields)) clean[k] = redact(k, fields[k]);
const fixed = [];
writeJson(fixed, 'info', 'customer contact saved', clean);
if (fixed[0].indexOf('layla@example.com') !== -1 || fixed[0].indexOf('[redacted]') === -1) throw new Error('the fix did not redact');
console.log('the fix is redacting personal fields by key name inside the logger');
